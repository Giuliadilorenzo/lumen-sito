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
// Liste CRM distinte: non usare queste liste come destinatari di campagne.
export const BREVO_REQUEST_LISTS = Object.freeze({ matrimonio: 7, pubblica: 8, autori: 9, collab: 10, studio: 14, ambassador: 15, illustratori: 16 });
export const BREVO_NEWSLETTER_LIST = 3;
export const BREVO_CLIENTI_DESK_LIST = 21; // chi ha comprato Creator Desk
// Chi dal modulo Studio accetta le email di Giulia Di Lorenzo (sito Marketing): separata dalla newsletter di Lumen (agende e libri).
export const BREVO_STUDIO_EMAIL_LIST = 22; // «Email · Lumen Studio»
// Chi dal check-up accetta le email: l'ingresso in questa lista avvia su Brevo la serie di 3 email dedicate.
export const BREVO_CHECKUP_LIST = 23; // «Email · Check-up attività»
// Lista promozionale in cui entra chi dà il consenso da un modulo di richiesta.
export const listaConsenso = (tipo) => (tipo === 'studio' ? BREVO_STUDIO_EMAIL_LIST : BREVO_NEWSLETTER_LIST);

export async function brevoUpsertContact(env, email, attributes = {}, listIds = []) {
  const ids = [...new Set(listIds.map(Number))];
  if (!env.BREVO_API_KEY || !ids.length || ids.some(id => !Number.isInteger(id) || id <= 0)) return false;
  const r = await fetch('https://api.brevo.com/v3/contacts', {
    method: 'POST',
    headers: { 'api-key': String(env.BREVO_API_KEY).trim(), 'content-type': 'application/json', accept: 'application/json' },
    body: JSON.stringify({ email, attributes, listIds: ids, updateEnabled: true }),
  });
  if (r.ok) return true;
  // Se un attributo è assente in Brevo, prova senza attributi; non modificare mai il blocco email.
  if (Object.keys(attributes).length && r.status === 400) return brevoUpsertContact(env, email, {}, ids);
  return false;
}

export async function brevoAddContact(env, email, attributes = {}, extraLists = []) {
  return brevoUpsertContact(env, email, attributes, [BREVO_NEWSLETTER_LIST, ...extraLists]);
}

export async function brevoRequestContact(env, email, tipo, marketing = false) {
  const listId = BREVO_REQUEST_LISTS[tipo];
  if (!Number.isInteger(listId)) return false;
  // L'assenza del consenso non cancella un'eventuale iscrizione precedente.
  // Non si alterano gli eventuali blocchi/disiscrizioni del contatto.
  return brevoUpsertContact(env, email, {}, [listId, ...(marketing && listaConsenso(tipo) ? [listaConsenso(tipo)] : [])]);
}

// da: indirizzo del mittente, se diverso da quello di Lumen (il sito Marketing passa STUDIO_EMAIL: il dominio è autenticato in Brevo dal 2/1/2027).
export async function brevoEmail(env, { to, name, subject, html, mittente = 'Lumen', da, rispondi }) {
  if (!env.BREVO_API_KEY || !env.BREVO_SENDER || !to) return false;
  const r = await fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST',
    headers: { 'api-key': String(env.BREVO_API_KEY).trim(), 'content-type': 'application/json', accept: 'application/json' },
    body: JSON.stringify({ sender: { email: da || env.BREVO_SENDER, name: mittente }, ...(rispondi ? { replyTo: { email: rispondi } } : {}), to: [{ email: to, name: name || to }], subject, htmlContent: html }),
  });
  return r.ok;
}

export const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
