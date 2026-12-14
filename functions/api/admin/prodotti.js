import { json, clean } from '../../_lib/util.js';
// Prodotti del catalogo: se mancano nel database vengono aggiunti al primo accesso al backoffice.
const CATALOGO = [
  ['caso-chiuso', 'Caso Chiuso', 'giochi', 1399, '200 enigmi gialli per allenare la mente', '/assets/img/caso-chiuso-copertina.jpg', 'attivo'],
  ['kakebo-2027', 'Kakebo 2027', 'agende', 1690, 'Il quaderno dei conti di casa', '/assets/img/kakebo-copertina.jpg', 'in_arrivo'],
];
export async function onRequestGet({ env }) {
  await env.DB.batch(CATALOGO.map((r) => env.DB.prepare(
    'INSERT OR IGNORE INTO prodotti (id, nome, linea, prezzo_cent, descrizione, foto, stato) VALUES (?, ?, ?, ?, ?, ?, ?)').bind(...r)));
  const { results } = await env.DB.prepare('SELECT * FROM prodotti ORDER BY creato_il').all();
  return json({ prodotti: results });
}
export async function onRequestPatch({ env, request }) {
  const b = await request.json();
  const link = clean(b.stripe_link, 300);
  const linkId = clean(b.stripe_link_id, 100);
  const stato = clean(b.stato, 20);
  const prezzo = Number.isFinite(Number(b.prezzo_cent)) ? Math.round(Number(b.prezzo_cent)) : null;
  await env.DB.prepare(`UPDATE prodotti SET stripe_link = COALESCE(NULLIF(?, ''), stripe_link), stripe_link_id = COALESCE(NULLIF(?, ''), stripe_link_id),
      stato = COALESCE(NULLIF(?, ''), stato), prezzo_cent = COALESCE(?, prezzo_cent) WHERE id = ?`)
    .bind(link, linkId, stato, prezzo, clean(b.id, 100)).run();
  return json({ ok: true });
}
