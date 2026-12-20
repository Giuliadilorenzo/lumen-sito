// Foto caricate dal backoffice (pubbliche, cache lunga: ogni foto ha un nome unico).
export async function onRequestGet({ env, params }) {
  const id = String(params.id || '');
  if (!/^[a-f0-9]{20}\.(webp|jpg|png)$/.test(id) || !env.DB) return new Response('Non trovata', { status: 404 });
  const r = await env.DB.prepare('SELECT tipo, dati FROM media WHERE id = ?').bind(id).first();
  if (!r) return new Response('Non trovata', { status: 404 });
  const body = r.dati instanceof ArrayBuffer ? r.dati : new Uint8Array(r.dati);
  return new Response(body, { headers: { 'content-type': r.tipo, 'cache-control': 'public, max-age=31536000, immutable', 'x-content-type-options': 'nosniff' } });
}
