import {brevoEmail,brevoUpsertContact,BREVO_CLIENTI_DESK_LIST,json} from './util.js'
import {ensureSchema} from './schema.js'
export const version='50816691a49bdae88fc82ac6e695c1cad20c22a265276b87d3cb396041e9e48f'
export const studio='https://www.dilorenzogiulia.com'
// Indirizzi precedenti: chi ha la pagina ancora aperta o un link già ricevuto deve poterli usare.
export const studiVecchi=['https://marketing.ehilumen.com','https://studio.ehilumen.com']
// Email pubblica del sito Marketing. Da cambiare insieme a ST_EMAIL in studio.py.
export const STUDIO_EMAIL='ciao@dilorenzogiulia.com'
// Guida all'uso in PDF, uguale per clienti e creator
export const guida=studio+'/assets/file/creator-desk-guida-all-uso.pdf'
export const open=true
// Pixel dello shop Lumen. Il sito Marketing, Creator Desk compreso, usa il suo: da cambiare insieme a ST_PIXEL in studio.py.
export const pixelId='1525568139508109'
export const pixelMarketing='1214083171310703'
export const price='29.70'
export const terms="Venditore: Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia, Italia. Tel. 3315949004, "+STUDIO_EMAIL+". Creator Desk 1.0, licenza individuale per uso anche professionale. Prezzo totale 29,70 € una tantum. Dopo il pagamento ricevi via email e sulla pagina di conferma un link personale per scaricare il file HTML. Conservane una copia. Richiede computer, browser moderno con JavaScript e memoria locale. Salva periodicamente il backup JSON. Nessun servizio cloud o abbonamento. Puoi usare e condividere i materiali che crei, senza rivendere o distribuire il software. Per i consumatori il termine di recesso è di 14 giorni dalla conclusione del contratto. Con la tua richiesta espressa di esecuzione immediata e la tua accettazione della perdita del diritto, il recesso viene meno all’inizio della fornitura digitale. Fino a quel momento puoi scrivere a "+STUDIO_EMAIL+" indicando nome, ordine, data e volontà di recedere. Resta ferma la garanzia legale di conformità, inclusi i rimedi previsti dalla legge. Per assistenza e reclami contatta il venditore. Confermiamo la tua richiesta espressa di fornitura immediata e la tua accettazione della perdita del diritto di recesso con l’inizio della fornitura."
export async function setup(db){
 await db.prepare('CREATE TABLE IF NOT EXISTS desk_files (version TEXT PRIMARY KEY, content TEXT NOT NULL)').run()
 await db.prepare('CREATE TABLE IF NOT EXISTS desk_sales (session TEXT PRIMARY KEY, token TEXT UNIQUE, version TEXT, email TEXT, created INTEGER, sent INTEGER DEFAULT 0)').run()
}
export async function deliver(s,env){
 if(!s.livemode||s.mode!=='payment'||s.payment_status!=='paid'||s.amount_total!==2970||s.currency!=='eur'||s.metadata?.item!=='creator-desk-v1'||!s.customer_details?.email)return json({ok:false},400)
 const db=env.DB,id=s.id,email=s.customer_details.email
 await setup(db)
 const nuova=await db.prepare('INSERT OR IGNORE INTO desk_sales(session,token,version,email,created) VALUES(?,?,?,?,?)').bind(id,crypto.randomUUID(),version,email,Date.now()).run()
 // Una sola volta per ordine (webhook e pagina di conferma possono arrivare entrambi).
 if(nuova.meta?.changes){
  await capiPurchase(s,env,{url:studio+'/creator-desk/',value:Number(price),id:'creator-desk'},pixelMarketing,env.META_CAPI_TOKEN_MARKETING||'').catch(()=>{})
  // Lista clienti, non promozionale: nessuna iscrizione alla newsletter.
  if(!await brevoUpsertContact(env,email,{},[BREVO_CLIENTI_DESK_LIST]).catch(()=>false))console.error('Creator Desk: cliente non aggiunto alla lista Brevo')
 }
 const sale=await db.prepare('SELECT * FROM desk_sales WHERE session=?').bind(id).first()
 await ensureSchema(env)
 await db.prepare("INSERT OR IGNORE INTO ordini(stripe_session,prodotto_id,importo_cent,valuta,cliente_nome,cliente_email,note) VALUES(?,'creator-desk',2970,'eur',?,?,'Creator Desk 1.0 • digitale • 1 licenza')").bind(id,s.customer_details.name||'',email).run()
 if(sale.sent===1)return json({ok:true})
 const hold=await db.prepare('UPDATE desk_sales SET sent=? WHERE session=? AND (sent=0 OR sent>1 AND sent<?)').bind(Date.now(),id,Date.now()-120000).run()
 if(!hold.meta.changes)return json({ok:false},503)
 let ok=false
 try{ok=await brevoEmail(env,{to:email,mittente:'Giulia Di Lorenzo',da:STUDIO_EMAIL,rispondi:STUDIO_EMAIL,subject:'Il tuo Creator Desk è pronto',html:'<h1>Benvenuta, benvenuto in Creator Desk.</h1><p>Pagamento confermato. <a href="'+studio+'/api/creator-desk?key='+sale.token+'">Scarica il tuo gestionale</a></p><p><a href="'+guida+'">Apri la guida all’uso (PDF)</a>: ti accompagna dalla prima apertura al primo backup.</p><p>Conserva il file sul computer. Aprilo sempre dallo stesso percorso e browser e scarica spesso il backup. Tieni privato il link personale.</p><p>'+terms+'</p>'})}
 finally{await db.prepare('UPDATE desk_sales SET sent=? WHERE session=?').bind(ok?1:0,id).run()}
 // Prodotto digitale: con l'email partita l'ordine è già consegnato. Se l'invio fallisce resta «Da evadere».
 if(ok)await db.prepare("UPDATE ordini SET stato='consegnato',aggiornato_il=datetime('now') WHERE stripe_session=? AND stato='ricevuto'").bind(id).run().catch(()=>{})
 return json({ok},ok?200:503)
}

// Meta Conversions API: invia l'acquisto solo se al checkout c'era il consenso ai cookie di marketing.
// Variabili su Cloudflare: META_CAPI_TOKEN per lo shop, META_CAPI_TOKEN_MARKETING per Creator Desk (Gestione eventi → Impostazioni → Conversions API → Genera token).
// Facoltativa: META_TEST_EVENT_CODE per vedere gli eventi in "Prova eventi".
async function sha(v){const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(String(v).trim().toLowerCase()));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('')}
export async function capiPurchase(s,env,prodotto,pixel=pixelId,token=env.META_CAPI_TOKEN){
 const m=s.metadata||{}
 if(m.mk!=='si'||!token)return
 const cd=s.customer_details||{},a=cd.address||{},ud={em:[await sha(cd.email)]}
 const parts=(cd.name||'').trim().split(/\s+/).filter(Boolean)
 if(parts.length){ud.fn=[await sha(parts[0])];if(parts.length>1)ud.ln=[await sha(parts.slice(1).join(' '))]}
 if(a.country)ud.country=[await sha(a.country)]
 if(a.city)ud.ct=[await sha(a.city.replace(/\s+/g,''))]
 if(a.postal_code)ud.zp=[await sha(a.postal_code.replace(/\s+/g,''))]
 if(m.fbp)ud.fbp=m.fbp
 if(m.fbc)ud.fbc=m.fbc
 if(m.ip)ud.client_ip_address=m.ip
 if(m.ua)ud.client_user_agent=m.ua
 const body={data:[{event_name:'Purchase',event_time:Math.floor(Date.now()/1000),event_id:s.id,action_source:'website',event_source_url:prodotto.url,user_data:ud,custom_data:{currency:'EUR',value:prodotto.value,content_ids:[prodotto.id],content_type:'product',order_id:s.id}}]}
 if(env.META_TEST_EVENT_CODE)body.test_event_code=env.META_TEST_EVENT_CODE
 const ctl=new AbortController(),t=setTimeout(()=>ctl.abort(),5000)
 try{await fetch('https://graph.facebook.com/v26.0/'+pixel+'/events?access_token='+encodeURIComponent(token.trim()),{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body),signal:ctl.signal})}
 finally{clearTimeout(t)}
}
