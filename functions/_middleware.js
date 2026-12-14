// Porta tutte le visite sul dominio principale ehilumen.com
// (www.ehilumen.com e lumen-sito.pages.dev vengono reindirizzati con 301).
const PRINCIPALE = 'ehilumen.com';
const DA_REINDIRIZZARE = new Set(['www.ehilumen.com', 'lumen-sito.pages.dev']);

export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (DA_REINDIRIZZARE.has(url.hostname)) {
    url.hostname = PRINCIPALE;
    url.protocol = 'https:';
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
