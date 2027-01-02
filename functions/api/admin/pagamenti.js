// Link di pagamento dei servizi: elenco, creazione e annullamento (protetto da Access, vedi _middleware.js).
import { json, clean, isEmail, sameOrigin } from '../../_lib/util.js';
import { SERVIZI, linkPagamento, setupServizi, stripe } from '../../_lib/servizi.js';

export async function onRequestGet({ env }) {
  await setupServizi(env.DB);
  const { results } = await env.DB.prepare('SELECT * FROM pagamenti_servizi ORDER BY id DESC LIMIT 500').all();
  return json({ servizi: SERVIZI, pagamenti: results.map((p) => ({ ...p, link: linkPagamento(p.token) })) });
}

export async function onRequestPost({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await request.json().catch(() => ({}));
  const s = SERVIZI.find((x) => x.id === b.servizio), titolo = clean(b.titolo, 150), email = clean(b.cliente_email, 200), cent = b.importo_cent;
  if (!s) return json({ ok: false, errore: 'Scegli un servizio' }, 400);
  if (!titolo) return json({ ok: false, errore: 'Scrivi la descrizione che vedrà il cliente' }, 400);
  if (!isEmail(email)) return json({ ok: false, errore: 'Controlla l’email del cliente' }, 400);
  if (!Number.isInteger(cent) || cent < 100 || cent > 2000000) return json({ ok: false, errore: 'L’importo deve essere tra 1 e 20.000 €' }, 400);
  await setupServizi(env.DB);
  const token = crypto.randomUUID();
  await env.DB.prepare('INSERT INTO pagamenti_servizi (token, richiesta_id, servizio, titolo, dettagli, importo_cent, cliente_nome, cliente_email) VALUES (?, ?, ?, ?, ?, ?, ?, ?)')
    .bind(token, Number(b.richiesta_id) || null, s.id, titolo, clean(b.dettagli, 2000), cent, clean(b.cliente_nome, 150), email).run();
  return json({ ok: true, link: linkPagamento(token) });
}

// Annulla un link non ancora pagato e chiude la pagina Stripe, se il cliente l'aveva già aperta.
export async function onRequestPatch({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await request.json().catch(() => ({}));
  await setupServizi(env.DB);
  const r = await env.DB.prepare("UPDATE pagamenti_servizi SET stato = 'annullato' WHERE id = ? AND stato = 'aperto'").bind(Number(b.id) || 0).run();
  if (!r.meta.changes) return json({ ok: false, errore: 'Questo link è già pagato o annullato' }, 409);
  const p = await env.DB.prepare('SELECT stripe_session FROM pagamenti_servizi WHERE id = ?').bind(Number(b.id)).first();
  if (p.stripe_session && env.STRIPE_SECRET_KEY) await stripe(env, `checkout/sessions/${p.stripe_session}/expire`, new URLSearchParams()).catch(() => {});
  return json({ ok: true });
}
