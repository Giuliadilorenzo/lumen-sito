// Iscrizioni via email: ogni modulo ha le sue liste Brevo e una copia nel backoffice (tabella iscritti).
import { BREVO_NEWSLETTER_LIST, brevoUpsertContact, brevoEmail, esc } from './util.js';
import { ensureSchema } from './schema.js';

// Liste d'attesa: id mandato dal modulo (campo «fonte») → lista Brevo «Avvisami · …».
// Chi le usa chiede un solo avviso all'uscita: entra nella newsletter solo se spunta la casella.
export const LISTE_ATTESA = Object.freeze({
  'drop-lato-ab': 17, 'pdp-lato-a-lato-b': 17,
  'drop-planner-korea': 18, 'pdp-uno-due-tre-corea': 18,
  'drop-adesivi-vita-vera': 19, 'linea-adesivi': 19,
  'foglio-lato-b': 19, 'foglio-planner': 19, 'foglio-kakebo-kit': 19, 'foglio-vita-vera': 19,
  'linea-diari': 20,
});

const numeri = (s) => String(s || '').split(',').map(Number).filter((n) => Number.isInteger(n) && n > 0);

// Salva o aggiorna l'iscritto. Le liste si sommano e l'iscrizione alla newsletter non si perde
// se la stessa persona compila poi un altro modulo.
// Restituisce le liste da mandare a Brevo (con quelle rimaste in sospeso), o null se non ha salvato.
async function salvaIscritto(env, dati, tentativi = 2) {
  const { email, fonte, liste } = dati;
  if (!env.DB) return null;
  try {
    await ensureSchema(env);
    const prima = await env.DB.prepare('SELECT fonte, liste, newsletter, brevo_ok FROM iscritti WHERE email = ?').bind(email).first();
    const tutte = [...new Set([...(prima ? numeri(prima.liste) : []), ...(prima && prima.newsletter ? [BREVO_NEWSLETTER_LIST] : []), ...liste])];
    await env.DB.prepare(`INSERT INTO iscritti (email, fonte, brevo_ok, newsletter, liste) VALUES (?, ?, 0, ?, ?)
      ON CONFLICT(email) DO UPDATE SET fonte = excluded.fonte, brevo_ok = 0, newsletter = excluded.newsletter, liste = excluded.liste`)
      .bind(email, fonte, tutte.includes(BREVO_NEWSLETTER_LIST) ? 1 : 0, tutte.join(',')).run();
    return prima && !prima.brevo_ok ? [...new Set([...listeDaRiprovare(prima), ...liste])] : liste;
  } catch (e) {
    if (tentativi > 1) { await new Promise((r) => setTimeout(r, 300)); return salvaIscritto(env, dati, tentativi - 1); }
    console.error('Lumen: impossibile salvare localmente l’iscrizione', String(e && e.message));
    return null;
  }
}

export async function segnaSincronizzato(env, email) {
  try { await env.DB.prepare('UPDATE iscritti SET brevo_ok = 1 WHERE email = ?').bind(email).run(); }
  catch { console.error('Lumen: impossibile registrare lo stato di sincronizzazione dell’iscrizione'); }
}

// Salva nel backoffice, poi iscrive alle liste Brevo. Restituisce { saved, brevo }.
export async function iscrivi(env, { email, fonte, tag, liste }) {
  const daInviare = await salvaIscritto(env, { email, fonte, liste });
  const saved = daInviare !== null;
  const brevo = await brevoUpsertContact(env, email, { FONTE: tag }, daInviare || liste).catch(() => false);
  if (saved && brevo) await segnaSincronizzato(env, email);
  // Mai in silenzio: se manca la copia nel backoffice, avvisa Lumen con email e modulo.
  if (!saved && brevo && env.NOTIFICHE_EMAIL) await brevoEmail(env, { to: env.NOTIFICHE_EMAIL, subject: 'Iscrizione su Brevo ma non nel backoffice', html: `<p>${esc(email)} (${esc(tag)}) è su Brevo ma non è stato salvato nel backoffice.</p>` }).catch(() => {});
  return { saved, brevo };
}

// Per il pulsante «Riprova» del backoffice: rimanda alle liste salvate con l'iscrizione.
export function listeDaRiprovare(row) {
  const liste = numeri(row.liste);
  if (liste.length) return liste;
  // Iscrizioni precedenti alla colonna «liste».
  const vecchie = { 'risorsa-un-mese-di-kakebo': 4, 'risorsa-sfondi-telefono': 11, 'risorsa-calcolatore-reel': 13, 'challenge-gennaio-2027': 12 };
  const extra = vecchie[(row.fonte || '').split(' · ')[0]];
  return extra ? [BREVO_NEWSLETTER_LIST, extra] : [BREVO_NEWSLETTER_LIST];
}
