import { json, clean, isEmail, sameOrigin, brevoAddContact } from '../../_lib/util.js';
export async function onRequestGet({ env, request }) {
  const { results } = await env.DB.prepare('SELECT * FROM iscritti ORDER BY creato_il DESC').all();
  if (new URL(request.url).searchParams.get('formato') === 'csv') {
    const csv = 'email,fonte,brevo,data\n' + results.map((r) => [r.email, r.fonte, r.brevo_ok, r.creato_il].map((x) => `"${String(x ?? '').replace(/"/g, '""')}"`).join(',')).join('\n');
    return new Response(csv, { headers: { 'content-type': 'text/csv; charset=utf-8', 'content-disposition': 'attachment; filename="iscritti-lumen.csv"' } });
  }
  return json({ iscritti: results });
}

// Riprende una registrazione esplicitamente richiesta ma non ancora sincronizzata.
// Non rimanda il PDF o il codice sconto e non riattiva le disiscrizioni.
export async function onRequestPost({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  let b;
  try { b = await request.json(); } catch { return json({ ok: false }, 400); }
  const email = clean(b.email, 200).toLowerCase();
  if (!isEmail(email)) return json({ ok: false }, 400);
  const row = await env.DB.prepare('SELECT email, fonte, brevo_ok FROM iscritti WHERE email = ?').bind(email).first();
  if (!row) return json({ ok: false }, 404);
  if (row.brevo_ok) return json({ ok: true });
  const part = (row.fonte || '').split(' · ')[0];
  const tag = part && !/^https?:\/\//i.test(part) ? clean(part, 40) : 'newsletter';
  const brevo = await brevoAddContact(env, email, { FONTE: tag }, tag === 'risorsa-un-mese-di-kakebo' ? [4] : []).catch(() => false);
  if (brevo) await env.DB.prepare('UPDATE iscritti SET brevo_ok = 1 WHERE email = ? AND fonte IS ?').bind(email, row.fonte).run();
  return json({ ok: brevo }, brevo ? 200 : 502);
}
