import { json, clean, sameOrigin, isEmail, brevoRequestContact, BREVO_REQUEST_LISTS } from '../../_lib/util.js';
export async function onRequestGet({ env }) {
  // Le richieste dello Studio hanno la loro sezione: vedi studio.js.
  const { results } = await env.DB.prepare("SELECT * FROM richieste WHERE tipo <> 'studio' ORDER BY creato_il DESC LIMIT 200").all();
  return json({ richieste: results });
}
export async function onRequestPatch({ env, request }) {
  const b = await request.json();
  const stato = clean(b.stato, 20);
  if (!['nuova', 'in_corso', 'chiusa'].includes(stato)) return json({ ok: false }, 400);
  await env.DB.prepare('UPDATE richieste SET stato = ? WHERE id = ?').bind(stato, Number(b.id)).run();
  return json({ ok: true });
}

// Elimina per sempre la richiesta dal back office (non dalle liste Brevo).
export async function onRequestDelete({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await request.json().catch(() => ({}));
  const r = await env.DB.prepare('DELETE FROM richieste WHERE id = ?').bind(Number(b.id) || 0).run();
  return r.meta.changes ? json({ ok: true }) : json({ ok: false, errore: 'Richiesta non trovata' }, 404);
}

// Riprende una richiesta salvata ma non sincronizzata; i vecchi moduli non avevano il consenso marketing.
export async function onRequestPost({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  let b;
  try { b = await request.json(); } catch { return json({ ok: false }, 400); }
  const id = Number(b.id);
  if (!Number.isInteger(id) || id <= 0) return json({ ok: false }, 400);
  const q = await env.DB.prepare('SELECT * FROM richieste WHERE id = ?').bind(id).first();
  if (!q || !isEmail(q.email) || !Object.hasOwn(BREVO_REQUEST_LISTS, q.tipo)) return json({ ok: false }, 404);
  let d;
  try { d = JSON.parse(q.dati || '{}'); } catch { return json({ ok: false }, 400); }
  if (d.brevo_ok === true) return json({ ok: true });
  const marketing = d.consenso_marketing === 'si' && Boolean(d.consenso_marketing_data) && Boolean(d.consenso_marketing_testo);
  const brevo = await brevoRequestContact(env, q.email, q.tipo, marketing).catch(() => false);
  d.brevo_ok = brevo;
  await env.DB.prepare('UPDATE richieste SET dati = ? WHERE id = ?').bind(JSON.stringify(d), id).run();
  return json({ ok: brevo }, brevo ? 200 : 502);
}
