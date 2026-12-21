import {brevoEmail,json} from './util.js'
export const version='50816691a49bdae88fc82ac6e695c1cad20c22a265276b87d3cb396041e9e48f'
export const studio='https://studio.ehilumen.com'
export const open=true
export const terms="Venditore: Lumen Studio di Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia, Italia. Tel. 3315949004, ciao@ehilumen.com. Creator Desk 1.0, licenza individuale per uso anche professionale. Prezzo totale 29,70 € una tantum. Dopo il pagamento ricevi via email e sulla pagina di conferma un link personale per scaricare il file HTML. Conservane una copia. Richiede computer, browser moderno con JavaScript e memoria locale. Salva periodicamente il backup JSON. Nessun servizio cloud o abbonamento. Puoi usare e condividere i materiali che crei, senza rivendere o distribuire il software. Per i consumatori il termine di recesso è di 14 giorni dalla conclusione del contratto. Con la tua richiesta espressa di esecuzione immediata e la tua accettazione della perdita del diritto, il recesso viene meno all’inizio della fornitura digitale. Fino a quel momento puoi scrivere a ciao@ehilumen.com indicando nome, ordine, data e volontà di recedere. Resta ferma la garanzia legale di conformità, inclusi i rimedi previsti dalla legge. Per assistenza e reclami contatta il venditore. Confermiamo la tua richiesta espressa di fornitura immediata e la tua accettazione della perdita del diritto di recesso con l’inizio della fornitura."
export async function setup(db){
 await db.prepare('CREATE TABLE IF NOT EXISTS desk_files (version TEXT PRIMARY KEY, content TEXT NOT NULL)').run()
 await db.prepare('CREATE TABLE IF NOT EXISTS desk_sales (session TEXT PRIMARY KEY, token TEXT UNIQUE, version TEXT, email TEXT, created INTEGER, sent INTEGER DEFAULT 0)').run()
}
export async function deliver(s,env){
 if(!s.livemode||s.mode!=='payment'||s.payment_status!=='paid'||s.amount_total!==2970||s.currency!=='eur'||s.metadata?.item!=='creator-desk-v1'||!s.customer_details?.email)return json({ok:false},400)
 const db=env.DB,id=s.id,email=s.customer_details.email
 await setup(db)
 await db.prepare('INSERT OR IGNORE INTO desk_sales(session,token,version,email,created) VALUES(?,?,?,?,?)').bind(id,crypto.randomUUID(),version,email,Date.now()).run()
 const sale=await db.prepare('SELECT * FROM desk_sales WHERE session=?').bind(id).first()
 await db.prepare("INSERT OR IGNORE INTO ordini(stripe_session,importo_cent,valuta,cliente_nome,cliente_email,note) VALUES(?,2970,'eur',?,?,'Creator Desk 1.0 • digitale • 1 licenza')").bind(id,s.customer_details.name||'',email).run()
 if(sale.sent===1)return json({ok:true})
 const hold=await db.prepare('UPDATE desk_sales SET sent=? WHERE session=? AND (sent=0 OR sent>1 AND sent<?)').bind(Date.now(),id,Date.now()-120000).run()
 if(!hold.meta.changes)return json({ok:false},503)
 let ok=false
 try{ok=await brevoEmail(env,{to:email,subject:'Il tuo Creator Desk è pronto • Lumen Studio',html:'<h1>Benvenuta, benvenuto in Creator Desk.</h1><p>Pagamento confermato. <a href="'+studio+'/api/creator-desk?key='+sale.token+'">Scarica il tuo gestionale</a></p><p>Conserva il file sul computer. Aprilo sempre dallo stesso percorso e browser e scarica spesso il backup. Tieni privato il link personale.</p><p>'+terms+'</p>'})}
 finally{await db.prepare('UPDATE desk_sales SET sent=? WHERE session=?').bind(ok?1:0,id).run()}
 return json({ok},ok?200:503)
}
