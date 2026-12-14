import { json } from '../../_lib/util.js';
export async function onRequestGet({ env, request }) {
  const { results } = await env.DB.prepare('SELECT * FROM iscritti ORDER BY creato_il DESC').all();
  if (new URL(request.url).searchParams.get('formato') === 'csv') {
    const csv = 'email,fonte,brevo,data\n' + results.map((r) => [r.email, r.fonte, r.brevo_ok, r.creato_il].map((x) => `"${String(x ?? '').replace(/"/g, '""')}"`).join(',')).join('\n');
    return new Response(csv, { headers: { 'content-type': 'text/csv; charset=utf-8', 'content-disposition': 'attachment; filename="iscritti-lumen.csv"' } });
  }
  return json({ iscritti: results });
}
