// Stato delle integrazioni (solo proprietaria, protetto da Access).
// Non restituisce mai chiavi: solo presenza delle variabili e risposta di Brevo.
import { json } from '../../_lib/util.js';

export async function onRequestGet({ env }) {
  const out = {
    variabili: {
      DB: !!env.DB,
      BREVO_API_KEY: !!env.BREVO_API_KEY,
      BREVO_API_KEY_lunghezza: env.BREVO_API_KEY ? String(env.BREVO_API_KEY).trim().length : 0,
      BREVO_API_KEY_spazi: env.BREVO_API_KEY ? env.BREVO_API_KEY !== String(env.BREVO_API_KEY).trim() : false,
      BREVO_LIST_ID: env.BREVO_LIST_ID || null,
      BREVO_SENDER: env.BREVO_SENDER || null,
      NOTIFICHE_EMAIL: env.NOTIFICHE_EMAIL || null,
      STRIPE_WEBHOOK_SECRET: !!env.STRIPE_WEBHOOK_SECRET,
      STRIPE_SECRET_KEY: !!env.STRIPE_SECRET_KEY,
    },
  };
  if (env.BREVO_API_KEY) {
    try {
      const r = await fetch('https://api.brevo.com/v3/account', {
        headers: { 'api-key': String(env.BREVO_API_KEY).trim(), accept: 'application/json' },
      });
      const t = await r.text();
      let body; try { body = JSON.parse(t); } catch { body = t.slice(0, 300); }
      out.brevo = r.ok
        ? { ok: true, status: r.status, account: body.companyName || body.email || 'ok' }
        : { ok: false, status: r.status, errore: body };
    } catch (e) {
      out.brevo = { ok: false, errore: String(e) };
    }
  }
  return json(out);
}

// POST: invia un'email di prova a NOTIFICHE_EMAIL e restituisce la risposta di Brevo.
export async function onRequestPost({ env }) {
  if (!env.BREVO_API_KEY || !env.BREVO_SENDER || !env.NOTIFICHE_EMAIL) return json({ ok: false, errore: 'variabili mancanti' }, 400);
  const r = await fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST',
    headers: { 'api-key': String(env.BREVO_API_KEY).trim(), 'content-type': 'application/json', accept: 'application/json' },
    body: JSON.stringify({
      sender: { email: env.BREVO_SENDER, name: 'lumen' },
      to: [{ email: env.NOTIFICHE_EMAIL }],
      subject: 'Prova invio dal sito lumen',
      htmlContent: '<p>Se leggi questa email, le notifiche del sito funzionano.</p>',
    }),
  });
  const t = await r.text();
  let body; try { body = JSON.parse(t); } catch { body = t.slice(0, 300); }
  return json({ ok: r.ok, status: r.status, risposta: body });
}
