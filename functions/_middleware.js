// Porta tutte le visite sul dominio principale ehilumen.com
// (www.ehilumen.com e lumen-sito.pages.dev vengono reindirizzati con 301).
const PRINCIPALE = 'ehilumen.com';
const STUDIO = 'studio.ehilumen.com';
const DA_REINDIRIZZARE = new Set(['www.ehilumen.com', 'lumen-sito.pages.dev']);

export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (DA_REINDIRIZZARE.has(url.hostname)) {
    url.hostname = PRINCIPALE;
    url.protocol = 'https:';
    return Response.redirect(url.toString(), 301);
  }
  // Lumen Studio: studio.ehilumen.com mostra le pagine della cartella /studio/
  // (moduli e risorse condivisi con il sito principale).
  if (url.hostname === STUDIO) {
    if (url.pathname.startsWith('/api/') || url.pathname.startsWith('/assets/')) return context.next();
    if (url.pathname.startsWith('/studio/')) { url.pathname = url.pathname.slice(7); return Response.redirect(url.toString(), 301); }
    if (/^\/autori\/?$/.test(url.pathname)) return Response.redirect('https://' + STUDIO + '/' + url.search, 302);
    const asset = new URL(url); asset.pathname = '/studio' + url.pathname;
    const res = await context.env.ASSETS.fetch(new Request(asset, context.request));
    if (res.status !== 404) return res;
    return context.env.ASSETS.fetch(new Request(new URL('/studio/', url), context.request));
  }
  // La vecchia pagina Ads per autori non c'è più: rimanda allo Studio.
  if (url.hostname === PRINCIPALE && /^\/lancia-il-tuo-libro\/?$/.test(url.pathname)) {
    return Response.redirect('https://' + STUDIO + '/' + url.search, 302);
  }
  // Sul dominio principale la cartella /studio/ rimanda al sito dello Studio.
  if (url.hostname === PRINCIPALE && url.pathname.startsWith('/studio/')) {
    return Response.redirect('https://' + STUDIO + url.pathname.slice(7) + url.search, 301);
  }
  return context.next();
}
