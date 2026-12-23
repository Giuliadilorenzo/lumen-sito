import {brevoEmail,esc,json} from './util.js'
import {ensureSchema} from './schema.js'
import {capiPurchase} from './desk.js'
// Kakebo in due: foglio Google per coppie, venduto su ehilumen.com.
// Variabile su Cloudflare: KAKEBO_DUE_LINK (link di condivisione del foglio: diventa da solo un link "/copy"). Non scriverlo mai qui: il repository è pubblico.
// Senza quella variabile la vendita resta chiusa (503).
export const open=true
export const sito='https://ehilumen.com'
export const item='kakebo-in-due-v1'
// Prezzo di lancio 6,70 €, prezzo pieno 9,90 €.
export const cent=670
export const price='6.70'
// Pagamenti aperti prima di un cambio di prezzo: vanno consegnati lo stesso.
const validi=[670,990]
const id='kakebo-in-due'
export const linkFoglio=env=>{const m=String(env.KAKEBO_DUE_LINK||'').match(/docs\.google\.com\/spreadsheets\/(?:u\/\d+\/)?d\/([\w-]{20,})/);return m?'https://docs.google.com/spreadsheets/d/'+m[1]+'/copy':''}
async function setup(db){
 await db.prepare('CREATE TABLE IF NOT EXISTS due_sales (session TEXT PRIMARY KEY, token TEXT UNIQUE, email TEXT, created INTEGER, sent INTEGER DEFAULT 0)').run()
 // Riga per il back office: nascosta dallo shop automatico, la scheda è una pagina del sito.
 await db.prepare("INSERT OR IGNORE INTO prodotti (id, nome, linea, prezzo_cent, descrizione, foto, stato, pagina, ordine) VALUES (?, 'Kakebo in due', 'digitale', ?, 'Foglio Google condiviso per le spese di coppia', '/assets/img/in-due/copertina.jpg', 'nascosto', '/prodotti/kakebo-in-due/', 0)").bind(id,cent).run()
}
export async function deliverDue(s,env){
 if(!s.livemode||s.mode!=='payment'||s.payment_status!=='paid'||!validi.includes(s.amount_total)||s.currency!=='eur'||s.metadata?.item!==item||!s.customer_details?.email)return json({ok:false},400)
 const db=env.DB,email=s.customer_details.email,nome=s.customer_details.name||''
 await ensureSchema(env)
 await setup(db)
 const nuova=await db.prepare('INSERT OR IGNORE INTO due_sales(session,token,email,created) VALUES(?,?,?,?)').bind(s.id,crypto.randomUUID(),email,Date.now()).run()
 // Una sola volta per ordine (webhook e pagina di conferma possono arrivare entrambi).
 if(nuova.meta?.changes)await capiPurchase(s,env,{url:sito+'/prodotti/kakebo-in-due/',value:s.amount_total/100,id}).catch(()=>{})
 await db.prepare("INSERT OR IGNORE INTO ordini(stripe_session,prodotto_id,importo_cent,valuta,cliente_nome,cliente_email,note) VALUES(?,?,?,'eur',?,?,'Kakebo in due • digitale • 1 copia')").bind(s.id,id,s.amount_total,nome,email).run()
 const sale=await db.prepare('SELECT * FROM due_sales WHERE session=?').bind(s.id).first()
 if(sale.sent===1)return json({ok:true})
 const hold=await db.prepare('UPDATE due_sales SET sent=? WHERE session=? AND (sent=0 OR sent>1 AND sent<?)').bind(Date.now(),s.id,Date.now()-120000).run()
 if(!hold.meta.changes)return json({ok:false},503)
 let ok=false
 try{ok=await brevoEmail(env,{to:email,name:nome,subject:'Il vostro Kakebo in due è pronto',html:`<p>Ciao ${esc(nome)},</p><p>grazie! Il pagamento è confermato. Ecco il vostro foglio:</p><p><a href="${sito}/api/kakebo-in-due?key=${sale.token}"><b>Crea la tua copia di Kakebo in due</b></a></p><ol><li>Apri il link con il tuo account Google e premi “Crea una copia”.</li><li>Nella pagina “Inizia qui” scrivi i vostri nomi e l’anno.</li><li>Premi Condividi e aggiungi l’altra persona come Editor. Basta una copia per tutti e due.</li></ol><p>Conserva questa email: il link serve anche per fare una copia nuova l’anno prossimo. È personale, non inoltrarlo.</p><p>Se qualcosa non torna, rispondi a ciao@ehilumen.com.</p><p>Lumen</p><p style="font-size:12px;color:#666">Confermiamo la tua richiesta di ricevere subito il contenuto digitale e la tua accettazione della perdita del diritto di recesso con l’inizio della fornitura. Resta ferma la garanzia legale di conformità. Venditore e condizioni complete: <a href="${sito}/prodotti/kakebo-in-due/condizioni/">condizioni di vendita</a>.</p>`})}
 finally{await db.prepare('UPDATE due_sales SET sent=? WHERE session=?').bind(ok?1:0,s.id).run()}
 return json({ok},ok?200:503)
}
