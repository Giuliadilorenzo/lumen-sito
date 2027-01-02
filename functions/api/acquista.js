// Acquisto diretto dal sito dei servizi a prezzo fisso. Il prezzo arriva da servizi.js, mai dal browser.
// Nulla viene salvato qui: la riga nasce quando Stripe conferma il pagamento (registraServizio).
import { clean, sameOrigin } from '../_lib/util.js';
import { studio, STUDIO_EMAIL } from '../_lib/desk.js';
import { conNome } from '../_lib/nome-stripe.js';
import { provenienza } from './richiesta.js';
import { servizioDi, primoImporto, parametriSessione, sessioneValida, stripe } from '../_lib/servizi.js';

const errore = (t, status) => new Response(`<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Giulia Di Lorenzo</title><main style="font:19px/1.5 system-ui;padding:12vh 24px;max-width:34em;margin:auto"><p>${t}</p><p><a href="javascript:history.back()">Torna indietro</a>, oppure scrivimi a <a href="mailto:${STUDIO_EMAIL}">${STUDIO_EMAIL}</a>.</p></main>`, { status, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return new Response('', { status: 403 });
  const b = await request.formData().catch(() => null);
  const s = servizioDi(clean(b?.get('servizio'), 40)), cent = s?.diretto ? primoImporto(s) : null;
  if (!cent) return errore('Questo servizio non si può ancora acquistare online.', 400);
  if (b.get('condizioni') !== 'si') return errore('Per continuare conferma di aver letto le condizioni.', 400);
  if (!env.DB || !env.STRIPE_SECRET_KEY || !env.STRIPE_WEBHOOK_SECRET) return errore('Il pagamento al momento non è disponibile.', 503);
  const titolo = s.nome + (s.meta ? ', acconto' : ''), da = provenienza(request.headers.get('referer')), token = crypto.randomUUID();
  const pagina = s.id === 'consulenza' ? '/consulenza/' : '/ottimizzazione-shopify/';
  const f = parametriSessione(token, titolo, cent, `${studio}/paga/${token}?s={CHECKOUT_SESSION_ID}`, studio + pagina);
  for (const [k, v] of Object.entries({ diretto: 'si', servizio: s.id, titolo, condizioni: 'servizi-v1', pagina: da.pagina || '', provenienza: da.provenienza || '' })) if (v) f.set(`metadata[${k}]`, v);
  const r = await conNome(f, (x) => stripe(env, 'checkout/sessions', x)).catch(() => null);
  if (!sessioneValida(r)) { console.error('Acquisto: sessione Stripe non creata', r?.dati?.error?.code || r?.dati?.error?.type || ''); return errore('Il pagamento non si apre. Riprova tra qualche minuto.', 503); }
  return Response.redirect(r.dati.url, 303);
}
