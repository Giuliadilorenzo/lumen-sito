// Webhook di Brevo (email transazionali, evento «unsubscribed»).
// Brevo tiene separate le email singole e le campagne: chi si disiscrive dall'email con una risorsa
// resterebbe nella newsletter e nelle sequenze. Qui la disiscrizione diventa unica.
// La chiamata serve solo da segnale: l'elenco di chi si è disiscritto si legge da Brevo, quindi
// una richiesta falsa non può disiscrivere nessuno.
import { json, clean, isEmail } from '../_lib/util.js';
import { ensureSchema } from '../_lib/schema.js';

const API = 'https://api.brevo.com/v3';
const DISISCRITTO = /^(unsubscribed|contactFlaggedAsSpam)/i;
const giorno = (ms) => new Date(ms).toISOString().slice(0, 10);

const INDIRIZZO = 'https://ehilumen.com/api/brevo-disiscrizione';

// Fa in modo che Brevo chiami questo indirizzo a ogni disiscrizione: se il collegamento manca, lo crea.
async function collega(headers) {
  try {
    const r = await fetch(`${API}/webhooks?type=transactional`, { headers });
    if (!r.ok && ![400, 404].includes(r.status)) return `elenco ${r.status}`; // senza webhook Brevo può rispondere con un errore
    const { webhooks = [] } = r.ok ? await r.json() : {};
    if (webhooks.some((w) => w.url === INDIRIZZO)) return true;
    const c = await fetch(`${API}/webhooks`, { method: 'POST', headers, body: JSON.stringify({ type: 'transactional', url: INDIRIZZO, description: 'Lumen: disiscrizione unica', events: ['unsubscribed', 'spam'] }) });
    if (c.ok) return true;
    const motivo = await c.json().catch(() => ({}));
    console.error('Lumen: collegamento con Brevo non creato', c.status);
    return `creazione ${c.status} ${clean(motivo.code, 60)} ${clean(motivo.message, 160)}`;
  } catch { return false; }
}

export async function onRequestPost({ request, env }) {
  let ev; try { ev = await request.json(); } catch { return json({ ok: false }, 400); }
  if (!ev || !['unsubscribed', 'spam'].includes(ev.event)) return json({ ok: true, ignorato: true });
  if (!env.BREVO_API_KEY) return json({ ok: false }, 503);
  const headers = { 'api-key': String(env.BREVO_API_KEY).trim(), 'content-type': 'application/json', accept: 'application/json' };

  const oggi = Date.now();
  const r = await fetch(`${API}/smtp/blockedContacts?startDate=${giorno(oggi - 7 * 864e5)}&endDate=${giorno(oggi)}&limit=100&sort=desc`, { headers }).catch(() => null);
  if (!r || !r.ok) { console.error('Lumen: elenco disiscritti non disponibile', r && r.status); return json({ ok: false }, 503); }
  const { contacts = [] } = await r.json();
  const emails = [...new Set(contacts.filter((c) => DISISCRITTO.test(c.reason?.code || '')).map((c) => String(c.email).toLowerCase()))];

  let errori = 0;
  for (const email of emails) {
    const u = await fetch(`${API}/contacts/${encodeURIComponent(email)}`, { method: 'PUT', headers, body: JSON.stringify({ emailBlacklisted: true }) }).catch(() => null);
    // 404: la persona non è tra i contatti, non c'è niente da togliere.
    if (!u || (!u.ok && u.status !== 404)) { errori++; console.error('Lumen: disiscrizione non riuscita', u && u.status); continue; }
    if (env.DB) {
      try { await ensureSchema(env); await env.DB.prepare('UPDATE iscritti SET newsletter = 0 WHERE email = ?').bind(email).run(); }
      catch { console.error('Lumen: disiscrizione non registrata nel backoffice'); }
    }
  }
  // Se l'elenco di Brevo non è ancora aggiornato, un errore fa ripetere la chiamata più tardi.
  const chiesta = clean(ev.email, 200).toLowerCase();
  const manca = isEmail(chiesta) && !emails.includes(chiesta);
  const collegato = await collega(headers);
  return json({ ok: !errori && !manca, gestite: emails.length - errori, collegato }, errori || manca ? 503 : 200);
}
