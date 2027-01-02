// Porta tutte le visite sul dominio principale ehilumen.com
// (www.ehilumen.com e lumen-sito.pages.dev vengono reindirizzati con 301).
const PRINCIPALE = 'ehilumen.com';
const STUDIO = 'www.dilorenzogiulia.com';
// Indirizzi precedenti dello Studio: le pagine rimandano al nuovo.
const STUDIO_VECCHI = new Set(['marketing.ehilumen.com', 'studio.ehilumen.com']);
const DA_REINDIRIZZARE = new Set(['www.ehilumen.com', 'lumen-sito.pages.dev']);

export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (DA_REINDIRIZZARE.has(url.hostname)) {
    url.hostname = PRINCIPALE;
    url.protocol = 'https:';
    return Response.redirect(url.toString(), 301);
  }
  // Senza www: di norma rimanda già il pannello del dominio; vale se un giorno arrivasse qui.
  if ('www.' + url.hostname === STUDIO) { url.hostname = STUDIO; url.protocol = 'https:'; return Response.redirect(url.toString(), 301); }
  // Solo anteprime dei rami: partendo da una pagina /studio/ i link del menu restano nel sito Marketing.
  if (url.hostname.endsWith('.lumen-sito.pages.dev') && !/^\/(studio|api|assets|admin|paga)(\/|$)/.test(url.pathname)) {
    let da = ''; try { da = new URL(context.request.headers.get('referer')).pathname; } catch {}
    if (da.startsWith('/studio/')) return Response.redirect(url.origin + '/studio' + url.pathname + url.search, 302);
  }
  // Vecchi indirizzi dello Studio. Moduli, link personali di Creator Desk, immagini delle email e
  // caratteri delle copie scaricate del calcolatore continuano a funzionare da qui, senza rimando.
  if (STUDIO_VECCHI.has(url.hostname)) {
    if (url.pathname.startsWith('/api/') || url.pathname.startsWith('/assets/')) return context.next();
    if (/^\/calcolatore-reel\/?$/.test(url.pathname)) return trasferisciCalcolatore(url.search);
    const percorso = url.pathname.startsWith('/studio/') ? url.pathname.slice(7) : url.pathname;
    return Response.redirect('https://' + STUDIO + percorso + url.search, 301);
  }
  // Sito Marketing: www.dilorenzogiulia.com mostra le pagine della cartella /studio/
  // (moduli e risorse condivisi con il sito principale).
  if (url.hostname === STUDIO) {
    if (/^\/(api|assets|paga)\//.test(url.pathname)) return context.next();
    if (url.pathname.startsWith('/studio/')) { url.pathname = url.pathname.slice(7); return Response.redirect(url.toString(), 301); }
    if (/^\/autori\/?$/.test(url.pathname)) return Response.redirect('https://' + STUDIO + '/' + url.search, 302);
    // Back office del marketing: l'accesso protetto (Cloudflare Access) è su ehilumen.com, qui basta una scorciatoia.
    if (/^\/admin(\/|$)/.test(url.pathname)) return Response.redirect('https://' + PRINCIPALE + '/admin/marketing/', 302);
    const asset = new URL(url); asset.pathname = '/studio' + url.pathname;
    const res = await context.env.ASSETS.fetch(new Request(asset, context.request));
    if (res.status !== 404) return res;
    // Indirizzo inesistente: pagina dedicata con stato 404, così Google non la scambia per la home.
    const nonTrovata = await context.env.ASSETS.fetch(new URL('/studio/404', url));
    return new Response(nonTrovata.body, { status: 404, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
  }
  // La vecchia pagina Ads per autori non c'è più: rimanda allo Studio.
  if (url.hostname === PRINCIPALE && /^\/lancia-il-tuo-libro\/?$/.test(url.pathname)) {
    return Response.redirect('https://' + STUDIO + '/' + url.search, 302);
  }
  // I link di pagamento dei servizi vivono solo sul sito Marketing.
  if (url.hostname === PRINCIPALE && url.pathname.startsWith('/paga/')) return Response.redirect('https://' + STUDIO + url.pathname, 302);
  // Sul dominio principale la cartella /studio/ rimanda al sito dello Studio.
  if (url.hostname === PRINCIPALE && url.pathname.startsWith('/studio/')) {
    return Response.redirect('https://' + STUDIO + url.pathname.slice(7) + url.search, 301);
  }
  return context.next();
}

// Il calcolatore salva le collaborazioni nel browser, legate all'indirizzo: un rimando semplice le farebbe
// sparire. Questa pagina le passa al nuovo indirizzo dopo il #, che non arriva mai al server.
function trasferisciCalcolatore(search) {
  const nuovo = 'https://' + STUDIO + '/calcolatore-reel/' + search;
  const testo = JSON.stringify(nuovo).replace(/</g, '\\u003c');
  const attributo = nuovo.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  return new Response(`<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Calcolatore | Giulia Di Lorenzo</title>
<script>(function(){var u=${testo},d=null;try{d=localStorage.getItem('lumen-calcolatore-reel')}catch(e){}location.replace(u+(d?'#dati='+encodeURIComponent(d):''))})()</script></head>
<body><p>Il calcolatore ha un nuovo indirizzo: <a href="${attributo}">aprilo qui</a>.</p></body></html>`, {
    headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' },
  });
}
