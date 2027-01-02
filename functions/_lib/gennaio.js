import {json} from './util.js';
import {mail} from './mail.js';
// Solo amministratori autenticati dal middleware Access. Nessun destinatario fornito dal client.
// Una mail = una cosa da fare. [giorno, oggetto, anteprima, titolo, passi, riga finale, pulsante, foto]
export const emails=[
 [1,'Stasera scrivi la prima spesa','Bastano due minuti e una penna.','giorno 1.<br>si parte.',
  ['Scrivi per cosa vuoi mettere da parte i soldi, e quanto.','Stasera segna cosa hai speso.'],'Non hai speso niente? Scrivi zero.','Apri il giorno 1'],
 [3,'Quale spesa rifaresti domani?','Cerchiane una. Anche se è un optional.','quale spesa rifaresti domani?',
  ['Somma le spese dei primi tre giorni.','Cerchia quella che rifaresti subito.'],'Raccontacela nelle storie con #ehilumen. Senza cifre.','Apri il giorno 3',['l-rifaresti.jpg','Un cocktail con una fetta di limone']],
 [10,'Indovina quanto hai speso','Prima la stima, poi la somma vera.','prima indovina.<br>poi somma.',
  ['Scrivi quanto pensi di aver speso dal 4 al 10 gennaio.','Fai la somma vera.','Guarda la differenza.'],'','Apri il giorno 10',['l-indovina.jpg','Scontrini, penne e un caffè su un tavolo']],
 [17,'Fretta, gioia o noia?','Scegli una spesa e scrivi perché.','perché l’hai comprato?',
  ['Somma le spese dall’11 al 17.','Scegline una e scrivi accanto il perché: fretta, gioia, noia.'],'Hai saltato qualche sera? Riparti da oggi.','Apri il giorno 17',['l-perche.jpg','Un divano coperto di vestiti']],
 [24,'Una spesa da tenere, una da rivedere','Mancano sei giorni alla fine.','questa la tengo.<br>questa no.',
  ['Somma le spese dal 18 al 24.','Scegli una spesa da tenere e una da rivedere.'],'Sabato chiudiamo i conti.','Apri il giorno 24',['l-tengo.jpg','Una borsa di carta da negozio']],
 [30,'Quanto ti è rimasto?','Ultimo giorno: facciamo i conti.','quanto ti è rimasto?',
  ['Prendi le entrate di gennaio e togli tutte le spese.','Confronta il risultato con l’obiettivo del giorno 1.','Scrivi una cosa da cambiare a febbraio.'],'Questa è l’ultima mail. Grazie per aver fatto i conti con noi.','Apri il giorno 30',['l-rimasto.jpg','Un cono gelato caduto a testa in giù']]
];
const root='https://ehilumen.com';
export const pdf=root+'/risorse/file/un-mese-di-kakebo-lumen.pdf';
const a=(href,t)=>`<a href="${href}" style="color:#6B665E;">${t}</a>`;
export function mailKit(){
 return mail({anteprima:'Dieci pagine da stampare, due minuti a sera.',foto:['l-pdf.jpg','Copertina e pagina della settimana di Un mese di kakebo'],titolo:'ecco il tuo Kakebo.',
  passi:['Scarica e stampa le 10 pagine.','Dal 1° al 30 gennaio, ogni sera scrivi cosa hai speso.','La domenica fai le somme. Te lo ricordiamo noi.'],
  dopo:'Gennaio è già iniziato? Parti da oggi.',cta:'Scarica il PDF',link:pdf,
  piede:`${a(root+'/gennaio/?utm_source=brevo&amp;utm_medium=email&amp;utm_campaign=gennaio27#giorni','Vedi i 30 giorni')} · ${a(root+'/gennaio/gennaio.ics','Salva le date')}<br>Ricevi questa mail perché partecipi alla challenge di gennaio.`});
}
export function campaign([day,subject,anteprima,titolo,passi,finale,cta,foto],email) {
 const d=String(day).padStart(2,'0');
 return {name:'Lumen | Gennaio 2027 | '+d+' | Kakebo',sender:{name:'Lumen',email},subject,
  scheduledAt:'2027-01-'+d+'T08:00:00.000Z',recipients:{listIds:[12]}, // niente «tag»: il piano Brevo attuale lo rifiuta (405)
  htmlContent:mail({anteprima,foto,titolo,passi,dopo:finale,cta,disiscrizione:true,
   link:`${root}/gennaio/?utm_source=brevo&amp;utm_medium=email&amp;utm_campaign=gennaio27&amp;utm_content=g${day}#g${day}`,
   piede:`${a(pdf,'Scarica di nuovo il PDF')}<br>Ricevi questa mail perché partecipi alla challenge di gennaio.`})};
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