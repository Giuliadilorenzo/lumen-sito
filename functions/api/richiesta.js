import { json, readBody, clean, isEmail, sameOrigin, brevoEmail, brevoRequestContact, BREVO_REQUEST_LISTS, listaConsenso, esc } from '../_lib/util.js';
import { STUDIO_EMAIL } from '../_lib/desk.js';
import { iscrivi } from '../_lib/iscrizioni.js';
import { emailRichiestaStudio } from '../_lib/email-studio.js';

const CONSENSO_TESTO = 'Sì, voglio ricevere via email novità, uscite e offerte di Lumen. Il consenso è facoltativo e posso revocarlo quando voglio.';
// Uguale alla casella del modulo in studio.py: se cambia lì, cambia anche qui.
const CONSENSO_STUDIO = 'Accetto di ricevere email da Giulia Di Lorenzo, anche commerciali (facoltativo).';

// Da dove arriva la richiesta: si legge dall'indirizzo della pagina del modulo, senza salvare nulla nel browser.
export function provenienza(referer) {
  let u; try { u = new URL(referer); } catch { return {}; }
  const p = (k) => clean(u.searchParams.get(k) || '', 80);
  const utm = [p('utm_source'), p('utm_medium'), p('utm_campaign')].filter(Boolean).join(' / ');
  const clic = u.searchParams.has('gclid') ? 'Google Ads' : u.searchParams.has('ttclid') ? 'TikTok' : u.searchParams.has('fbclid') ? 'Facebook o Instagram' : '';
  return { pagina: clean(u.pathname, 200), provenienza: utm || clic };
}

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
    if (!['tipo', 'privacy', 'website', 'lumen_vuoto', 'marketing', 'consenso_marketing', 'consenso_marketing_data', 'consenso_marketing_testo', 'brevo_ok', 'risposta_automatica'].includes(k)) dati[k] = clean(String(v), 3000);
  }
  if (tipo === 'studio') Object.assign(dati, provenienza(request.headers.get('referer')));
  dati.consenso_marketing = marketing ? 'si' : 'no';
  if (marketing) {
    dati.consenso_marketing_data = new Date().toISOString();
    dati.consenso_marketing_testo = tipo === 'studio' ? CONSENSO_STUDIO : CONSENSO_TESTO;
  }
  dati.brevo_ok = false;
  if (!env.DB) return json({ ok: false, errore: 'database non collegato' }, 500);
  // Salva prima di chiamare Brevo: nessuna richiesta persa in caso di disservizio.
  const result = await env.DB.prepare('INSERT INTO richieste (tipo, nome, email, dati) VALUES (?, ?, ?, ?)').bind(tipo, nome, email, JSON.stringify(dati)).run();
  const id = result.meta.last_row_id;
  const brevo = await brevoRequestContact(env, email, tipo, marketing).catch(() => false);
  dati.brevo_ok = brevo;
  // Con il consenso marketing la persona compare anche tra gli iscritti.
  if (marketing && listaConsenso(tipo)) await iscrivi(env, { email, fonte: `modulo-${tipo}`, tag: `modulo-${tipo}`, liste: [listaConsenso(tipo)] });
  // Conferma di ricezione, non promozionale. Al massimo una al giorno per indirizzo: il modulo non deve servire a riempire caselle altrui.
  if (tipo === 'studio') {
    try {
      const altre = await env.DB.prepare("SELECT COUNT(*) n FROM richieste WHERE tipo = 'studio' AND email = ? AND id <> ? AND creato_il > datetime('now', '-1 day') AND COALESCE(json_extract(dati, '$.pagina'), '') <> '/check-up/'").bind(email, id).first();
      const inviata = !altre.n && await brevoEmail(env, { to: email, mittente: 'Giulia Di Lorenzo', da: env.BREVO_SENDER_STUDIO, rispondi: STUDIO_EMAIL, ...emailRichiestaStudio(nome) });
      dati.risposta_automatica = inviata ? 'inviata' : altre.n ? 'già inviata nelle ultime 24 ore' : 'non inviata';
    } catch {
      dati.risposta_automatica = 'non inviata';
    }
  }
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
