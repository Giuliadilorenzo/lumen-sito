import { json, clean, isEmail, sameOrigin, brevoUpsertContact } from '../../_lib/util.js';
import { listeDaRiprovare, segnaSincronizzato } from '../../_lib/iscrizioni.js';
export async function onRequestGet({ env, request }) {
  const { results } = await env.DB.prepare('SELECT * FROM iscritti ORDER BY creato_il DESC').all();
  if (new URL(request.url).searchParams.get('formato') === 'csv') {
    const csv = 'email,fonte,newsletter,liste_brevo,brevo,data\n' + results.map((r) => [r.email, r.fonte, r.newsletter ? 'si' : 'no', r.liste, r.brevo_ok, r.creato_il].map((x) => `"${String(x ?? '').replace(/"/g, '""')}"`).join(',')).join('\n');
    return new Response(csv, { headers: { 'content-type': 'text/csv; charset=utf-8', 'content-disposition': 'attachment; filename="iscritti-lumen.csv"' } });
  }
  return json({ iscritti: results });
}

// Elimina per sempre il contatto dal back office (non da Brevo né dal foglio Google).
export async function onRequestDelete({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await request.json().catch(() => ({}));
  const r = await env.DB.prepare('DELETE FROM iscritti WHERE email = ?').bind(clean(b.email, 200)).run();
  return r.meta.changes ? json({ ok: true }) : json({ ok: false, errore: 'Contatto non trovato' }, 404);
}

// Riprende una registrazione esplicitamente richiesta ma non ancora sincronizzata.
// Non rimanda il PDF o il codice sconto e non riattiva le disiscrizioni.
export async function onRequestPost({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  let b;
  try { b = await request.json(); } catch { return json({ ok: false }, 400); }
  const email = clean(b.email, 200).toLowerCase();
  if (!isEmail(email)) return json({ ok: false }, 400);
  const row = await env.DB.prepare('SELECT email, fonte, brevo_ok, liste FROM iscritti WHERE email = ?').bind(email).first();
  if (!row) return json({ ok: false }, 404);
  if (row.brevo_ok) return json({ ok: true });
  const part = (row.fonte || '').split(' · ')[0];
  const tag = part && !/^https?:\/\//i.test(part) ? clean(part, 40) : 'newsletter';
  const brevo = await brevoUpsertContact(env, email, { FONTE: tag }, listeDaRiprovare(row)).catch(() => false);
  if (brevo) await segnaSincronizzato(env, email);
  return json({ ok: brevo }, brevo ? 200 : 502);
}
