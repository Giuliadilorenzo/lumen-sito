import { json, readBody, clean, isEmail, sameOrigin, brevoEmail, brevoRequestContact, BREVO_REQUEST_LISTS, BREVO_NEWSLETTER_LIST, esc } from '../_lib/util.js';
import { iscrivi } from '../_lib/iscrizioni.js';

const CONSENSO_TESTO = 'Sì, voglio ricevere via email novità, uscite e offerte di Lumen. Il consenso è facoltativo e posso revocarlo quando voglio.';

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  let b;
  try { b = await readBody(request); } catch { return json({ ok: false }, 400); }
  if (b.lumen_vuoto) return json({ ok: true }); // trappola anti-spam
  const tipo = clean(b.tipo, 20);
  if (!Object.hasOwn(BREVO_REQUEST_LISTS, tipo)) return json({ ok: false }, 400);
  const email = clean(b.email, 200).toLowerCase();
  if (!isEmail(email)) return json({ ok: false, errore: 'email non valida' }, 400);
  if (b.privacy !== 'on' && b.privacy !== 'si' && b.privacy !== true) return json({ ok: false, errore: 'conferma la lettura della privacy policy' }, 400);
  const nome = clean(b.nome || b.nomi, 200);
  const marketing = b.marketing === 'si';
  const dati = {};
  for (const [k, v] of Object.entries(b)) {
    if (!['tipo', 'privacy', 'website', 'lumen_vuoto', 'marketing', 'consenso_marketing', 'consenso_marketing_data', 'consenso_marketing_testo', 'brevo_ok'].includes(k)) dati[k] = clean(String(v), 3000);
  }
  dati.consenso_marketing = marketing ? 'si' : 'no';
  if (marketing) {
    dati.consenso_marketing_data = new Date().toISOString();
    dati.consenso_marketing_testo = CONSENSO_TESTO;
  }
  dati.brevo_ok = false;
  if (!env.DB) return json({ ok: false, errore: 'database non collegato' }, 500);
  // Salva prima di chiamare Brevo: nessuna richiesta persa in caso di disservizio.
  const result = await env.DB.prepare('INSERT INTO richieste (tipo, nome, email, dati) VALUES (?, ?, ?, ?)').bind(tipo, nome, email, JSON.stringify(dati)).run();
  const id = result.meta.last_row_id;
  const brevo = await brevoRequestContact(env, email, tipo, marketing).catch(() => false);
  dati.brevo_ok = brevo;
  // Con il consenso marketing la persona compare anche tra gli iscritti alla newsletter.
  if (marketing) await iscrivi(env, { email, fonte: `modulo-${tipo}`, tag: `modulo-${tipo}`, liste: [BREVO_NEWSLETTER_LIST] });
  try {
    await env.DB.prepare('UPDATE richieste SET dati = ? WHERE id = ?').bind(JSON.stringify(dati), id).run();
  } catch {
    console.error('Lumen: impossibile registrare lo stato di sincronizzazione della richiesta');
  }
  if (!brevo) console.error('Lumen: richiesta salvata ma non sincronizzata con Brevo', tipo);
  // La richiesta è già salvata. Notifica anche l'eventuale sincronizzazione in sospeso.
  if (env.NOTIFICHE_EMAIL) {
    const righe = Object.entries(dati).map(([k, v]) => `<p><b>${esc(k)}</b>: ${esc(v)}</p>`).join('');
    await brevoEmail(env, { to: env.NOTIFICHE_EMAIL, subject: `Nuova richiesta ${tipo} da ${nome || email}`, html: righe }).catch(() => {});
  }
  return json({ ok: true, brevo_ok: brevo, marketing });
}
