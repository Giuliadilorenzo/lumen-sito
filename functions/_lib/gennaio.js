import {json} from './util.js';
// Solo amministratori autenticati dal middleware Access. Nessun destinatario fornito dal client.
// Una mail = una cosa da fare. [giorno, oggetto, anteprima, titolo, passi, riga finale, pulsante]
export const emails=[
 [1,'Stasera scrivi la prima spesa','Bastano due minuti e una penna.','Giorno 1.<br>Si parte.',
  ['Scrivi per cosa vuoi mettere da parte i soldi, e quanto.','Stasera segna cosa hai speso.'],'Non hai speso niente? Scrivi zero.','Apri il giorno 1'],
 [3,'Quale spesa rifaresti domani?','Cerchiane una. Anche se è un optional.','Quale spesa rifaresti domani?',
  ['Somma le spese dei primi tre giorni.','Cerchia quella che rifaresti subito.'],'Raccontacela nelle storie con #ehilumen. Senza cifre.','Apri il giorno 3'],
 [10,'Indovina quanto hai speso','Prima la stima, poi la somma vera.','Prima indovina.<br>Poi somma.',
  ['Scrivi quanto pensi di aver speso dal 4 al 10 gennaio.','Fai la somma vera.','Guarda la differenza.'],'','Apri il giorno 10'],
 [17,'Fretta, gioia o noia?','Scegli una spesa e scrivi perché.','Perché l’hai comprato?',
  ['Somma le spese dall’11 al 17.','Scegline una e scrivi accanto il perché: fretta, gioia, noia.'],'Hai saltato qualche sera? Riparti da oggi.','Apri il giorno 17'],
 [24,'Una spesa da tenere, una da rivedere','Mancano sei giorni alla fine.','Questa la tengo.<br>Questa no.',
  ['Somma le spese dal 18 al 24.','Scegli una spesa da tenere e una da rivedere.'],'Sabato chiudiamo i conti.','Apri il giorno 24'],
 [30,'Quanto ti è rimasto?','Ultimo giorno: facciamo i conti.','Giorno 30.<br>Quanto ti è rimasto?',
  ['Prendi le entrate di gennaio e togli tutte le spese.','Confronta il risultato con l’obiettivo del giorno 1.','Scrivi una cosa da cambiare a febbraio.'],'Questa è l’ultima mail. Grazie per aver fatto i conti con noi.','Apri il giorno 30']
];
const root='https://ehilumen.com';
export const pdf=root+'/risorse/file/un-mese-di-kakebo-lumen.pdf';
const colori=[['#2B4BF2','#ffffff'],['#F6BFD3','#1E2140'],['#C9E36B','#1E2140']];
export function mail({anteprima,titolo,passi,finale,cta,link,piede}){
 return `<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"></head>
<body style="margin:0;padding:0;background:#FFF8F2;">
<div style="display:none;max-height:0;overflow:hidden;">${anteprima}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FFF8F2;"><tr><td align="center" style="padding:28px 20px 30px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:520px;font-family:Helvetica,Arial,sans-serif;color:#1E2140;">
<tr><td style="padding:0 0 26px;"><img src="${root}/assets/img/email/lumen-logo.png" width="96" alt="lumen" style="display:block;border:0;"></td></tr>
<tr><td style="padding:0 0 22px;"><h1 style="margin:0;font-size:38px;line-height:1.08;font-weight:800;letter-spacing:-1.2px;color:#2B4BF2;">${titolo}</h1></td></tr>
<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0">${passi.map((t,i)=>`
<tr><td width="48" valign="top" style="padding:9px 0;"><div style="width:32px;height:32px;line-height:32px;border-radius:16px;background:${colori[i][0]};color:${colori[i][1]};font-size:16px;font-weight:700;text-align:center;">${i+1}</div></td><td style="padding:9px 0;font-size:19px;line-height:1.4;">${t}</td></tr>`).join('')}
</table></td></tr>${finale?`
<tr><td style="padding:14px 0 0;font-size:17px;line-height:1.5;color:#5A5650;">${finale}</td></tr>`:''}
<tr><td style="padding:26px 0 0;"><a href="${link}" style="display:block;background:#2B4BF2;color:#ffffff;text-decoration:none;font-weight:700;font-size:18px;padding:18px 16px;border-radius:40px;text-align:center;">${cta}</a></td></tr>
<tr><td style="padding:28px 0 0;font-size:17px;font-weight:700;">Lumen &#10022;</td></tr>
<tr><td style="padding:24px 0 0;font-size:13px;line-height:1.55;color:#5A5650;"><div style="border-top:1px solid #DDD8DA;padding-top:14px;">${piede}</div></td></tr>
</table></td></tr></table></body></html>`;
}
const a=(href,t)=>`<a href="${href}" style="color:#5A5650;">${t}</a>`;
const chi='Lumen · P. IVA 04611870983 · ciao@ehilumen.com';
export function mailKit(){
 return mail({anteprima:'Dieci pagine da stampare, due minuti a sera.',titolo:'Ecco il tuo Kakebo.',
  passi:['Scarica e stampa le 10 pagine.','Dal 1° al 30 gennaio, ogni sera scrivi cosa hai speso.','La domenica fai le somme. Te lo ricordiamo noi.'],
  finale:'Gennaio è già iniziato? Parti da oggi.',cta:'Scarica il PDF',link:pdf,
  piede:`${a(root+'/gennaio/?utm_source=brevo&amp;utm_medium=email&amp;utm_campaign=gennaio27#giorni','Vedi i 30 giorni')} · ${a(root+'/gennaio/gennaio.ics','Salva le date')} · ${a(root+'/privacy/','Privacy')}<br>Ricevi questa mail perché partecipi alla challenge di gennaio. ${chi}`});
}
export function campaign([day,subject,anteprima,titolo,passi,finale,cta],email) {
 const d=String(day).padStart(2,'0');
 return {name:'Lumen | Gennaio 2027 | '+d+' | Kakebo',sender:{name:'Lumen',email},subject,
  scheduledAt:'2027-01-'+d+'T08:00:00.000Z',recipients:{listIds:[12]}, // niente «tag»: il piano Brevo attuale lo rifiuta (405)
  htmlContent:mail({anteprima,titolo,passi,finale,cta,
   link:`${root}/gennaio/?utm_source=brevo&amp;utm_medium=email&amp;utm_campaign=gennaio27&amp;utm_content=g${day}#g${day}`,
   piede:`${a(pdf,'Scarica il PDF')} · ${a(root+'/privacy/','Privacy')} · ${a('{{ unsubscribe }}','Disiscriviti')}<br>Ricevi questa mail perché partecipi alla challenge di gennaio. ${chi}`})};
}
export async function schedule(env,write){
 async function api(endpoint,payload){
  const res=await fetch('https://api.brevo.com/v3/'+endpoint,{method:payload?'POST':'GET',headers:{'api-key':env.BREVO_API_KEY.trim(),'Content-Type':'application/json',Accept:'application/json'},body:payload?JSON.stringify(payload):undefined});
  const val=await res.json();
  if(!res.ok)throw Error('Brevo '+res.status+' '+(val.message||val.code||'').slice(0,180));
  return val;
 }
 try{
 const list=await api('contacts/lists/12');
 if(list.name!=='Kakebo · Gennaio, facciamo i conti · 2027')throw Error('Controlla la lista 12');
 // Senza nessuna campagna nell'account Brevo può omettere del tutto il campo «campaigns».
 const items=(await api('emailCampaigns?limit=100&sort=desc')).campaigns||[];
 const output=[];
 for(const m of emails){
  const c=campaign(m,env.BREVO_SENDER.trim());
  let obj=items.find(a=>a.name===c.name);
  if(!obj&&write&&Date.parse(c.scheduledAt)>Date.now()){
   await env.DB.prepare('CREATE TABLE IF NOT EXISTS gennaio_invio (giorno INTEGER PRIMARY KEY, campagna INTEGER)').run();
   const claim=await env.DB.prepare('INSERT OR IGNORE INTO gennaio_invio(giorno) VALUES (?)').bind(m[0]).run();
   if(claim.meta.changes!==1)throw Error('Verifica in Brevo la campagna del '+m[0]+' gennaio prima di riprovare.');
   let created;
   try{created=await api('emailCampaigns',c)}catch(e){
    if(/^Brevo 4/.test(e.message))await env.DB.prepare('DELETE FROM gennaio_invio WHERE giorno=? AND campagna IS NULL').bind(m[0]).run();
    throw e;
   }
   await env.DB.prepare('UPDATE gennaio_invio SET campagna=? WHERE giorno=?').bind(created.id,m[0]).run();
   obj=created;
  }
  if(obj)obj=await api('emailCampaigns/'+obj.id);
  output.push({giorno:m[0],oggetto:m[1],id:obj?.id,stato:obj?.status||'Da creare',data:obj?.scheduledAt||c.scheduledAt,liste:obj?.recipients?.lists||obj?.recipients?.listIds||[]});
 }
 return json({lista:list.name,iscritti:list.totalSubscribers,campagne:output});
 }catch(e){return json({error:e.message},200)}
}