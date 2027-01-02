import {conNome} from '../_lib/nome-stripe.js'
import {studio,STUDIO_EMAIL,studiVecchi,guida,open,deliver,version,pixelId,price} from '../_lib/desk.js'
const reply=(s,status=200,headers={})=>new Response(s,{status,headers:{'Cache-Control':'private, no-store','Referrer-Policy':'no-referrer','X-Robots-Tag':'noindex','X-Content-Type-Options':'nosniff',...headers}})
// Pixel sulla pagina di conferma, solo se il visitatore ha accettato i cookie di marketing sul sito.
// eventID = id della sessione Stripe, lo stesso dell'evento lato server: Meta tiene un solo acquisto.
const pixel=id=>"<script>try{if(localStorage.getItem('lumen-consenso')==='si'){!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','"+pixelId+"');fbq('track','PageView');fbq('track','Purchase',{value:"+price+",currency:'EUR',content_ids:['creator-desk'],content_type:'product'},{eventID:'"+id+"'})}}catch(e){}</script>"
// Correzione 1.0.2 applicata alla consegna: negli attributi oninput/onclick il nome "write" richiama
// document.write e cancella la pagina appena si scrive in un campo. Vale anche per chi riscarica dal suo link.
export const correggi=c=>c.replace(/\bwrite\(/g,'scrivi(').replace('</style>','.blue button:not(:hover){color:#141414}</style>').replace('Creator Desk 1.0.1','Creator Desk 1.0.2')
export async function onRequest({request:r,env}){
 const url=new URL(r.url),db=env.DB
 if(![studio,...studiVecchi].includes(url.origin)||!db)return reply('Non disponibile',404)
 const p=url.searchParams
 if(r.method==='POST'){
 if(r.headers.get('Origin')!==url.origin)return reply('Origine non valida',403)
 if(!open||!env.STRIPE_SECRET_KEY||!env.STRIPE_WEBHOOK_SECRET||!env.BREVO_API_KEY||!env.BREVO_SENDER||!(await db.prepare('SELECT version FROM desk_files WHERE version=?').bind(version).first()))return reply('Vendita non disponibile',503)
 const fd=await r.formData()
 if(fd.get('accept')!=='yes')return reply('Verifica le condizioni',400)
 const f=new URLSearchParams({mode:'payment','allowed_payment_method_types[0]':'card','metadata[item]':'creator-desk-v1','metadata[terms]':'v1','line_items[0][price_data][currency]':'eur','line_items[0][price_data][unit_amount]':'2970','line_items[0][price_data][product_data][name]':'Creator Desk','line_items[0][quantity]':'1',success_url:studio+'/api/creator-desk?order={CHECKOUT_SESSION_ID}',cancel_url:studio+'/creator-desk/','billing_address_collection':'required'})
 // Solo con il consenso ai cookie di marketing: dati per inviare l'acquisto a Meta (Conversions API) dopo il pagamento.
 if(fd.get('mk')==='si'){
  f.set('metadata[mk]','si')
  const ok=(v,re)=>typeof v==='string'&&re.test(v)?v:''
  const fbp=ok(fd.get('fbp'),/^fb\.\d\.\d{10,14}\.\d{1,25}$/),fbc=ok(fd.get('fbc'),/^fb\.\d\.\d{10,14}\.[\w-]{1,400}$/)
  if(fbp)f.set('metadata[fbp]',fbp)
  if(fbc)f.set('metadata[fbc]',fbc.slice(0,500))
  const ip=r.headers.get('CF-Connecting-IP')||'',ua=r.headers.get('User-Agent')||''
  if(ip)f.set('metadata[ip]',ip.slice(0,100))
  if(ua)f.set('metadata[ua]',ua.slice(0,500))
 }
 const resp=await conNome(f,async x=>{const q=await fetch('https://api.stripe.com/v1/checkout/sessions',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded',Authorization:'Bearer '+env.STRIPE_SECRET_KEY.trim()},body:x.toString()});return{ok:q.ok,dati:await q.json()}})
 const s=resp.dati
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
 if(row)return reply('<meta charset=utf-8><title>Creator Desk | Giulia Di Lorenzo</title><main style="font:22px system-ui;padding:8%"><h1>Pagamento ricevuto.</h1><a href="?key='+row.token+'">Scarica Creator Desk</a><p><a href="'+guida+'" target="_blank" rel="noopener">Apri la guida all’uso (PDF)</a></p><p>Apri il file sul computer e conserva il backup dei dati.</p></main>'+pixel(id),200,{'Content-Type':'text/html;charset=utf-8'})
 return reply('<meta charset=utf-8><title>Creator Desk | Giulia Di Lorenzo</title><p>Attendiamo la conferma di Stripe. <button onclick="location.reload()">Ricontrolla</button></p><p>Controlla la tua email. Se hai già pagato, non pagare di nuovo e scrivi a '+STUDIO_EMAIL+'.</p>',202,{'Content-Type':'text/html;charset=utf-8'})
 }
 if(!p.has('key'))return reply('Link richiesto',404)
 const row=await db.prepare("SELECT f.content FROM desk_sales s JOIN desk_files f ON s.version=f.version JOIN ordini o ON o.stripe_session=s.session WHERE s.token=? AND o.stato NOT IN ('annullato','rimborsato')").bind(p.get('key')).first()
 return row?reply(correggi(row.content),200,{'Content-Type':'application/octet-stream','Content-Disposition':'attachment; filename="Creator-Desk.html"'}):reply('Link non valido',404)
}
