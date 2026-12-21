import {schedule} from '../../_lib/gennaio.js';
import {json} from '../../_lib/util.js';
export async function onRequest({request,env,data}){
 if(!data.user||!env.BREVO_API_KEY||!env.BREVO_SENDER)return json({error:'Accesso o configurazione non disponibile'},403);
 const write=request.method==='POST';
 if(write&&(request.headers.get('origin')!==new URL(request.url).origin||request.headers.get('X-Lumen')!=='gennaio-2027'))return json({error:'Origine non valida'},403);
 if(!write&&request.method!=='GET')return json({error:'Metodo non valido'},405);
 return schedule(env,write);
}