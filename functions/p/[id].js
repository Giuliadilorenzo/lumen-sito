// Scheda prodotto per i prodotti creati dal backoffice.
// Usa come cornice la pagina /prodotto/ generata da build.py (menu, footer, carrello) e ci inserisce il prodotto.
import { ensureSchema } from '../_lib/schema.js';
import { esc } from '../_lib/util.js';

const eur = (c) => (c / 100).toFixed(2).replace('.', ',') + ' €';
const paragrafi = (t) => String(t || '').split(/\n{2,}/).map((p) => p.trim()).filter(Boolean).map((p) => `<p>${esc(p).replace(/\n/g, '<br>')}</p>`).join('');

export async function onRequestGet({ env, params, request }) {
  const id = String(params.id || '').slice(0, 80);
  const url = new URL(request.url);
  const tpl = await env.ASSETS.fetch(new Request(new URL('/prodotto/', url), request));
  if (!env.DB || !tpl.ok) return env.ASSETS.fetch(new Request(new URL('/404', url), request));
  await ensureSchema(env);
  const p = await env.DB.prepare("SELECT * FROM prodotti WHERE id = ? AND stato IN ('attivo','in_arrivo')").bind(id).first();
  if (!p) {
    const nf = await env.ASSETS.fetch(new Request(new URL('/404', url), request));
    return new Response(nf.body, { status: 404, headers: nf.headers });
  }
  if (p.pagina) return Response.redirect(new URL(p.pagina, url).toString(), 301);

  let galleria = []; try { galleria = JSON.parse(p.galleria || '[]'); } catch (e) {}
  const foto = [p.foto, ...galleria].filter(Boolean);
  const live = p.stato === 'attivo';
  const esaurito = p.scorte !== null && p.scorte <= 0;
  const sotto = p.sottotitolo || p.descrizione || '';
  const prezzo = `<b class="pprice">${eur(p.prezzo_cent)}</b>${p.prezzo_barrato_cent ? ` <s class="pold">${eur(p.prezzo_barrato_cent)}</s>` : ''}`;
  const btn = !live ? `<a class="btn btn-line" href="#novita">Avvisami all’uscita</a>`
    : esaurito ? `<span class="btn btn-line" aria-disabled="true">Esaurito</span>`
    : `<a class="btn btn-blu" href="#novita" data-add="${esc(p.id)}" data-name="${esc(p.nome)}" data-price="${(p.prezzo_cent / 100).toFixed(2)}" data-img="${esc(p.foto || '')}" data-fallback="#novita" data-fallback-label="Avvisami quando è acquistabile">Aggiungi al carrello · ${eur(p.prezzo_cent)}</a>`;
  const body = `<section class="wrap pdp">
<div class="pdp-media">${foto.length ? foto.map((f, i) => `<img src="${esc(f)}" alt="${i ? '' : esc(p.nome)}" ${i ? 'loading="lazy"' : ''}>`).join('') : '<div class="pdp-ph"></div>'}</div>
<div class="pdp-info stack">
<p class="lab" style="color:var(--cobalto);margin:0">${esc(p.linea)}${live ? '' : ' · in arrivo'}</p>
<h1 class="h h-l">${esc(p.nome)}</h1>
${sotto ? `<p class="lead">${esc(sotto)}</p>` : ''}
<div class="prow">${prezzo}</div>
<div class="drop-actions" id="acquista">${btn}</div>
<div class="pdp-text">${paragrafi(p.testo)}</div>
</div></section>`;

  const titolo = `${p.nome} | Lumen`;
  const desc = (sotto || p.nome).slice(0, 160);
  const canon = `https://ehilumen.com/p/${p.id}/`;
  const ld = JSON.stringify({ '@context': 'https://schema.org', '@type': 'Product', name: p.nome, description: desc, image: foto.map((f) => 'https://ehilumen.com' + f), brand: { '@type': 'Brand', name: 'Lumen' },
    offers: { '@type': 'Offer', price: (p.prezzo_cent / 100).toFixed(2), priceCurrency: 'EUR', availability: !live ? 'https://schema.org/PreOrder' : esaurito ? 'https://schema.org/OutOfStock' : 'https://schema.org/InStock', url: canon } }).replace(/</g, '\\u003c');

  let html = await tpl.text();
  html = html.replace(/<title>[^<]*<\/title>/, `<title>${esc(titolo)}</title>`)
    .replace(/(<meta name="description" content=")[^"]*"/, `$1${esc(desc)}"`)
    .replace(/(<link rel="canonical" href=")[^"]*"/, `$1${canon}"`)
    .replace(/(<meta property="og:title" content=")[^"]*"/, `$1${esc(titolo)}"`)
    .replace(/(<meta property="og:description" content=")[^"]*"/, `$1${esc(desc)}"`)
    .replace(/(<meta property="og:url" content=")[^"]*"/, `$1${canon}"`)
    .replace(/<meta name="robots" content="noindex[^"]*">/, '')
    .replace('<!--PRODOTTO-->', body)
    .replace('</head>', `<script type="application/ld+json">${ld}</script></head>`);
  if (p.foto) html = html.replace(/(<meta property="og:image" content=")[^"]*"/, `$1https://ehilumen.com${esc(p.foto)}"`);
  return new Response(html, { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'public, max-age=60' } });
}
