import { deliver } from '../_lib/desk.js';
import { deliverDue } from '../_lib/kakebo-due.js';
import { registraFoglio } from '../_lib/foglio-adesivi.js';
import { ITEM as SERVIZIO, registraServizio } from '../_lib/servizi.js';
// Riceve da Stripe la conferma di pagamento e salva l'ordine.
// Variabile richiesta: STRIPE_WEBHOOK_SECRET (whsec_...).
import { json, brevoEmail, brevoAddContact, esc } from '../_lib/util.js';
import { ensureSchema } from '../_lib/schema.js';

async function verify(body, header, secret) {
  if (!header || !secret) return false;
  const parts = Object.fromEntries(header.split(',').map((p) => p.split('=')));
  const t = parts.t, v1 = header.split(',').filter((p) => p.startsWith('v1=')).map((p) => p.slice(3));
  if (!t || !v1.length || !Number.isFinite(Number(t)) || Math.abs(Date.now() / 1000 - Number(t)) > 300) return false;
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(`${t}.${body}`));
  const hex = [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, '0')).join('');
  return v1.some((s) => s.length === hex.length && [...s].every((c, i) => c === hex[i]));
}

export async function onRequestPost({ request, env }) {
  const body = await request.text();
  if (!(await verify(body, request.headers.get('stripe-signature'), env.STRIPE_WEBHOOK_SECRET))) return json({ ok: false }, 400);
  let ev; try { ev = JSON.parse(body); } catch { return json({ ok: false }, 400); }
  if (!['checkout.session.completed', 'checkout.session.async_payment_succeeded'].includes(ev.type)) return json({ ok: true, ignorato: ev.type });
  const s = ev.data && ev.data.object;
  if (!s || ev.livemode !== true || s.livemode !== true || s.mode !== 'payment' || !['paid', 'no_payment_required'].includes(s.payment_status)) return json({ ok: true, ignorato: 'non pagato o non live' });
  if (!env.DB) return json({ ok: false }, 503);
  await ensureSchema(env);
  if (s.metadata?.item === 'creator-desk-v1') return deliver(s,env);
  if (s.metadata?.item === 'kakebo-in-due-v1') return deliverDue(s, env);
  if (s.metadata?.item === 'foglio-vita-vera-v1') return registraFoglio(s, env);
  if (s.metadata?.item === SERVIZIO) return registraServizio(s, env);
  const cd = s.customer_details || {};
  const ship = (s.collected_information && s.collected_information.shipping_details) || s.shipping_details || {};
  let prodotto = null;
  let righe = []; // [{id, nome, qty}] per gli ordini dal carrello
  if (s.payment_link && env.DB) {
    const row = await env.DB.prepare('SELECT id, nome FROM prodotti WHERE stripe_link_id = ?').bind(s.payment_link).first();
    if (row) prodotto = row;
  }
  if (s.metadata && s.metadata.carrello && env.DB) {
    let lista = []; try { lista = JSON.parse(s.metadata.carrello); } catch (e) {}
    for (const [id, qty] of lista) {
      const row = await env.DB.prepare('SELECT id, nome FROM prodotti WHERE id = ?').bind(String(id)).first();
      if (row) righe.push({ id: row.id, nome: row.nome, qty: Number(qty) || 1 });
    }
    if (righe.length) prodotto = { id: righe[0].id, nome: righe.map((r) => `${r.qty}× ${r.nome}`).join(', ') };
  }
  // Non registrare sessioni Stripe estranee al catalogo Lumen.
  if (!prodotto) return json({ ok: true, ignorato: 'sessione non associata a Lumen' });
  const nota = righe.length ? 'Carrello: ' + righe.map((r) => `${r.qty}× ${r.nome}`).join(', ') : null;
  if (env.DB) {
    const ins = await env.DB.prepare(`INSERT OR IGNORE INTO ordini (stripe_session, prodotto_id, importo_cent, valuta, cliente_nome, cliente_email, telefono, indirizzo, note)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`)
      .bind(s.id, prodotto ? prodotto.id : null, s.amount_total, s.currency, ship.name || cd.name || '', cd.email || '', cd.phone || '', JSON.stringify(ship.address || cd.address || {}), nota)
      .run();
    // Evita anche le email duplicate in caso di consegna ripetuta del webhook.
    if (!ins.meta || !ins.meta.changes) return json({ ok: true, duplicato: true });
    // Scorte: scala le quantità vendute (solo prodotti con scorte limitate, mai sotto zero)
    const venduti = righe.length ? righe : (prodotto ? [{ id: prodotto.id, qty: 1 }] : []);
    if (ins.meta && ins.meta.changes && venduti.length) {
      await env.DB.batch(venduti.map((r) => env.DB.prepare('UPDATE prodotti SET scorte = MAX(0, scorte - ?) WHERE id = ? AND scorte IS NOT NULL').bind(r.qty, r.id))).catch(() => {});
    }
  }
  if (cd.email) {
    await brevoEmail(env, {
      to: cd.email, name: cd.name, subject: 'Abbiamo ricevuto il tuo ordine ✦',
      html: `<p>Ciao ${esc(cd.name || '')},</p><p>grazie per il tuo ordine${prodotto ? ` di <b>${esc(prodotto.nome)}</b>` : ''}! Lo stiamo preparando e ti scriviamo appena parte, con il numero di tracking.</p><p>A presto,<br>Lumen ✦</p>`,
    }).catch(() => {});
    if (s.consent && s.consent.promotions === 'opt_in') await brevoAddContact(env, cd.email).catch(() => {});
  }
  if (env.NOTIFICHE_EMAIL) await brevoEmail(env, { to: env.NOTIFICHE_EMAIL, subject: `Nuovo ordine: ${prodotto ? prodotto.nome : 'prodotto'} · ${(s.amount_total / 100).toFixed(2)} €`, html: `<p>Nuovo ordine da ${esc(cd.name || '')} (${esc(cd.email || '')}). Aprilo nel backoffice.</p>` }).catch(() => {});
  return json({ ok: true });
}

