import { json, readBody, clean, isEmail, sameOrigin, brevoAddContact, brevoEmail, esc } from '../_lib/util.js';

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await readBody(request);
  if (b.website) return json({ ok: true }); // trappola anti-spam
  const email = clean(b.email, 200).toLowerCase();
  if (!isEmail(email)) return json({ ok: false, errore: 'email non valida' }, 400);
  const fonte = clean((b.fonte ? b.fonte + ' · ' : '') + (request.headers.get('referer') || ''), 300);
  const brevo = await brevoAddContact(env, email).catch(() => false);
  // popup di benvenuto: manda il codice sconto, se è stato impostato su Cloudflare (CODICE_BENVENUTO)
  if (clean(b.fonte, 30) === 'popup' && env.CODICE_BENVENUTO) {
    const codice = esc(String(env.CODICE_BENVENUTO).trim());
    await brevoEmail(env, {
      to: email, subject: 'Il tuo codice di benvenuto ✦',
      html: `<p>Ciao!</p><p>Benvenuta, benvenuto nel club Lumen. Ecco il tuo codice per il primo ordine su <a href="https://ehilumen.com/shop/">ehilumen.com</a>:</p><p style="font-size:22px;font-weight:800;letter-spacing:.06em">${codice}</p><p>Lo inserisci nella pagina di pagamento, alla voce «Aggiungi codice promozionale».</p><p>A presto,<br>Lumen ✦</p>`,
    }).catch(() => {});
  }
  if (env.DB) {
    await env.DB.prepare('INSERT INTO iscritti (email, fonte, brevo_ok) VALUES (?, ?, ?) ON CONFLICT(email) DO UPDATE SET brevo_ok = excluded.brevo_ok')
      .bind(email, fonte, brevo ? 1 : 0).run();
  }
  return json({ ok: true });
}
