// Pagina di pagamento personale di un servizio. Il link si crea dal back office (Pagamenti).
import { esc, sameOrigin } from '../_lib/util.js';
import { ensureSchema } from '../_lib/schema.js';
import { STUDIO_EMAIL } from '../_lib/desk.js';
import { ITEM, euro, setupServizi, stripe, registraServizio } from '../_lib/servizi.js';

const pagina = (titolo, corpo, status = 200) => new Response(`<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>${esc(titolo)} | Giulia Di Lorenzo</title>
<style>@font-face{font-family:"Host Grotesk";src:url(/assets/fonts/HostGrotesk.woff2) format("woff2");font-weight:300 800;font-display:swap}
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:flex;flex-direction:column;background:#E9E5E2;color:#3B3431;font:400 17px/1.5 "Host Grotesk",system-ui,sans-serif}a{color:inherit}
header,footer{padding:22px clamp(18px,4vw,44px)}header a{font-size:25px;font-weight:600;letter-spacing:-.03em;text-decoration:none}footer{font-size:14px;color:#655B56}
main{flex:1;display:grid;place-items:center;padding:20px 18px}section{width:100%;max-width:600px;background:#fff;border-radius:22px;padding:clamp(26px,6vw,52px)}
h1{font-size:clamp(30px,6vw,42px);font-weight:500;line-height:1.03;letter-spacing:-.035em;margin:0 0 18px;text-wrap:balance}p{margin:0 0 16px}.per{color:#655B56;margin:0 0 10px}.det{white-space:pre-line}
.tot{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:4px 20px;border-top:1px solid #3B343126;margin:30px 0 24px;padding-top:20px}.tot b{font-size:38px;font-weight:500;letter-spacing:-.03em}
button{width:100%;min-height:56px;border:0;border-radius:14px;background:#46382F;color:#fff;font:600 17px "Host Grotesk",system-ui,sans-serif;cursor:pointer}button:hover{background:#2E241E}:focus-visible{outline:3px solid #A9786A;outline-offset:3px}.nota{font-size:14.5px;color:#655B56;margin:16px 0 0}</style></head>
<body><header><a href="/">Giulia Di Lorenzo</a></header><main><section>${corpo}</section></main><footer>Giulia Di Lorenzo, P. IVA 04611870983 · <a href="mailto:${STUDIO_EMAIL}">${STUDIO_EMAIL}</a> · <a href="/privacy/">Privacy</a></footer></body></html>`, {
  status, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'private, no-store', 'referrer-policy': 'same-origin', 'x-robots-tag': 'noindex', 'x-frame-options': 'DENY' },
});
const scrivimi = `<p>Scrivimi a <a href="mailto:${STUDIO_EMAIL}">${STUDIO_EMAIL}</a> e lo sistemiamo.</p>`;
const inAttesa = () => pagina('Pagamento in verifica', '<h1>Sto aspettando la conferma della banca</h1><p>Di solito bastano pochi secondi. Ricarica la pagina tra poco e non ripetere il pagamento.</p>', 202);

export async function onRequest({ request, env, params }) {
  const url = new URL(request.url);
  if (!['GET', 'POST'].includes(request.method)) return new Response('', { status: 405 });
  const nonTrovato = () => pagina('Link non valido', `<h1>Questo link non è valido</h1>${scrivimi}`, 404);
  if (!env.DB || !/^[a-f0-9-]{36}$/.test(params.token)) return nonTrovato();
  await ensureSchema(env);
  await setupServizi(env.DB);
  const leggi = () => env.DB.prepare('SELECT * FROM pagamenti_servizi WHERE token = ?').bind(params.token).first();
  let p = await leggi();
  if (!p) return nonTrovato();

  // Sessione già aperta: si riprende quella, così non si paga due volte.
  let sessione = null;
  if (p.stato === 'aperto' && p.stripe_session && env.STRIPE_SECRET_KEY && (request.method === 'POST' || url.searchParams.has('grazie'))) {
    const r = await stripe(env, 'checkout/sessions/' + p.stripe_session).catch(() => null);
    if (!r?.ok) { if (request.method === 'POST') return pagina('Riprova', `<h1>Il pagamento non si apre</h1><p>Riprova tra qualche minuto.</p>${scrivimi}`, 503); }
    else sessione = r.dati;
    if (sessione?.status === 'complete') {
      if (sessione.payment_status !== 'paid') return inAttesa();
      await registraServizio(sessione, env); p = await leggi();
    }
  }
  if (p.stato === 'pagato') return pagina('Pagamento ricevuto', `<h1>Pagamento ricevuto, grazie</h1><p>${esc(p.titolo)}, ${euro(p.importo_cent)}.</p><p>Ti scrivo per i prossimi passi e ti invio la fattura. Trovi la conferma anche nella tua email.</p>`);
  if (p.stato === 'annullato') return pagina('Link non più attivo', `<h1>Questo link non è più attivo</h1>${scrivimi}`, 410);

  if (request.method === 'GET') {
    if (url.searchParams.has('grazie')) return inAttesa();
    return pagina(p.titolo, `${p.cliente_nome ? `<p class="per">Per ${esc(p.cliente_nome)}</p>` : ''}<h1>${esc(p.titolo)}</h1>${p.dettagli ? `<p class="det">${esc(p.dettagli)}</p>` : ''}
<div class="tot"><span>Totale</span><b>${euro(p.importo_cent)}</b></div><form method="post"><button>Vai al pagamento</button></form>
<p class="nota">Paghi con carta sulla pagina protetta di Stripe, dove ti chiedo anche i dati per la fattura. Sono in regime forfettario: l’IVA non si aggiunge.</p>`);
  }

  if (!sameOrigin(request)) return new Response('', { status: 403 });
  if (!env.STRIPE_SECRET_KEY || !env.STRIPE_WEBHOOK_SECRET) return pagina('Pagamento non disponibile', `<h1>Il pagamento non è disponibile</h1>${scrivimi}`, 503);
  if (sessione?.status === 'open' && sessione.url) return Response.redirect(sessione.url, 303);

  const qui = url.origin + url.pathname;
  const f = new URLSearchParams({
    mode: 'payment', locale: 'it', 'allowed_payment_method_types[0]': 'card', client_reference_id: p.token, 'metadata[item]': ITEM,
    customer_email: p.cliente_email, billing_address_collection: 'required', success_url: qui + '?grazie', cancel_url: qui,
    'line_items[0][quantity]': '1', 'line_items[0][price_data][currency]': 'eur', 'line_items[0][price_data][unit_amount]': String(p.importo_cent), 'line_items[0][price_data][product_data][name]': p.titolo,
  });
  // Dati per la fattura.
  [['intestazione', 'Nome o ragione sociale per la fattura'], ['codice', 'Codice fiscale o partita IVA'], ['recapito', 'Codice SDI o PEC']].forEach(([k, l], i) => {
    f.set(`custom_fields[${i}][key]`, k); f.set(`custom_fields[${i}][type]`, 'text');
    f.set(`custom_fields[${i}][label][type]`, 'custom'); f.set(`custom_fields[${i}][label][custom]`, l);
    if (k === 'recapito') f.set(`custom_fields[${i}][optional]`, 'true');
  });
  const r = await stripe(env, 'checkout/sessions', f).catch(() => null);
  if (!r?.ok || !r.dati.livemode || !String(r.dati.url).startsWith('https://checkout.stripe.com/')) {
    console.error('Servizi: sessione Stripe non creata', r?.dati?.error?.code || r?.dati?.error?.type || '');
    return pagina('Riprova', `<h1>Il pagamento non si apre</h1><p>Riprova tra qualche minuto.</p>${scrivimi}`, 503);
  }
  await env.DB.prepare('UPDATE pagamenti_servizi SET stripe_session = ? WHERE id = ?').bind(r.dati.id, p.id).run();
  return Response.redirect(r.dati.url, 303);
}
