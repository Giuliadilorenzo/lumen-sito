// Codici sconto: vivono su Stripe (coupon + codice promozionale) e si usano al pagamento.
// Variabile: STRIPE_SECRET_KEY.
import { json, clean, sameOrigin } from '../../_lib/util.js';

async function stripe(env, path, method = 'GET', form = null) {
  const r = await fetch('https://api.stripe.com/v1/' + path, {
    method,
    headers: { Authorization: `Bearer ${String(env.STRIPE_SECRET_KEY).trim()}`, 'Content-Type': 'application/x-www-form-urlencoded', 'Stripe-Version': '2025-08-27.basil' },
    body: form ? form.toString() : undefined,
  });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error((d.error && d.error.message) || 'Stripe non risponde');
  return d;
}
const nonAttivo = () => json({ ok: false, stripe: false, errore: 'Stripe non è ancora collegato: serve la chiave STRIPE_SECRET_KEY nelle impostazioni del sito su Cloudflare.' }, 200);

export async function onRequestGet({ env }) {
  if (!env.STRIPE_SECRET_KEY) return nonAttivo();
  try {
    const d = await stripe(env, 'promotion_codes?limit=100&expand[]=data.coupon');
    return json({ ok: true, stripe: true, sconti: d.data.map((p) => ({
      id: p.id, codice: p.code, attivo: p.active, usi: p.times_redeemed, maxUsi: p.max_redemptions,
      scade: p.expires_at, creato: p.created,
      percentuale: p.coupon.percent_off, importoCent: p.coupon.amount_off,
      minimoCent: p.restrictions && p.restrictions.minimum_amount, primoOrdine: p.restrictions && p.restrictions.first_time_transaction,
    })) });
  } catch (e) { return json({ ok: false, stripe: true, errore: e.message }, 502); }
}

export async function onRequestPost({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  if (!env.STRIPE_SECRET_KEY) return nonAttivo();
  const b = await request.json();
  const codice = clean(b.codice, 40).toUpperCase().replace(/[^A-Z0-9_-]/g, '');
  if (codice.length < 3) return json({ ok: false, errore: 'Il codice deve avere almeno 3 caratteri (lettere e numeri).' }, 400);
  const perc = Number(b.percentuale), imp = Math.round(Number(b.importoCent));
  const c = new URLSearchParams();
  if (b.tipo === 'importo') { if (!(imp > 0)) return json({ ok: false, errore: 'Indica l’importo dello sconto.' }, 400); c.set('amount_off', String(imp)); c.set('currency', 'eur'); }
  else { if (!(perc > 0 && perc <= 100)) return json({ ok: false, errore: 'La percentuale va da 1 a 100.' }, 400); c.set('percent_off', String(perc)); }
  c.set('duration', 'once'); c.set('name', codice);
  try {
    const coupon = await stripe(env, 'coupons', 'POST', c);
    const p = new URLSearchParams();
    p.set('coupon', coupon.id); p.set('code', codice);
    const max = parseInt(b.maxUsi, 10); if (max > 0) p.set('max_redemptions', String(max));
    if (b.scade) { const t = Math.floor(new Date(b.scade + 'T23:59:59+01:00').getTime() / 1000); if (t > Date.now() / 1000) p.set('expires_at', String(t)); }
    const min = Math.round(Number(b.minimoCent)); if (min > 0) { p.set('restrictions[minimum_amount]', String(min)); p.set('restrictions[minimum_amount_currency]', 'eur'); }
    if (b.primoOrdine) p.set('restrictions[first_time_transaction]', 'true');
    const promo = await stripe(env, 'promotion_codes', 'POST', p);
    return json({ ok: true, id: promo.id });
  } catch (e) { return json({ ok: false, errore: e.message }, 400); }
}

export async function onRequestPatch({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  if (!env.STRIPE_SECRET_KEY) return nonAttivo();
  const b = await request.json();
  const id = clean(b.id, 80);
  if (!/^promo_\w+$/.test(id)) return json({ ok: false }, 400);
  const f = new URLSearchParams(); f.set('active', b.attivo ? 'true' : 'false');
  try { await stripe(env, 'promotion_codes/' + id, 'POST', f); return json({ ok: true }); }
  catch (e) { return json({ ok: false, errore: e.message }, 400); }
}
