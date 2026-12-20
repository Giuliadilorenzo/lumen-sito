// Crea il pagamento Stripe per il carrello.
// I prezzi arrivano sempre dal database (tabella prodotti), mai dal browser.
// Variabili: STRIPE_SECRET_KEY (segreto, chiave Stripe con permessi limitati),
// DIRECT_CHECKOUT_ENABLED (true solo quando le vendite dirette sono pronte),
// opzionali SPEDIZIONE_CENT (costo spedizione, es. 490) e SPEDIZIONE_GRATIS_DA_CENT (es. 3900).
import { json, sameOrigin } from '../_lib/util.js';
import { ensureSchema } from '../_lib/schema.js';

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  if (String(env.DIRECT_CHECKOUT_ENABLED || '').trim().toLowerCase() !== 'true' || !env.STRIPE_SECRET_KEY || !env.STRIPE_WEBHOOK_SECRET) return json({ ok: false, errore: 'I pagamenti online non sono ancora attivi. Riprova tra poco!' }, 503);
  if (!env.DB) return json({ ok: false, errore: 'Negozio non disponibile.' }, 500);
  let body; try { body = await request.json(); } catch { return json({ ok: false }, 400); }
  const wanted = (Array.isArray(body.items) ? body.items : []).slice(0, 20)
    .map((i) => ({ id: String(i.id || '').slice(0, 60), qty: Math.max(1, Math.min(10, parseInt(i.qty, 10) || 1)) }));
  if (!wanted.length) return json({ ok: false, errore: 'Il carrello è vuoto.' }, 400);

  const ids = [...new Set(wanted.map((i) => i.id))];
  await ensureSchema(env);
  const { results } = await env.DB.prepare(`SELECT id, nome, prezzo_cent, foto, scorte FROM prodotti WHERE stato = 'attivo' AND id IN (${ids.map(() => '?').join(',')})`).bind(...ids).all();
  const byId = Object.fromEntries(results.map((r) => [r.id, r]));
  const items = wanted.filter((i) => byId[i.id]);
  if (!items.length) return json({ ok: false, errore: 'Questi prodotti non sono ancora acquistabili.' }, 400);
  // Scorte: NULL = illimitate (stampa su richiesta)
  const finiti = items.filter((i) => byId[i.id].scorte !== null && byId[i.id].scorte < i.qty);
  if (finiti.length) {
    const p = byId[finiti[0].id];
    return json({ ok: false, errore: p.scorte > 0 ? `Di ${p.nome} ne restano solo ${p.scorte}: cambia la quantità nel carrello.` : `${p.nome} è esaurito: toglilo dal carrello per continuare.` }, 409);
  }

  const origin = new URL(request.url).origin;
  const f = new URLSearchParams();
  f.set('mode', 'payment');
  f.set('locale', 'it');
  f.set('allow_promotion_codes', 'true'); // i codici sconto si creano dal backoffice (Sconti)
  f.set('billing_address_collection', 'auto');
  f.set('shipping_address_collection[allowed_countries][0]', 'IT');
  f.set('phone_number_collection[enabled]', 'true');
  f.set('success_url', `${origin}/grazie/?ordine={CHECKOUT_SESSION_ID}`);
  f.set('cancel_url', `${origin}/shop/?carrello=aperto`);
  let subtotal = 0;
  items.forEach((i, n) => {
    const p = byId[i.id];
    subtotal += p.prezzo_cent * i.qty;
    f.set(`line_items[${n}][quantity]`, String(i.qty));
    f.set(`line_items[${n}][price_data][currency]`, 'eur');
    f.set(`line_items[${n}][price_data][unit_amount]`, String(p.prezzo_cent));
    f.set(`line_items[${n}][price_data][product_data][name]`, p.nome);
    if (p.foto) f.set(`line_items[${n}][price_data][product_data][images][0]`, origin + p.foto);
  });
  const costo = parseInt(env.SPEDIZIONE_CENT || '', 10);
  if (Number.isFinite(costo)) {
    const soglia = parseInt(env.SPEDIZIONE_GRATIS_DA_CENT || '', 10);
    const gratis = Number.isFinite(soglia) && subtotal >= soglia;
    f.set('shipping_options[0][shipping_rate_data][type]', 'fixed_amount');
    f.set('shipping_options[0][shipping_rate_data][fixed_amount][amount]', String(gratis ? 0 : costo));
    f.set('shipping_options[0][shipping_rate_data][fixed_amount][currency]', 'eur');
    f.set('shipping_options[0][shipping_rate_data][display_name]', gratis ? 'Spedizione gratuita' : 'Spedizione in Italia');
  }
  f.set('metadata[carrello]', JSON.stringify(items.map((i) => [i.id, i.qty])).slice(0, 480));

  const r = await fetch('https://api.stripe.com/v1/checkout/sessions', {
    method: 'POST',
    headers: { Authorization: `Bearer ${String(env.STRIPE_SECRET_KEY).trim()}`, 'Content-Type': 'application/x-www-form-urlencoded' },
    body: f.toString(),
  });
  const d = await r.json().catch(() => ({}));
  if (!r.ok || !d.url) return json({ ok: false, errore: 'Il pagamento non è partito: riprova tra poco o scrivici a ciao@ehilumen.com.' }, 502);
  return json({ ok: true, url: d.url });
}
