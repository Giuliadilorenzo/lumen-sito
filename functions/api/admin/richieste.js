import { json, clean } from '../../_lib/util.js';
export async function onRequestGet({ env }) {
  const { results } = await env.DB.prepare('SELECT * FROM richieste ORDER BY creato_il DESC LIMIT 200').all();
  return json({ richieste: results });
}
export async function onRequestPatch({ env, request }) {
  const b = await request.json();
  const stato = clean(b.stato, 20);
  if (!['nuova', 'in_corso', 'chiusa'].includes(stato)) return json({ ok: false }, 400);
  await env.DB.prepare('UPDATE richieste SET stato = ? WHERE id = ?').bind(stato, Number(b.id)).run();
  return json({ ok: true });
}
