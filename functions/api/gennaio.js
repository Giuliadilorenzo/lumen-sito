import {schedule,mailKit} from '../_lib/gennaio.js';
async function start(env){
 await env.DB.prepare('CREATE TABLE IF NOT EXISTS gennaio_invio (giorno INTEGER PRIMARY KEY, campagna INTEGER)').run();
 if((await env.DB.prepare('SELECT COUNT(*) AS n FROM gennaio_invio WHERE campagna IS NOT NULL').first()).n>=6)return;
 let errore='';
 for(const ms of [1000,3000,6000]){
 await new Promise(resolve=>setTimeout(resolve,ms));
 const r=await (await schedule(env,true)).json();
 if(!r.error)return;
 errore=r.error;
 if(!errore.includes('no contacts'))break;
 }
 console.error('Gennaio: campagne non programmate',errore);
 // Mai in silenzio: chi si iscrive non riceverebbe le email della challenge.
 if(env.NOTIFICHE_EMAIL)await brevoEmail(env,{to:env.NOTIFICHE_EMAIL,subject:'Challenge di gennaio: email non programmate',html:'<p>Brevo non ha programmato le sei email. Motivo: '+esc(errore)+'</p><p>Riprova da ehilumen.com/admin/gennaio/</p>'}).catch(()=>false);
}
import {json,readBody,clean,isEmail,sameOrigin,brevoEmail,esc,BREVO_NEWSLETTER_LIST} from '../_lib/util.js';
import {iscrivi} from '../_lib/iscrizioni.js';
export async function onRequestPost({request,env,waitUntil}){
 if(!sameOrigin(request))return json({ok:false},403);
 if(Date.now()>=Date.parse('2027-01-30T23:00:00Z'))return json({ok:false},410);
 const b=await readBody(request).catch(()=>null);
 if(!b||b.lumen_vuoto)return json({ok:false},400);
 const email=clean(b.email,201).toLowerCase();
 if(email.length>200||!isEmail(email))return json({ok:false},400);
 const promo=b.marketing==='si';
 // Copia nel backoffice prima di Brevo: se Brevo non risponde l'iscrizione resta e si riprova da lì.
 const {saved,brevo}=await iscrivi(env,{email,fonte:'challenge-gennaio-2027'+(promo?' · consenso newsletter':''),tag:'challenge-gennaio-2027',liste:promo?[12,BREVO_NEWSLETTER_LIST]:[12]});
 if(!brevo&&!saved)return json({ok:false},503);
 if(!brevo&&env.NOTIFICHE_EMAIL)await brevoEmail(env,{to:env.NOTIFICHE_EMAIL,subject:'Iscrizione challenge da sincronizzare',html:'<p>Una nuova iscrizione a Gennaio, facciamo i conti è nel backoffice ma non ancora in Brevo. Apri Newsletter e premi Riprova.</p>'}).catch(()=>false);
 if(brevo&&env.DB)waitUntil(start(env));
 const sent=await brevoEmail(env,{to:email,subject:'Ecco il tuo Kakebo da stampare',html:mailKit()}).catch(()=>false);
 return json({ok:true,sent,salvato:saved});
}