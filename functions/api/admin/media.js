// Caricamento foto dal backoffice. Il browser le ridimensiona prima (max ~1600 px, WebP o JPEG).
// Le foto stanno nel database e si vedono su /media/<id>.
import { json, sameOrigin } from '../../_lib/util.js';
const TIPI = { 'image/webp': 'webp', 'image/jpeg': 'jpg', 'image/png': 'png' };
const MAX = 1_500_000;

export async function onRequestPost({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const tipo = (request.headers.get('content-type') || '').split(';')[0].trim();
  if (!TIPI[tipo]) return json({ ok: false, errore: 'Formato non supportato (usa JPG, PNG o WebP).' }, 415);
  const buf = await request.arrayBuffer();
  if (!buf.byteLength) return json({ ok: false, errore: 'File vuoto.' }, 400);
  if (buf.byteLength > MAX) return json({ ok: false, errore: 'Foto troppo pesante (max 1,5 MB dopo il ridimensionamento).' }, 413);
  const id = crypto.randomUUID().replace(/-/g, '').slice(0, 20) + '.' + TIPI[tipo];
  const nome = (request.headers.get('x-nome-file') || '').slice(0, 120);
  await env.DB.prepare('INSERT INTO media (id, tipo, dati, nome, peso) VALUES (?, ?, ?, ?, ?)').bind(id, tipo, buf, nome, buf.byteLength).run();
  return json({ ok: true, url: '/media/' + id });
}
