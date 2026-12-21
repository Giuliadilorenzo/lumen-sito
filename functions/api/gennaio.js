import {schedule} from '../_lib/gennaio.js';
async function start(env){
 await env.DB.prepare('CREATE TABLE IF NOT EXISTS gennaio_invio (giorno INTEGER PRIMARY KEY, campagna INTEGER)').run();
 if((await env.DB.prepare('SELECT COUNT(*) AS n FROM gennaio_invio WHERE campagna IS NOT NULL').first()).n>=6)return;
 for(const ms of [1000,3000,6000]){
 await new Promise(resolve=>setTimeout(resolve,ms));
 const r=await (await schedule(env,true)).json();
 if(!r.error)return;
 if(!r.error.includes('no contacts')){console.error(r.error);return}
 }
 console.error('Gennaio: verificare iscrizione in Brevo');
}
import {json,readBody,clean,isEmail,sameOrigin,brevoUpsertContact,brevoEmail,BREVO_NEWSLETTER_LIST} from '../_lib/util.js';
const pdf='https://ehilumen.com/risorse/file/un-mese-di-kakebo-lumen.pdf';
const page='https://ehilumen.com/gennaio/';
export async function onRequestPost({request,env,waitUntil}){
 if(!sameOrigin(request))return json({ok:false},403);
 if(Date.now()>=Date.parse('2027-01-30T23:00:00Z'))return json({ok:false},410);
 const b=await readBody(request).catch(()=>null);
 if(!b||b.website)return json({ok:false},400);
 const email=clean(b.email,201).toLowerCase();
 if(email.length>200||!isEmail(email))return json({ok:false},400);
 const promo=b.marketing==='si';
 const ok=await brevoUpsertContact(env,email,{FONTE:'challenge-gennaio-2027'},promo?[12,BREVO_NEWSLETTER_LIST]:[12]).catch(()=>false);
 if(!ok)return json({ok:false},503);
 if(env.DB)waitUntil(start(env));
 if(promo&&env.DB){
  try{await env.DB.prepare('INSERT INTO iscritti (email,fonte,brevo_ok) VALUES (?,?,1) ON CONFLICT(email) DO UPDATE SET fonte=excluded.fonte,brevo_ok=1').bind(email,'challenge-gennaio-2027 · consenso newsletter').run()}catch{console.error('Gennaio: copia locale newsletter non riuscita')}
 }
 const sent=await brevoEmail(env,{to:email,subject:'Gennaio, facciamo i conti. Ecco il tuo Kakebo da stampare',html:`<div style="font:17px/1.55 Arial;color:#141414;max-width:560px;margin:auto;padding:22px;background:#fff8f2"><b style="color:#2b4bf2">lumen ✦ GENNAIO 2027</b><h1 style="line-height:1.04">Per cosa vuoi mettere da parte i tuoi soldi?</h1><p>Ciao! Scrivi la risposta sulla prima pagina. Basta una riga. È il motivo per cui ci ritroviamo qui ogni domenica.</p><p><a style="display:inline-block;background:#2b4bf2;color:white;border-radius:28px;padding:14px 21px" href="${pdf}">Scarica le 10 pagine del Kakebo</a></p><p>Dal 1° al 30 gennaio, ogni sera annota le spese. Se gennaio è già iniziato, apri il giorno di oggi. Non devi recuperare nulla.</p><p><a href="${page}?utm_source=brevo&utm_medium=email&utm_campaign=gennaio27#giorni">Apri le 30 attività</a> · <a href="${page}gennaio.ics">Salva le date</a></p><p>Ti arriveranno solo gli appuntamenti della sfida che devono ancora svolgersi. Se ti serve una mano, scrivi a ciao@ehilumen.com.</p><p>A presto,<br>Lumen</p><small>Ricevi il kit perché hai richiesto la challenge. <a href="https://ehilumen.com/privacy/">Privacy</a></small></div>`}).catch(()=>false);
 return json({ok:true,sent});
}