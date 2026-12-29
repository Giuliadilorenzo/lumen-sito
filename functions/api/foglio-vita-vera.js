import {sito,id,item,pagina,prepara,prodotto,prenota,libera,registraFoglio,MIN_PAGAMENTO} from '../_lib/foglio-adesivi.js'
import {pixelId} from '../_lib/desk.js'
import {json} from '../_lib/util.js'
// Acquisto del foglio adesivi Vita vera su Stripe, con prenotazione del pezzo durante il pagamento.
const COOKIE='lumen-foglio'
const vai=(dove,cookie)=>new Response(null,{status:303,headers:{Location:dove,'Cache-Control':'no-store',...(cookie===undefined?{}:{'Set-Cookie':`${COOKIE}=${cookie}; Path=/api/foglio-vita-vera; Max-Age=${cookie?2700:0}; HttpOnly; Secure; SameSite=Lax`})}})
const avviso=(k,cookie)=>vai(sito+pagina+'?avviso='+k+'#acquista',cookie)
const mio=r=>((r.headers.get('Cookie')||'').match(/(?:^|; )lumen-foglio=([0-9a-f-]{36})/)||[])[1]||''
const stripe=(env,percorso,corpo)=>fetch('https://api.stripe.com/v1/checkout/sessions'+percorso,{method:corpo===undefined?'GET':'POST',headers:{Authorization:'Bearer '+env.STRIPE_SECRET_KEY.trim(),...(corpo===undefined?{}:{'Content-Type':'application/x-www-form-urlencoded'})},body:corpo})
const attiva=env=>env.STRIPE_SECRET_KEY&&env.STRIPE_WEBHOOK_SECRET&&env.BREVO_API_KEY&&env.BREVO_SENDER
const html=(titolo,corpo,status=200)=>new Response(`<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Foglio Vita vera | Lumen</title><link rel="stylesheet" href="/assets/css/style.css"><body><main class="wrap prose" style="padding-block:12vh"><h1 class="h h-l">${titolo}</h1>${corpo}</main>`,{status,headers:{'Content-Type':'text/html;charset=utf-8','Cache-Control':'private, no-store','Referrer-Policy':'no-referrer','X-Robots-Tag':'noindex'}})
// Pixel sulla conferma, solo con il consenso ai cookie. eventID = id sessione Stripe, come l'evento lato server.
const pixel=(ordine,valore)=>"<script>try{if(localStorage.getItem('lumen-consenso')==='si'){!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','"+pixelId+"');fbq('track','PageView');fbq('track','Purchase',{value:"+valore+",currency:'EUR',content_ids:['"+id+"'],content_type:'product'},{eventID:'"+ordine+"'})}}catch(e){}</script>"

export async function onRequest({request:r,env}){
 const url=new URL(r.url),p=url.searchParams,db=env.DB
 // Solo sul sito vero: nelle anteprime il database potrebbe essere quello di produzione.
 if(url.origin!==sito||!db)return r.method==='POST'?html('Anteprima.','<p class="lead">In questa anteprima il pagamento è spento.</p>',503):json({ok:false},503)
 if(r.method==='POST'){
  if(r.headers.get('Origin')!==sito)return new Response('Origine non valida',{status:403})
  if(!attiva(env))return avviso('pausa')
  await prepara(env)
  // Chi torna indietro dal pagamento riprende il suo, senza trovare il pezzo occupato da sé.
  const vecchio=mio(r)
  if(vecchio){
   const x=await db.prepare('SELECT url FROM foglio_prenotazioni WHERE token=? AND scade>?').bind(vecchio,Date.now()+15*60000).first()
   if(x?.url)return vai(x.url)
  }
  const q=await prodotto(env)
  if(!q||q.stato!=='attivo'||!(q.scorte>0))return avviso('esaurito')
  const token=crypto.randomUUID()
  if(!await prenota(env,token))return avviso('occupato')
  const fd=await r.formData().catch(()=>new FormData())
  const f=new URLSearchParams({mode:'payment',locale:'it','allowed_payment_method_types[0]':'card','metadata[item]':item,'metadata[token]':token,'line_items[0][quantity]':'1','line_items[0][price_data][currency]':'eur','line_items[0][price_data][unit_amount]':String(q.prezzo_cent),'line_items[0][price_data][product_data][name]':'Foglio adesivi Vita vera','line_items[0][price_data][product_data][description]':'Foglio A5, 13 adesivi. Spedizione gratuita in Italia.','line_items[0][price_data][product_data][images][0]':sito+'/assets/img/adesivi/foglio-04-vita-vera.webp','shipping_address_collection[allowed_countries][0]':'IT',billing_address_collection:'auto',expires_at:String(Math.floor(Date.now()/1000)+MIN_PAGAMENTO*60),success_url:sito+'/api/foglio-vita-vera?order={CHECKOUT_SESSION_ID}',cancel_url:sito+'/api/foglio-vita-vera?annulla=1'})
  if(fd.get('mk')==='si'){
   f.set('metadata[mk]','si')
   const ok=(v,re)=>typeof v==='string'&&re.test(v)?v.slice(0,500):''
   for(const [k,v] of [['fbp',ok(fd.get('fbp'),/^fb\.\d\.\d{10,14}\.\d{1,25}$/)],['fbc',ok(fd.get('fbc'),/^fb\.\d\.\d{10,14}\.[\w-]{1,400}$/)],['ip',(r.headers.get('CF-Connecting-IP')||'').slice(0,100)],['ua',(r.headers.get('User-Agent')||'').slice(0,500)]])if(v)f.set(`metadata[${k}]`,v)
  }
  let s={},ok=false
  try{const x=await stripe(env,'',f.toString());s=await x.json();ok=x.ok&&s.livemode&&s.url?.startsWith('https://checkout.stripe.com/')}catch{}
  if(!ok){console.error('Foglio Vita vera:',s.error?.message||'sessione non valida');await libera(env,token);return avviso('pausa')}
  await db.prepare('UPDATE foglio_prenotazioni SET sessione=?,url=? WHERE token=?').bind(s.id,s.url,token).run()
  return vai(s.url,token)
 }
 if(r.method!=='GET')return new Response('',{status:405})
 if(p.has('annulla')){
  // Il pezzo torna libero solo se Stripe conferma che quel pagamento è chiuso e non più pagabile.
  const token=mio(r)
  if(token&&attiva(env)){
   await prepara(env)
   const x=await db.prepare('SELECT sessione FROM foglio_prenotazioni WHERE token=?').bind(token).first()
   if(x?.sessione){const e=await stripe(env,'/'+x.sessione+'/expire','').catch(()=>null);if(e?.ok)await libera(env,token)}
  }
  return vai(sito+pagina+'#acquista','')
 }
 if(p.has('order')){
  const ordine=p.get('order')
  if(!/^cs_live_[A-Za-z0-9]{20,150}$/.test(ordine))return new Response('Identificativo ordine non valido',{status:400})
  try{
   const x=await stripe(env,'/'+ordine),s=await x.json()
   if(x.ok&&s.id===ordine&&s.metadata?.item===item&&(await registraFoglio(s,env)).ok)
    return html('Fatto. È tuo.','<p class="lead">Il pagamento è confermato. Il foglio Vita vera parte entro 1 giorno lavorativo, in busta con Posta Ordinaria.</p><p>Ti abbiamo mandato un’email con il riepilogo.</p><p><a class="btn btn-blu" href="/shop/">Torna allo shop</a></p>'+pixel(ordine,(s.amount_total/100).toFixed(2)))
  }catch(e){console.error('Foglio Vita vera, conferma:',String(e&&e.message))}
  return html('Un momento.','<p class="lead">Aspettiamo la conferma di Stripe. <a href="">Ricontrolla</a></p><p>Se hai già pagato non pagare di nuovo: scrivi a ciao@ehilumen.com.</p>',202)
 }
 // Stato per la pagina e per la scheda dello shop.
 await prepara(env)
 const q=await prodotto(env)
 return json({ok:true,prezzo:q?q.prezzo_cent/100:null,scorte:q&&q.stato==='attivo'?Math.max(0,q.scorte||0):0})
}
