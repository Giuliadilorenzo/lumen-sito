// Pagina di pagamento personale di un servizio. Il link si crea dal back office (Pagamenti).
import { conNome } from '../_lib/nome-stripe.js';
import { esc, sameOrigin, clean, brevoEmail } from '../_lib/util.js';
import { ensureSchema } from '../_lib/schema.js';
import { STUDIO_EMAIL } from '../_lib/desk.js';
import { euro, setupServizi, stripe, registraServizio, parametriSessione, sessioneValida, servizioDi } from '../_lib/servizi.js';

const pagina = (titolo, corpo, status = 200) => new Response(`<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>${esc(titolo)} | Giulia Di Lorenzo</title>
<style>@font-face{font-family:"Host Grotesk";src:url(/assets/fonts/HostGrotesk.woff2) format("woff2");font-weight:300 800;font-display:swap}
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:flex;flex-direction:column;background:#E9E5E2;color:#3B3431;font:400 17px/1.5 "Host Grotesk",system-ui,sans-serif}a{color:inherit}
header,footer{padding:22px clamp(18px,4vw,44px)}header a{font-size:25px;font-weight:600;letter-spacing:-.03em;text-decoration:none}footer{font-size:14px;color:#655B56}
main{flex:1;display:grid;place-items:center;padding:20px 18px}section{width:100%;max-width:600px;background:#fff;border-radius:22px;padding:clamp(26px,6vw,52px)}
h1{font-size:clamp(30px,6vw,42px);font-weight:500;line-height:1.03;letter-spacing:-.035em;margin:0 0 18px;text-wrap:balance}p{margin:0 0 16px}.per{color:#655B56;margin:0 0 10px}.det{white-space:pre-line}
.tot{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:4px 20px;border-top:1px solid #3B343126;margin:30px 0 24px;padding-top:20px}.tot b{font-size:38px;font-weight:500;letter-spacing:-.03em}
h2{font-size:25px;font-weight:500;letter-spacing:-.03em;margin:34px 0 8px}label{display:block;font-weight:500;margin:0 0 18px}input,textarea{display:block;width:100%;margin-top:7px;border:0;border-radius:14px;background:#F0ECE9;color:inherit;padding:14px 16px;font:400 17px/1.4 "Host Grotesk",system-ui,sans-serif}textarea{resize:vertical}
.btn{display:grid;place-items:center;text-decoration:none}button,.btn{width:100%;min-height:56px;border:0;border-radius:99px;background:#46382F;color:#fff;font:600 17px "Host Grotesk",system-ui,sans-serif;cursor:pointer}button:hover,.btn:hover{background:#2E241E}:focus-visible{outline:3px solid #A9786A;outline-offset:3px}.nota{font-size:14.5px;color:#655B56;margin:16px 0 0}</style></head>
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
  // Ritorno da un acquisto fatto sul sito: la riga può non esserci ancora, se il webhook è più lento.
  const s = url.searchParams.get('s') || '';
  if (!p && request.method === 'GET' && /^cs_live_[A-Za-z0-9]{1,150}$/.test(s) && env.STRIPE_SECRET_KEY) {
    const r = await stripe(env, 'checkout/sessions/' + s).catch(() => null);
    if (!r?.ok) return inAttesa();
    if (r.dati.client_reference_id !== params.token) return nonTrovato();
    if (r.dati.payment_status !== 'paid') return inAttesa();
    await registraServizio(r.dati, env); p = await leggi();
  }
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
  if (p.stato === 'pagato') return pagato(p, request, env);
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
  const f = parametriSessione(p.token, p.titolo, p.importo_cent, qui + '?grazie', qui);
  f.set('customer_email', p.cliente_email);
  const r = await conNome(f, (x) => stripe(env, 'checkout/sessions', x)).catch(() => null);
  if (!sessioneValida(r)) {
    console.error('Servizi: sessione Stripe non creata', r?.dati?.error?.code || r?.dati?.error?.type || '');
    return pagina('Riprova', `<h1>Il pagamento non si apre</h1><p>Riprova tra qualche minuto.</p>${scrivimi}`, 503);
  }
  await env.DB.prepare('UPDATE pagamenti_servizi SET stripe_session = ? WHERE id = ?').bind(r.dati.id, p.id).run();
  return Response.redirect(r.dati.url, 303);
}

// Dopo il pagamento. Per i servizi comprati dal sito: poche domande, che finiscono nella scheda del cliente.
// AGENDA_CONSULENZA (facoltativa, su Cloudflare): link alla pagina di prenotazione di Google Calendar. Senza, si chiedono tre orari.
async function pagato(p, request, env) {
  const fatto = `<h1>Pagamento ricevuto, grazie</h1><p>${esc(p.titolo)}, ${euro(p.importo_cent)}. Ti invio la fattura via email.</p>`;
  const c = servizioDi(p.servizio)?.diretto && p.richiesta_id ? await env.DB.prepare("SELECT id, dati FROM richieste WHERE id = ? AND tipo = 'studio'").bind(p.richiesta_id).first() : null;
  let dati = {}; try { dati = JSON.parse(c?.dati || '{}'); } catch {}
  if (!c || !dati.acquisto) return pagina('Pagamento ricevuto', fatto + '<p>Ti scrivo per i prossimi passi. Trovi la conferma anche nella tua email.</p>');
  const ora = p.servizio === 'consulenza', agenda = ora && /^https:\/\//.test(env.AGENDA_CONSULENZA || '') ? env.AGENDA_CONSULENZA : '';
  const prenota = agenda ? `<a class="btn" href="${esc(agenda)}" target="_blank" rel="noopener">Scegli giorno e ora</a>` : '';
  const domande = [['sito', ora ? 'Il tuo sito o profilo' : 'Indirizzo del negozio', 1], ['vendi', 'Cosa vendi, e a chi', 3], ['chiarire', ora ? 'Cosa vorresti chiarire in quest’ora' : 'Cosa vorresti migliorare', 3],
    ...(ora && !agenda ? [['orari', 'Tre momenti che ti andrebbero bene', 2]] : [])];
  if (request.method === 'POST' && !dati.risposte_il) {
    if (!sameOrigin(request)) return new Response('', { status: 403 });
    const b = await request.formData();
    for (const [k] of domande) dati[k] = clean(b.get(k), 2000);
    dati.risposte_il = new Date().toISOString();
    await env.DB.prepare('UPDATE richieste SET dati = ? WHERE id = ?').bind(JSON.stringify(dati), c.id).run();
    if (env.NOTIFICHE_EMAIL) await brevoEmail(env, { to: env.NOTIFICHE_EMAIL, mittente: 'Giulia Di Lorenzo', da: env.BREVO_SENDER_STUDIO, rispondi: p.cliente_email, subject: 'Risposte prima di iniziare: ' + p.titolo,
      html: `<p>${esc(p.cliente_nome)} (${esc(p.cliente_email)})</p>` + domande.map(([k, l]) => `<p><b>${esc(l)}</b><br>${esc(dati[k] || 'Nessuna risposta').replace(/\n/g, '<br>')}</p>`).join('') }).catch(() => false);
  }
  if (dati.risposte_il) return pagina('Risposte ricevute', `<h1>Ho ricevuto le tue risposte</h1><p>${agenda ? 'Se non l’hai ancora fatto, scegli quando vederci.' : ora ? 'Ti scrivo entro due giorni lavorativi con l’orario e il link della videochiamata.' : 'Ti scrivo entro due giorni lavorativi con i prossimi passi.'}</p>${prenota}<p class="nota">Vuoi aggiungere qualcosa? Scrivimi a <a href="mailto:${STUDIO_EMAIL}">${STUDIO_EMAIL}</a>.</p>`);
  return pagina('Pagamento ricevuto', `${fatto}${prenota}<h2>Prima di iniziare</h2><p>${ora ? 'Le tue risposte mi aiutano ad arrivare preparata. Bastano poche righe.' : 'Mi bastano poche righe per cominciare.'}</p>
<form method="post">${domande.map(([k, l, n]) => `<label>${l}${n === 1 ? `<input name="${k}" required maxlength="300">` : `<textarea name="${k}" rows="${n}" required maxlength="2000"></textarea>`}</label>`).join('')}<button>Invia le risposte</button></form>`);
}
