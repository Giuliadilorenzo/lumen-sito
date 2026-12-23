import {open,sito,item,cent,price,linkFoglio,deliverDue} from '../_lib/kakebo-due.js'
import {pixelId} from '../_lib/desk.js'
const reply=(s,status=200,html=false)=>new Response(s,{status,headers:{'Content-Type':(html?'text/html':'text/plain')+';charset=utf-8','Cache-Control':'private, no-store','Referrer-Policy':'no-referrer','X-Robots-Tag':'noindex','X-Content-Type-Options':'nosniff'}})
const pagina=(titolo,corpo)=>`<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kakebo in due | Lumen</title><link rel="stylesheet" href="/assets/css/style.css"><body><main class="wrap prose" style="padding-block:12vh"><h1 class="h h-l">${titolo}</h1>${corpo}</main>`
// Pixel sulla pagina di conferma, solo con il consenso ai cookie di marketing. eventID = id sessione Stripe, come l'evento lato server.
const pixel=id=>"<script>try{if(localStorage.getItem('lumen-consenso')==='si'){!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','"+pixelId+"');fbq('track','PageView');fbq('track','Purchase',{value:"+price+",currency:'EUR',content_ids:['kakebo-in-due'],content_type:'product'},{eventID:'"+id+"'})}}catch(e){}</script>"
export async function onRequest({request:r,env}){
 const url=new URL(r.url),db=env.DB,p=url.searchParams
 if(url.origin!==sito||!db)return reply('La vendita non è ancora aperta.',503)
 if(r.method==='POST'){
  if(r.headers.get('Origin')!==sito)return reply('Origine non valida',403)
  if(!open||!linkFoglio(env)||!env.STRIPE_SECRET_KEY||!env.STRIPE_WEBHOOK_SECRET||!env.BREVO_API_KEY||!env.BREVO_SENDER)return reply('La vendita non è ancora aperta.',503)
  const fd=await r.formData()
  if(fd.get('accept')!=='yes')return reply('Verifica le condizioni',400)
  const f=new URLSearchParams({mode:'payment','allowed_payment_method_types[0]':'card','metadata[item]':item,'metadata[terms]':'v1','line_items[0][price_data][currency]':'eur','line_items[0][price_data][unit_amount]':String(cent),'line_items[0][price_data][product_data][name]':'Kakebo in due • foglio Google','line_items[0][quantity]':'1',success_url:sito+'/api/kakebo-in-due?order={CHECKOUT_SESSION_ID}',cancel_url:sito+'/prodotti/kakebo-in-due/','billing_address_collection':'required'})
  // Solo con il consenso ai cookie di marketing: dati per inviare l'acquisto a Meta dopo il pagamento.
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
  const resp=await fetch('https://api.stripe.com/v1/checkout/sessions',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded',Authorization:'Bearer '+env.STRIPE_SECRET_KEY.trim()},body:f.toString()})
  const s=await resp.json()
  if(!resp.ok||!s.livemode||!s.url?.startsWith('https://checkout.stripe.com/'))return reply('Pagamento al momento non disponibile. Riprova più tardi.',503)
  return Response.redirect(s.url,303)
 }
 if(r.method!=='GET')return reply('',405)
 if(p.has('order')){
  const id=p.get('order')
  if(!/^cs_live_[A-Za-z0-9]{20,150}$/.test(id))return reply('Identificativo ordine non valido',400)
  // La tabella nasce con la prima vendita: se non c'è ancora, l'ordine non è registrato.
  const lookup=()=>db.prepare('SELECT token FROM due_sales WHERE session=?').bind(id).first().catch(()=>null)
  let row=await lookup()
  if(!row&&env.STRIPE_SECRET_KEY){
   try{
    const response=await fetch('https://api.stripe.com/v1/checkout/sessions/'+id,{headers:{Authorization:'Bearer '+env.STRIPE_SECRET_KEY.trim()}})
    if(response.ok){const s=await response.json();if(s.id===id&&s.status==='complete'){await deliverDue(s,env);row=await lookup()}}
   }catch{}
  }
  if(row)return reply(pagina('Fatto. È vostro.','<p class="lead">Il pagamento è confermato. Apri il foglio con il tuo account Google e premi “Crea una copia”.</p><p><a class="btn btn-blu" href="?key='+row.token+'">Crea la mia copia</a></p><p>Poi scrivi i vostri nomi in “Inizia qui” e condividi il foglio con l’altra persona: basta una copia per tutti e due. Ti abbiamo mandato lo stesso link via email.</p>')+pixel(id),200,true)
  return reply(pagina('Un momento.','<p class="lead">Aspettiamo la conferma di Stripe. <a href="">Ricontrolla</a></p><p>Guarda anche la tua email. Se hai già pagato non pagare di nuovo: scrivi a ciao@ehilumen.com.</p>'),202,true)
 }
 if(!p.has('key'))return reply('Link richiesto',404)
 const row=await db.prepare("SELECT s.token FROM due_sales s JOIN ordini o ON o.stripe_session=s.session WHERE s.token=? AND o.stato NOT IN ('annullato','rimborsato')").bind(p.get('key')).first().catch(()=>null)
 if(!row)return reply('Link non valido. Scrivi a ciao@ehilumen.com.',404)
 const l=linkFoglio(env)
 return l?new Response(null,{status:302,headers:{Location:l,'Cache-Control':'private, no-store','Referrer-Policy':'no-referrer','X-Robots-Tag':'noindex'}}):reply('Il foglio non è disponibile in questo momento. Scrivi a ciao@ehilumen.com.',503)
}
