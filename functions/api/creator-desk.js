import {studio,open,setup,version} from '../_lib/desk.js'
const reply=(s,status=200,headers={})=>new Response(s,{status,headers:{'Cache-Control':'private, no-store','Referrer-Policy':'no-referrer','X-Robots-Tag':'noindex','X-Content-Type-Options':'nosniff',...headers}})
export async function onRequest({request:r,env}){
 const url=new URL(r.url),db=env.DB
 if(url.origin!==studio||!db)return reply('Non disponibile',404)
 const p=url.searchParams
 if(r.method==='GET'&&p.has('install')&&!open)return reply(`<!doctype html><meta charset=utf-8><title>Creator Desk • Verifica</title><h1>Verifica versione 1.0 B</h1><input type=file accept=".html"><button>Verifica servizi senza addebito</button><pre></pre><script>document.querySelector('button').onclick=async()=>{let file=document.querySelector('input').files[0];if(file)document.querySelector('pre').textContent=await(await fetch('?install',{method:'POST',body:file})).text()}</script>`,200,{'Content-Type':'text/html;charset=utf-8'})
 if(r.method==='POST'){
 if(r.headers.get('Origin')!==studio)return reply('Origine non valida',403)
 let test=false;if(p.has('install')&&!open){
 if(+r.headers.get('content-length')!==326080)return reply('Dimensione errata',400)
 const buf=await r.arrayBuffer(),hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',buf)),x=>x.toString(16).padStart(2,'0')).join('')
 if(hash!==version)return reply('File non valido',400)
 await setup(db)
 await db.prepare('INSERT OR IGNORE INTO desk_files(version,content) VALUES(?,?)').bind(version,new TextDecoder().decode(buf)).run()
 const check=await db.prepare('SELECT content FROM desk_files WHERE version=?').bind(version).first()
 if(check?.content!==new TextDecoder().decode(buf))return reply('Archivio non valido')
 test=true
 const flags=['STRIPE_SECRET_KEY','STRIPE_WEBHOOK_SECRET','BREVO_API_KEY','BREVO_SENDER'].filter(k=>!env[k])
 if(flags.length)return reply('Da configurare: '+flags.join(', '))
 const br=await fetch('https://api.brevo.com/v3/smtp/email',{method:'POST',headers:{'api-key':env.BREVO_API_KEY.trim(),'content-type':'application/json'},body:JSON.stringify({sender:{email:env.BREVO_SENDER,name:'lumen'},to:[{email:'creator@example.com'}],subject:'Creator Desk test',htmlContent:'<p>Creator Desk</p>',headers:{'X-Sib-Sandbox':'drop'}})})
 if(!br.ok)return reply('Sandbox email: '+br.status)
 }
 if(!test&&!open||!env.STRIPE_SECRET_KEY||!env.STRIPE_WEBHOOK_SECRET||!env.BREVO_API_KEY||!env.BREVO_SENDER||!(await db.prepare('SELECT version FROM desk_files WHERE version=?').bind(version).first()))return reply('Vendita non disponibile',503)
 if(!test&&(await r.formData()).get('accept')!=='yes')return reply('Verifica le condizioni',400)
 const f=new URLSearchParams({mode:'payment','payment_method_types[0]':'card','metadata[item]':'creator-desk-v1','metadata[terms]':'v1','line_items[0][price_data][currency]':'eur','line_items[0][price_data][unit_amount]':'2970','line_items[0][price_data][product_data][name]':'Creator Desk • Lumen Studio','line_items[0][quantity]':'1',success_url:studio+'/api/creator-desk?order={CHECKOUT_SESSION_ID}',cancel_url:studio+'/creator-desk/','billing_address_collection':'required'})
 if(test){ f.set("expires_at",String(Math.floor(Date.now()/1000)+1920));f.set("metadata[item]","desk-check-only") }
 const resp=await fetch('https://api.stripe.com/v1/checkout/sessions',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded',Authorization:'Bearer '+env.STRIPE_SECRET_KEY.trim()},body:f.toString()})
 const s=await resp.json()
 if(test)return reply('Archiviazione OK · Brevo sandbox OK · Stripe '+resp.status+' · live '+!!s.livemode+' · '+s.amount_total+' '+s.currency+' · URL checkout '+!!s.url+' · '+([s.error?.code,s.error?.param,s.error?.message?.replace(/(?:sk|rk|pk)_(?:live|test)_\S+/g,'[omesso]').slice(0,320)].join(' ')))
 if(!resp.ok||!s.livemode||!s.url?.startsWith('https://checkout.stripe.com/'))return reply('Pagamento al momento non disponibile. Riprova più tardi.',503)
 return Response.redirect(s.url,303)
 }
 if(r.method!=='GET')return reply('',405)
 if(p.has('order')){
 const row=await db.prepare('SELECT token FROM desk_sales WHERE session=?').bind(p.get('order')).first()
 if(row)return reply('<meta charset=utf-8><title>Lumen Studio</title><main style="font:22px system-ui;padding:8%"><h1>Pagamento ricevuto.</h1><a href="?key='+row.token+'">Scarica Creator Desk</a><p>Apri il file sul computer e conserva il backup dei dati.</p></main>',200,{'Content-Type':'text/html;charset=utf-8'})
 return reply('<meta charset=utf-8><title>Lumen Studio</title><p>Attendiamo la conferma di Stripe. <button onclick="location.reload()">Ricontrolla</button></p><p>Controlla la tua email. Se hai già pagato, non pagare di nuovo e scrivi a ciao@ehilumen.com.</p>',202,{'Content-Type':'text/html;charset=utf-8'})
 }
 if(!p.has('key'))return reply('Link richiesto',404)
 const row=await db.prepare("SELECT f.content FROM desk_sales s JOIN desk_files f ON s.version=f.version JOIN ordini o ON o.stripe_session=s.session WHERE s.token=? AND o.stato NOT IN ('annullato','rimborsato')").bind(p.get('key')).first()
 return row?reply(row.content,200,{'Content-Type':'application/octet-stream','Content-Disposition':'attachment; filename="Creator-Desk.html"'}):reply('Link non valido',404)
}
