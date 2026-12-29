import {brevoEmail,esc,json} from './util.js'
import {ensureSchema} from './schema.js'
import {capiPurchase} from './desk.js'
// Foglio adesivi Vita vera: prodotto di carta venduto e spedito da Lumen, a scorte limitate.
// Prezzo, scorte e stato si cambiano dal back office (Prodotti). Il prezzo qui sotto vale solo alla prima creazione.
export const sito='https://ehilumen.com'
export const id='foglio-vita-vera'
export const item='foglio-vita-vera-v1'
export const pagina='/linee/adesivi/'
const PREZZO_INIZIALE=790,SCORTE_INIZIALI=1
// Stripe tiene aperto il pagamento 31 minuti; il pezzo resta prenotato un po' di più, per dare tempo alla conferma.
export const MIN_PAGAMENTO=31,MIN_PRENOTAZIONE=45

export async function prepara(env){
 await ensureSchema(env)
 const db=env.DB
 await db.prepare('CREATE TABLE IF NOT EXISTS foglio_prenotazioni (token TEXT PRIMARY KEY, sessione TEXT, url TEXT, scade INTEGER NOT NULL)').run()
 // Una volta sola: se il prodotto viene eliminato dal back office non torna in vendita da solo.
 if(await db.prepare("SELECT 1 FROM impostazioni WHERE chiave='migr_foglio_vita_vera'").first())return
 await db.batch([
  db.prepare("INSERT OR IGNORE INTO prodotti (id, nome, linea, prezzo_cent, descrizione, foto, stato, pagina, ordine, scorte) VALUES (?, 'Foglio adesivi Vita vera', 'adesivi', ?, '13 adesivi per pc, agenda e borraccia', '/assets/img/adesivi/foglio-04-vita-vera.webp', 'attivo', ?, 5, ?)").bind(id,PREZZO_INIZIALE,pagina,SCORTE_INIZIALI),
  db.prepare("INSERT OR IGNORE INTO impostazioni (chiave, valore) VALUES ('migr_foglio_vita_vera', datetime('now'))"),
 ])
}

export const prodotto=env=>env.DB.prepare('SELECT prezzo_cent, scorte, stato FROM prodotti WHERE id=?').bind(id).first()

// Una sola istruzione: due persone nello stesso istante non possono prenotare lo stesso pezzo.
export async function prenota(env,token,ora=Date.now()){
 const r=await env.DB.prepare("INSERT INTO foglio_prenotazioni(token,scade) SELECT ?,? WHERE (SELECT COUNT(*) FROM foglio_prenotazioni WHERE scade>?) < (SELECT scorte FROM prodotti WHERE id=? AND stato='attivo')").bind(token,ora+MIN_PRENOTAZIONE*60000,ora,id).run()
 return !!r.meta.changes
}
export const libera=(env,token)=>env.DB.prepare('DELETE FROM foglio_prenotazioni WHERE token=?').bind(token).run()

// Registra la vendita. La chiamano sia il webhook di Stripe sia la pagina di conferma: conta una volta sola.
export async function registraFoglio(s,env){
 if(!s.livemode||s.mode!=='payment'||s.payment_status!=='paid'||s.currency!=='eur'||s.metadata?.item!==item)return json({ok:false},400)
 await prepara(env)
 const db=env.DB,cd=s.customer_details||{},ship=s.collected_information?.shipping_details||s.shipping_details||{}
 const nome=ship.name||cd.name||'',email=cd.email||'',a=ship.address||cd.address||{}
 const esito=await db.batch([
  db.prepare('UPDATE prodotti SET scorte=scorte-1 WHERE id=? AND scorte>0 AND NOT EXISTS (SELECT 1 FROM ordini WHERE stripe_session=?)').bind(id,s.id),
  db.prepare("INSERT OR IGNORE INTO ordini(stripe_session,prodotto_id,importo_cent,valuta,cliente_nome,cliente_email,indirizzo,note) VALUES(?,?,?,'eur',?,?,?,'Carrello: 1× Foglio adesivi Vita vera')").bind(s.id,id,s.amount_total,nome,email,JSON.stringify(a)),
  db.prepare('DELETE FROM foglio_prenotazioni WHERE token=?').bind(s.metadata.token||''),
 ])
 if(!esito[1].meta.changes)return json({ok:true,duplicato:true})
 await capiPurchase(s,env,{url:sito+pagina,value:s.amount_total/100,id}).catch(()=>{})
 const indirizzo=[a.line1,a.line2,[a.postal_code,a.city,a.state&&'('+a.state+')'].filter(Boolean).join(' ')].filter(Boolean).map(esc).join('<br>')
 const totale=(s.amount_total/100).toFixed(2).replace('.',',')+' €'
 if(email)await brevoEmail(env,{to:email,name:nome,subject:'Il tuo foglio Vita vera è prenotato ✦',html:`<p>Ciao ${esc(nome)},</p><p>grazie! Il pagamento di ${totale} è confermato e il foglio adesivi Vita vera è tuo.</p><p>Lo spediamo entro 3 giorni lavorativi a:</p><p>${esc(nome)}<br>${indirizzo}</p><p>Viaggia in busta con Posta Ordinaria, senza codice di tracciamento: di solito arriva entro 5 giorni lavorativi dalla spedizione.</p><p>Se l’indirizzo è da correggere, o per qualsiasi domanda, rispondi a questa email o scrivi a ciao@ehilumen.com. Hai 14 giorni dalla consegna per ripensarci: trovi tutto nelle <a href="${sito}${pagina}condizioni/">condizioni di vendita</a>.</p><p>Lumen ✦</p>`}).catch(()=>{})
 await brevoEmail(env,{to:env.NOTIFICHE_EMAIL||'ciao@ehilumen.com',subject:'Da spedire: foglio Vita vera · '+totale,html:`<p>Nuovo ordine da ${esc(nome)} (${esc(email)}).</p><p>${esc(nome)}<br>${indirizzo}</p><p>Lo trovi in <a href="${sito}/admin/#/ordini">Ordini</a>.</p>`}).catch(()=>{})
 return json({ok:true})
}
