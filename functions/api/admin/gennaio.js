import {json} from '../../_lib/util.js';
// Solo amministratori autenticati dal middleware Access. Nessun destinatario fornito dal client.
const emails=[
  [
    1,
    "Quest’anno, per cosa vuoi mettere da parte i soldi?",
    "Una riga prima di cominciare",
    "Apri il quaderno e completa «Quest’anno vorrei avere abbastanza per…». Prova a essere precisa. Due biglietti del treno per un weekend a Torino sono più facili da immaginare di un generico «viaggiare di più».",
    "Questa sera scrivi la prima spesa e scegli tra necessità, optional, cultura ed extra. Non hai speso niente? Scrivi zero. Ci ritroviamo domenica.",
    "Inizia il giorno 1"
  ],
  [
    3,
    "La prima domenica bastano tre giorni di conti",
    "Quale spesa rifaresti domani?",
    "Metti sul tavolo gli scontrini dal 1° a oggi. Se hai cominciato stamattina, uno solo va benissimo. Somma le spese di ogni categoria e cerchia quella che rifaresti senza pensarci.",
    "Una colazione con un’amica può valere più di tante piccole spese fatte per abitudine. Se vuoi, raccontaci la tua nelle storie con #ehilumen. Tieni per te cifre e ricevute.",
    "Fai il primo bilancio"
  ],
  [
    10,
    "Il totale che avevi in mente era quello giusto?",
    "Prima indovina. Poi somma.",
    "Copri il fondo della pagina con una mano. Quanto pensi di aver speso dal 4 al 10 gennaio? Scrivi la tua stima. Ora somma le quattro categorie e guarda la differenza.",
    "Se un totale ti sorprende, scegli un esperimento da fare una volta sola. Per esempio, controlla il frigo prima di ordinare la cena. Domenica prossima vediamo com’è andata.",
    "Apri la seconda domenica"
  ],
  [
    17,
    "Una parola accanto allo scontrino",
    "Fretta, noia o voglia di festeggiare?",
    "Due cene a domicilio possono costare uguale e raccontare storie diverse. Una l’hai condivisa con gli amici. L’altra è arrivata dopo una giornata lunghissima.",
    "Fai le somme dall’11 al 17 e scrivi una parola accanto a una spesa. Se hai saltato qualche sera, riparti dalle righe che hai. Quale situazione vorresti rendere più semplice?",
    "Apri il giorno 17"
  ],
  [
    24,
    "Un piccolo piacere da tenere a febbraio",
    "Questa la tengo.",
    "Somma le spese dal 18 al 24. Scegline due. Accanto alla prima scrivi «la tengo», accanto alla seconda «ci ripenso». Per esempio, potresti tenere il cinema del venerdì e rivedere un abbonamento che non usi da mesi.",
    "Ora controlla gli impegni fino al 31. Quanto resta per le giornate che mancano? Sabato ci ritroviamo per chiudere i 30 giorni.",
    "Fai i conti della settimana"
  ],
  [
    30,
    "Trenta giorni dopo, cosa hai scoperto?",
    "Rileggi la prima riga.",
    "Riprendi l’obiettivo di gennaio. Somma le entrate effettive e sottrai le spese fisse e variabili, contando ogni uscita una sola volta. Quanto è rimasto? Anche se la cifra è diversa da quella che speravi, ora sai da dove ripartire.",
    "Completa «A febbraio voglio fare più spazio a…». Se vuoi chiudere tutto gennaio, domani aggiungi le ultime spese. Questa è l’ultima email della challenge. Grazie per aver fatto i conti con noi.",
    "Chiudi i tuoi 30 giorni"
  ]
];
const root='https://ehilumen.com';
export function campaign([day,subject,title,first,second,cta],email) {
 const d=String(day).padStart(2,'0');
 return {name:'Lumen | Gennaio 2027 | '+d+' | Kakebo',sender:{name:'Lumen',email},subject,
  scheduledAt:'2027-01-'+d+'T08:00:00.000Z',recipients:{listIds:[12]},tag:'kakebo-gennaio-27',type:'classic',
  htmlContent:`<!doctype html><html lang="it"><body style="margin:0;background:#fff8f2"><div style="max-width:560px;margin:0 auto;font:17px/1.55 Arial,sans-serif;color:#141414">
<div style="padding:24px;background:#2b4bf2;color:#fff8f2"><b style="color:#d6f27e;letter-spacing:1px">lumen ✦ ${d} GENNAIO 2027</b><h1 style="font-size:34px;line-height:1.04;margin:20px 0 0">${title}</h1></div>
<div style="padding:24px"><p>${first}</p><p>${second}</p><p style="margin:26px 0"><a style="display:inline-block;background:#2b4bf2;color:white;border-radius:28px;padding:13px 22px;text-decoration:none;font-weight:bold" href="${root}/gennaio/?utm_source=brevo&amp;utm_medium=email&amp;utm_campaign=gennaio27&amp;utm_content=g${day}#g${day}">${cta} →</a></p>
<p style="font-size:15px"><a href="${root}/risorse/file/un-mese-di-kakebo-lumen.pdf" style="color:#2b4bf2">Scarica di nuovo il PDF</a></p><p>Un abbraccio,<br>Lumen</p>
<p style="border-top:1px solid #ccc;padding-top:16px;font-size:13px">Ricevi questa email perché hai scelto di partecipare a Gennaio, facciamo i conti. Lumen · P. IVA 04611870983 · ciao@ehilumen.com<br><a href="${root}/privacy/">Privacy</a> · <a href="{{ unsubscribe }}">Disiscriviti</a></p></div></div></body></html>`};
}
export async function onRequest({request,env,data}){
 if(!data.user||!env.BREVO_API_KEY||!env.BREVO_SENDER)return json({error:'Accesso o configurazione non disponibile'},403);
 const write=request.method==='POST';
 if(write&&(request.headers.get('origin')!==new URL(request.url).origin||request.headers.get('X-Lumen')!=='gennaio-2027'))return json({error:'Origine non valida'},403);
 if(!write&&request.method!=='GET')return json({error:'Metodo non valido'},405);
 async function api(endpoint,payload){
  const res=await fetch('https://api.brevo.com/v3/'+endpoint,{method:payload?'POST':'GET',headers:{'api-key':env.BREVO_API_KEY.trim(),'Content-Type':'application/json',Accept:'application/json'},body:payload?JSON.stringify(payload):undefined});
  const val=await res.json();
  if(!res.ok)throw Error('Brevo '+res.status+' '+(val.message||val.code||'').slice(0,180));
  return val;
 }
 try{
 const list=await api('contacts/lists/12');
 if(list.name!=='Kakebo · Gennaio, facciamo i conti · 2027')throw Error('Controlla la lista 12');
 const items=(await api('emailCampaigns?limit=100&sort=desc')).campaigns;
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