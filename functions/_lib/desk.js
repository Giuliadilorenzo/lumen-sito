import {brevoEmail,brevoUpsertContact,BREVO_CLIENTI_DESK_LIST,json} from './util.js'
import {ensureSchema} from './schema.js'
export const version='50816691a49bdae88fc82ac6e695c1cad20c22a265276b87d3cb396041e9e48f'
export const studio='https://studio.ehilumen.com'
export const open=true
export const pixelId='1525568139508109'
export const price='29.70'
// Prova d'acquisto con Stripe in modalità test: attiva solo se STRIPE_PROVA=si (variabile del solo ambiente Preview
// di Cloudflare Pages) e solo su un indirizzo di anteprima. Gli ordini di prova hanno stato 'prova' e non contano nel back office.
export function provaAttiva(env,url){const h=url.hostname;return String(env.STRIPE_PROVA||'').trim().toLowerCase()==='si'&&h.endsWith('.lumen-sito.pages.dev')}
export const terms="Venditore: Lumen Studio di Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia, Italia. Tel. 3315949004, ciao@ehilumen.com. Creator Desk 1.0, licenza individuale per uso anche professionale. Prezzo totale 29,70 € una tantum. Dopo il pagamento ricevi via email e sulla pagina di conferma un link personale per scaricare il file HTML. Conservane una copia. Richiede computer, browser moderno con JavaScript e memoria locale. Salva periodicamente il backup JSON. Nessun servizio cloud o abbonamento. Puoi usare e condividere i materiali che crei, senza rivendere o distribuire il software. Per i consumatori il termine di recesso è di 14 giorni dalla conclusione del contratto. Con la tua richiesta espressa di esecuzione immediata e la tua accettazione della perdita del diritto, il recesso viene meno all’inizio della fornitura digitale. Fino a quel momento puoi scrivere a ciao@ehilumen.com indicando nome, ordine, data e volontà di recedere. Resta ferma la garanzia legale di conformità, inclusi i rimedi previsti dalla legge. Per assistenza e reclami contatta il venditore. Confermiamo la tua richiesta espressa di fornitura immediata e la tua accettazione della perdita del diritto di recesso con l’inizio della fornitura."
export async function setup(db){
 await db.prepare('CREATE TABLE IF NOT EXISTS desk_files (version TEXT PRIMARY KEY, content TEXT NOT NULL)').run()
 await db.prepare('CREATE TABLE IF NOT EXISTS desk_sales (session TEXT PRIMARY KEY, token TEXT UNIQUE, version TEXT, email TEXT, created INTEGER, sent INTEGER DEFAULT 0)').run()
}
export async function deliver(s,env,base=studio){
 const prova=s.livemode===false&&s.metadata?.prova==='si'&&String(env.STRIPE_PROVA||'').trim().toLowerCase()==='si'&&base!==studio
 if(!(s.livemode||prova)||s.mode!=='payment'||s.payment_status!=='paid'||s.amount_total!==2970||s.currency!=='eur'||s.metadata?.item!=='creator-desk-v1'||!s.customer_details?.email)return json({ok:false},400)
 const db=env.DB,id=s.id,email=s.customer_details.email
 await setup(db)
 const nuova=await db.prepare('INSERT OR IGNORE INTO desk_sales(session,token,version,email,created) VALUES(?,?,?,?,?)').bind(id,crypto.randomUUID(),version,email,Date.now()).run()
 // Una sola volta per ordine (webhook e pagina di conferma possono arrivare entrambi).
 if(nuova.meta?.changes){
  if(!prova)await capiPurchase(s,env).catch(()=>{})
  // Lista clienti, non promozionale: nessuna iscrizione alla newsletter. Le prove non entrano nella lista.
  if(!prova&&!await brevoUpsertContact(env,email,{},[BREVO_CLIENTI_DESK_LIST]).catch(()=>false))console.error('Creator Desk: cliente non aggiunto alla lista Brevo')
 }
 const sale=await db.prepare('SELECT * FROM desk_sales WHERE session=?').bind(id).first()
 await ensureSchema(env)
 await db.prepare("INSERT OR IGNORE INTO ordini(stripe_session,prodotto_id,importo_cent,valuta,cliente_nome,cliente_email,note,stato) VALUES(?,'creator-desk',2970,'eur',?,?,?,?)").bind(id,s.customer_details.name||'',email,(prova?'PROVA (Stripe test, non conta) • ':'')+'Creator Desk 1.0 • digitale • 1 licenza',prova?'prova':'ricevuto').run()
 if(sale.sent===1)return json({ok:true})
 const hold=await db.prepare('UPDATE desk_sales SET sent=? WHERE session=? AND (sent=0 OR sent>1 AND sent<?)').bind(Date.now(),id,Date.now()-120000).run()
 if(!hold.meta.changes)return json({ok:false},503)
 let ok=false
 try{ok=await brevoEmail(env,{to:email,subject:(prova?'[PROVA] ':'')+'Il tuo Creator Desk è pronto • Lumen Studio',html:(prova?'<p><b>PROVA</b>: pagamento di test, nessun addebito reale.</p>':'')+'<h1>Benvenuta, benvenuto in Creator Desk.</h1><p>Pagamento confermato. <a href="'+base+'/api/creator-desk?key='+sale.token+'">Scarica il tuo gestionale</a></p><p>Conserva il file sul computer. Aprilo sempre dallo stesso percorso e browser e scarica spesso il backup. Tieni privato il link personale.</p><p>'+terms+'</p>'})}
 finally{await db.prepare('UPDATE desk_sales SET sent=? WHERE session=?').bind(ok?1:0,id).run()}
 return json({ok},ok?200:503)
}

// Meta Conversions API: invia l'acquisto solo se al checkout c'era il consenso ai cookie di marketing.
// Variabile su Cloudflare: META_CAPI_TOKEN (Gestione eventi → Impostazioni → Conversions API → Genera token).
// Facoltativa: META_TEST_EVENT_CODE per vedere gli eventi in "Prova eventi".
async function sha(v){const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(String(v).trim().toLowerCase()));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('')}
export async function capiPurchase(s,env){
 const m=s.metadata||{}
 if(m.mk!=='si'||!env.META_CAPI_TOKEN)return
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
 const body={data:[{event_name:'Purchase',event_time:Math.floor(Date.now()/1000),event_id:s.id,action_source:'website',event_source_url:studio+'/creator-desk/',user_data:ud,custom_data:{currency:'EUR',value:Number(price),content_ids:['creator-desk'],content_type:'product',order_id:s.id}}]}
 if(env.META_TEST_EVENT_CODE)body.test_event_code=env.META_TEST_EVENT_CODE
 const ctl=new AbortController(),t=setTimeout(()=>ctl.abort(),5000)
 try{await fetch('https://graph.facebook.com/v26.0/'+pixelId+'/events?access_token='+encodeURIComponent(env.META_CAPI_TOKEN.trim()),{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body),signal:ctl.signal})}
 finally{clearTimeout(t)}
}
