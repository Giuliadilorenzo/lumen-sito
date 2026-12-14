import { json, readBody, clean, isEmail, sameOrigin, brevoAddContact } from '../_lib/util.js';

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await readBody(request);
  if (b.website) return json({ ok: true }); // trappola anti-spam
  const email = clean(b.email, 200).toLowerCase();
  if (!isEmail(email)) return json({ ok: false, errore: 'email non valida' }, 400);
  const fonte = clean(request.headers.get('referer') || '', 300);
  const brevo = await brevoAddContact(env, email).catch(() => false);
  if (env.DB) {
    await env.DB.prepare('INSERT INTO iscritti (email, fonte, brevo_ok) VALUES (?, ?, ?) ON CONFLICT(email) DO UPDATE SET brevo_ok = excluded.brevo_ok')
      .bind(email, fonte, brevo ? 1 : 0).run();
  }
  return json({ ok: true });
}
