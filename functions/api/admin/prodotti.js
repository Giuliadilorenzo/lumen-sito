import { json, clean } from '../../_lib/util.js';
export async function onRequestGet({ env }) {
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
