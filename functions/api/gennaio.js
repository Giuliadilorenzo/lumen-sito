import {schedule} from '../_lib/gennaio.js';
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
const pdf='https://ehilumen.com/risorse/file/un-mese-di-kakebo-lumen.pdf';
const page='https://ehilumen.com/gennaio/';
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
 const sent=await brevoEmail(env,{to:email,subject:'Gennaio, facciamo i conti. Ecco il tuo Kakebo da stampare',html:`<div style="font:17px/1.55 Arial;color:#141414;max-width:560px;margin:auto;padding:22px;background:#fff8f2"><b style="color:#2b4bf2">lumen ✦ GENNAIO 2027</b><h1 style="line-height:1.04">Per cosa vuoi mettere da parte i tuoi soldi?</h1><p>Ciao! Scrivi la risposta sulla prima pagina. Basta una riga. È il motivo per cui ci ritroviamo qui ogni domenica.</p><p><a style="display:inline-block;background:#2b4bf2;color:white;border-radius:28px;padding:14px 21px" href="${pdf}">Scarica le 10 pagine del Kakebo</a></p><p>Dal 1° al 30 gennaio, ogni sera annota le spese. Se gennaio è già iniziato, apri il giorno di oggi. Non devi recuperare nulla.</p><p><a href="${page}?utm_source=brevo&utm_medium=email&utm_campaign=gennaio27#giorni">Apri le 30 attività</a> · <a href="${page}gennaio.ics">Salva le date</a></p><p>Ti arriveranno solo gli appuntamenti della sfida che devono ancora svolgersi. Se ti serve una mano, scrivi a ciao@ehilumen.com.</p><p>A presto,<br>Lumen</p><small>Ricevi il kit perché hai richiesto la challenge. <a href="https://ehilumen.com/privacy/">Privacy</a></small></div>`}).catch(()=>false);
 return json({ok:true,sent,salvato:saved});
}