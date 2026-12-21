import {brevoEmail,json} from './util.js'
export const version='30a32d3d4c7b46e5bccaa7d34d6a0fb9c150558819730df8152a2ae23305708f'
export const studio='https://studio.ehilumen.com'
export const open=false
export const terms='Creator Desk 1.0 · Lumen Studio. Licenza individuale, pagamento unico di 29,70 € e download immediato. File HTML per computer con browser moderno. Dati locali e backup manuale. Per assistenza scrivi a ciao@ehilumen.com.'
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
