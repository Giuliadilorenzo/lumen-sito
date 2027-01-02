// Riepilogo del check-up (/check-up/) via email. I numeri si salvano solo se la persona sceglie di condividerli.
import { json, clean, isEmail, sameOrigin, brevoEmail, brevoRequestContact, listaConsenso, BREVO_CHECKUP_LIST, esc } from '../_lib/util.js';
import { STUDIO_EMAIL } from '../_lib/desk.js';
import { iscrivi } from '../_lib/iscrizioni.js';
import { ckConti, ckTesti, ckEuro, ckCento } from '../_lib/checkup.js';
import { emailCheckup } from '../_lib/email-checkup.js';
import { provenienza } from './richiesta.js';

// Uguali alle caselle della pagina in studio.py: se cambiano lì, cambiano anche qui.
const CONSENSO_NUMERI = 'Condivido i miei numeri con Giulia Di Lorenzo, che può ricontattarmi per parlarne (facoltativo).';
const CONSENSO_EMAIL = 'Accetto di ricevere email da Giulia Di Lorenzo, anche commerciali (facoltativo).';
// Il modulo è pubblico e il piano Brevo è in comune con lo shop: pochi invii per indirizzo e un tetto al giorno.
const PER_INDIRIZZO = 3, AL_GIORNO = 60;

const impronta = async (s) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map((x) => x.toString(16).padStart(2, '0')).join('');

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await request.json().catch(() => null);
  if (!b || typeof b !== 'object') return json({ ok: false }, 400);
  if (b.lumen_vuoto) return json({ ok: true }); // trappola anti-spam
  const email = clean(b.email, 200).toLowerCase();
  if (!isEmail(email)) return json({ ok: false, errore: 'Controlla l’indirizzo email.' }, 400);
  const d = {};
  for (const k of ['prezzo', 'iva', 'prodotto', 'spedizione', 'visite', 'ordini', 'ads', 'clic']) d[k] = b[k];
  const r = ckConti(d);
  if (r.errore) return json({ ok: false, errore: r.errore.testo }, 400);
  if (!env.DB) return json({ ok: false }, 500);

  await env.DB.prepare('CREATE TABLE IF NOT EXISTS checkup_invii (id INTEGER PRIMARY KEY AUTOINCREMENT, chiave TEXT NOT NULL, il TEXT NOT NULL)').run();
  await env.DB.prepare("DELETE FROM checkup_invii WHERE il < datetime('now', '-1 day')").run();
  const chiave = await impronta(email);
  const n = await env.DB.prepare('SELECT COUNT(*) tutti, COALESCE(SUM(chiave = ?), 0) suoi FROM checkup_invii').bind(chiave).first();
  if (n.suoi >= PER_INDIRIZZO) return json({ ok: false, errore: 'Ho già mandato più riepiloghi a questo indirizzo. Riprova domani.' }, 429);
  if (n.tutti >= AL_GIORNO) return json({ ok: false, errore: 'Per oggi gli invii sono finiti. Riprova domani, il risultato resta qui sopra.' }, 429);
  const invio = (await env.DB.prepare("INSERT INTO checkup_invii (chiave, il) VALUES (?, datetime('now'))").bind(chiave).run()).meta.last_row_id;

  const marketing = b.marketing === 'si', condivisi = b.condividi === 'si';
  if (condivisi) await salva(env, request, { email, sito: clean(b.sito, 200), d, r, marketing });
  if (marketing) await iscrivi(env, { email, fonte: 'check-up', tag: 'check-up', liste: [listaConsenso('studio'), BREVO_CHECKUP_LIST] });

  const inviata = await brevoEmail(env, { to: email, mittente: 'Giulia Di Lorenzo', da: STUDIO_EMAIL, rispondi: STUDIO_EMAIL, ...emailCheckup(d, r) }).catch(() => false);
  if (inviata) return json({ ok: true });
  await env.DB.prepare('DELETE FROM checkup_invii WHERE id = ?').bind(invio).run();
  console.error('Check-up: riepilogo non inviato');
  return json({ ok: false, errore: condivisi ? 'Ho ricevuto i tuoi numeri, ma l’email non è partita. Il risultato resta qui sopra.' : 'L’email non è partita. Riprova tra poco, il risultato resta qui sopra.' }, 502);
}

// Finisce in «Clienti Studio» del back office, come le richieste dal modulo contatti.
async function salva(env, request, { email, sito, d, r, marketing }) {
  const ora = new Date().toISOString();
  const numeri = {
    'Ordine medio, IVA inclusa': ckEuro(d.prezzo), 'IVA': d.iva ? d.iva + '%' : 'Non applicata', 'Costo prodotti': ckEuro(d.prodotto), 'Spedizione e commissioni': ckEuro(d.spedizione),
    'Visite nel mese': String(d.visite), 'Ordini nel mese': String(d.ordini), 'Pubblicità nel mese': ckEuro(d.ads), 'Costo per clic usato': ckEuro(r.clic),
    'Spesa massima per cliente': ckEuro(r.margine), 'Ordini ogni 100 visite': d.visite ? ckCento(r.quota) : 'n.d.',
  };
  const dati = {
    sito, servizio: 'Check-up dei numeri. ' + ckTesti(r).titolo, ...numeri, ...provenienza(request.headers.get('referer')), pagina: '/check-up/',
    'Consenso a condividere i numeri': ora + ' · ' + CONSENSO_NUMERI, consenso_marketing: marketing ? 'si' : 'no',
    ...(marketing ? { consenso_marketing_data: ora, consenso_marketing_testo: CONSENSO_EMAIL } : {}), brevo_ok: false,
  };
  const id = (await env.DB.prepare("INSERT INTO richieste (tipo, nome, email, dati) VALUES ('studio', '', ?, ?)").bind(email, JSON.stringify(dati)).run()).meta.last_row_id;
  dati.brevo_ok = await brevoRequestContact(env, email, 'studio', marketing).catch(() => false);
  await env.DB.prepare('UPDATE richieste SET dati = ? WHERE id = ?').bind(JSON.stringify(dati), id).run().catch(() => {});
  if (env.NOTIFICHE_EMAIL) await brevoEmail(env, { to: env.NOTIFICHE_EMAIL, subject: `Check-up condiviso da ${email}`, html: Object.entries({ email, sito, esito: dati.servizio, ...numeri }).map(([k, v]) => `<p><b>${esc(k)}</b>: ${esc(v)}</p>`).join('') }).catch(() => {});
}
