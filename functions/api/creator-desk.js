import {studio,open,deliver,version} from '../_lib/desk.js'
const reply=(s,status=200,headers={})=>new Response(s,{status,headers:{'Cache-Control':'private, no-store','Referrer-Policy':'no-referrer','X-Robots-Tag':'noindex','X-Content-Type-Options':'nosniff',...headers}})
export async function onRequest({request:r,env}){
 const url=new URL(r.url),db=env.DB
 if(url.origin!==studio||!db)return reply('Non disponibile',404)
 const p=url.searchParams
 if(r.method==='POST'){
 if(r.headers.get('Origin')!==studio)return reply('Origine non valida',403)
 if(!open||!env.STRIPE_SECRET_KEY||!env.STRIPE_WEBHOOK_SECRET||!env.BREVO_API_KEY||!env.BREVO_SENDER||!(await db.prepare('SELECT version FROM desk_files WHERE version=?').bind(version).first()))return reply('Vendita non disponibile',503)
 if((await r.formData()).get('accept')!=='yes')return reply('Verifica le condizioni',400)
 const f=new URLSearchParams({mode:'payment','allowed_payment_method_types[0]':'card','metadata[item]':'creator-desk-v1','metadata[terms]':'v1','line_items[0][price_data][currency]':'eur','line_items[0][price_data][unit_amount]':'2970','line_items[0][price_data][product_data][name]':'Creator Desk • Lumen Studio','line_items[0][quantity]':'1',success_url:studio+'/api/creator-desk?order={CHECKOUT_SESSION_ID}',cancel_url:studio+'/creator-desk/','billing_address_collection':'required'})
 const resp=await fetch('https://api.stripe.com/v1/checkout/sessions',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded',Authorization:'Bearer '+env.STRIPE_SECRET_KEY.trim()},body:f.toString()})
 const s=await resp.json()
 if(!resp.ok||!s.livemode||!s.url?.startsWith('https://checkout.stripe.com/'))return reply('Pagamento al momento non disponibile. Riprova più tardi.',503)
 return Response.redirect(s.url,303)
 }
 if(r.method!=='GET')return reply('',405)
 if(p.has('order')){
 const id=p.get('order')
 if(!/^cs_live_[A-Za-z0-9]{20,150}$/.test(id))return reply('Identificativo ordine non valido',400)
 const lookup=()=>db.prepare('SELECT token FROM desk_sales WHERE session=?').bind(id).first()
 let row=await lookup()
 if(!row){
   try{
    const response=await fetch('https://api.stripe.com/v1/checkout/sessions/'+id,{headers:{Authorization:'Bearer '+env.STRIPE_SECRET_KEY.trim()}})
    if(response.ok){const s=await response.json();if(s.id===id&&s.status==='complete'){await deliver(s,env);row=await lookup()}}
   }catch{}
 }
 if(row)return reply('<meta charset=utf-8><title>Lumen Studio</title><main style="font:22px system-ui;padding:8%"><h1>Pagamento ricevuto.</h1><a href="?key='+row.token+'">Scarica Creator Desk</a><p>Apri il file sul computer e conserva il backup dei dati.</p></main>',200,{'Content-Type':'text/html;charset=utf-8'})
 return reply('<meta charset=utf-8><title>Lumen Studio</title><p>Attendiamo la conferma di Stripe. <button onclick="location.reload()">Ricontrolla</button></p><p>Controlla la tua email. Se hai già pagato, non pagare di nuovo e scrivi a ciao@ehilumen.com.</p>',202,{'Content-Type':'text/html;charset=utf-8'})
 }
 if(!p.has('key'))return reply('Link richiesto',404)
 const row=await db.prepare("SELECT f.content FROM desk_sales s JOIN desk_files f ON s.version=f.version JOIN ordini o ON o.stripe_session=s.session WHERE s.token=? AND o.stato NOT IN ('annullato','rimborsato')").bind(p.get('key')).first()
 return row?reply(row.content,200,{'Content-Type':'application/octet-stream','Content-Disposition':'attachment; filename="Creator-Desk.html"'}):reply('Link non valido',404)
}
