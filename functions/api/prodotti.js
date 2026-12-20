// Catalogo pubblico per lo shop: solo prodotti attivi o in arrivo, mai dati interni.
import { json } from '../_lib/util.js';
import { ensureSchema } from '../_lib/schema.js';

export async function onRequestGet({ env }) {
  if (!env.DB) return json({ prodotti: [] });
  await ensureSchema(env);
  const { results } = await env.DB.prepare(`SELECT id, nome, linea, sottotitolo, descrizione, prezzo_cent, prezzo_barrato_cent, scorte, stato, foto, pagina, ordine
    FROM prodotti WHERE stato IN ('attivo','in_arrivo') ORDER BY ordine, creato_il`).all();
  const prodotti = results.map((p) => ({
    id: p.id, nome: p.nome, linea: p.linea, sottotitolo: p.sottotitolo || p.descrizione || '',
    prezzo: p.prezzo_cent / 100, prezzoBarrato: p.prezzo_barrato_cent ? p.prezzo_barrato_cent / 100 : null,
    stato: p.stato, esaurito: p.scorte !== null && p.scorte <= 0,
    foto: p.foto || '', url: p.pagina || `/p/${p.id}/`, ordine: p.ordine || 0,
  }));
  return new Response(JSON.stringify({ prodotti }), { headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'public, max-age=60' } });
}
