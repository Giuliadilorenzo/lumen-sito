// Funzioni condivise dalle API di lumen
export const json = (data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });

export const clean = (v, max = 2000) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
export const isEmail = (e) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e || '');

// Legge il corpo come JSON o come modulo
export async function readBody(request) {
  const type = request.headers.get('content-type') || '';
  if (type.includes('application/json')) return await request.json();
  const fd = await request.formData();
  const o = {}; for (const [k, v] of fd.entries()) o[k] = v; return o;
}

// Blocca invii da altri siti
export function sameOrigin(request) {
  const origin = request.headers.get('origin');
  if (!origin) return true;
  return new URL(origin).host === new URL(request.url).host;
}

// ---------------- Brevo ----------------
export async function brevoAddContact(env, email, attributes = {}, extraLists = []) {
  if (!env.BREVO_API_KEY || !env.BREVO_LIST_ID) return false;
  const r = await fetch('https://api.brevo.com/v3/contacts', {
    method: 'POST',
    headers: { 'api-key': String(env.BREVO_API_KEY).trim(), 'content-type': 'application/json', accept: 'application/json' },
    body: JSON.stringify({ email, attributes, listIds: [Number(env.BREVO_LIST_ID), ...extraLists.map(Number)], updateEnabled: true }),
  });
  if (r.ok || r.status === 204) return true;
  // se Brevo rifiuta un attributo (es. non ancora creato), iscrive comunque il contatto senza attributi
  if (Object.keys(attributes).length) return brevoAddContact(env, email, {}, extraLists);
  return false;
}

export async function brevoEmail(env, { to, name, subject, html }) {
  if (!env.BREVO_API_KEY || !env.BREVO_SENDER || !to) return false;
  const r = await fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST',
    headers: { 'api-key': String(env.BREVO_API_KEY).trim(), 'content-type': 'application/json', accept: 'application/json' },
    body: JSON.stringify({ sender: { email: env.BREVO_SENDER, name: 'lumen' }, to: [{ email: to, name: name || to }], subject, htmlContent: html }),
  });
  return r.ok;
}

export const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
