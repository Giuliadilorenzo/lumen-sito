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
