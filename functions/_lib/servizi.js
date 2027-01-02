// Pagamenti dei servizi del sito Marketing. Un solo meccanismo per tutti: dal back office si crea un link
// personale (www.dilorenzogiulia.com/paga/…), il cliente paga con Stripe, il webhook registra l'incasso.
// Usa le stesse chiavi Stripe di Creator Desk: nessuna variabile in più.
import { json, esc, brevoEmail } from './util.js';
import { studio, STUDIO_EMAIL } from './desk.js';
import { primoNome } from './email-studio.js';

export const ITEM = 'servizio-v1';
// Prezzi fissi solo dove Giulia li ha approvati: se cambiano, aggiornare anche la pagina in studio.py.
// mensile: cent è il minimo da cui partire, da adattare al cliente (non si mostra sul sito).
// meta: di norma si paga metà all'inizio e metà alla fine.
// cent: null = a preventivo, l'importo si scrive quando si crea il link.
export const SERVIZI = [
  { id: 'shopify-una', nome: 'Ottimizzazione Shopify, una pagina', cent: 39000, dettagli: 'Una pagina riordinata su telefono e computer, testi rivisti per un prodotto, un giro di modifiche e controllo dei dati dopo 30 giorni.' },
  { id: 'shopify-tutto', meta: true, nome: 'Ottimizzazione Shopify, percorso completo', cent: 89000, dettagli: 'Home, pagina prodotto e carrello su telefono e computer, testi rivisti per tre prodotti, impostazioni di pagamento e spedizione controllate, un giro di modifiche e controllo dei dati dopo 30 giorni.' },
  { id: 'campagne', nome: 'Campagne pubblicitarie', cent: 30000, mensile: true, dettagli: '' },
  { id: 'sito', meta: true, nome: 'Sito e landing', cent: null, dettagli: '' },
  { id: 'email', meta: true, nome: 'Email e automazioni', cent: null, dettagli: '' },
  { id: 'numeri', nome: 'Tracciamento e numeri', cent: null, dettagli: '' },
  { id: 'altro', nome: 'Altro', cent: null, dettagli: '' },
];
export const euro = (c) => (c / 100).toFixed(2).replace('.', ',').replace(/\B(?=(\d{3})+,)/g, '.') + ' €';
export const linkPagamento = (token) => `${studio}/paga/${token}`;

export async function setupServizi(db) {
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS pagamenti_servizi (
      id INTEGER PRIMARY KEY AUTOINCREMENT, token TEXT UNIQUE NOT NULL, richiesta_id INTEGER,
      servizio TEXT NOT NULL, titolo TEXT NOT NULL, dettagli TEXT, importo_cent INTEGER NOT NULL,
      cliente_nome TEXT, cliente_email TEXT NOT NULL,
      stato TEXT NOT NULL DEFAULT 'aperto', -- aperto, pagato, annullato
      stripe_session TEXT, fattura TEXT,    -- fattura: JSON con i dati lasciati dal cliente
      creato_il TEXT NOT NULL DEFAULT (datetime('now')), pagato_il TEXT)`),
    // Riga nascosta: fa comparire gli incassi tra gli ordini del marketing.
    db.prepare("INSERT OR IGNORE INTO prodotti (id, nome, linea, prezzo_cent, descrizione, stato) VALUES ('servizi', 'Servizi', 'digitale', 0, 'Servizi venduti con link di pagamento', 'nascosto')"),
  ]);
}

export async function stripe(env, percorso, corpo) {
  const r = await fetch('https://api.stripe.com/v1/' + percorso, {
    method: corpo ? 'POST' : 'GET',
    headers: { Authorization: 'Bearer ' + String(env.STRIPE_SECRET_KEY).trim(), ...(corpo ? { 'Content-Type': 'application/x-www-form-urlencoded' } : {}) },
    ...(corpo ? { body: corpo.toString() } : {}),
  });
  return { ok: r.ok, dati: await r.json().catch(() => ({})) };
}

// Chiamata dal webhook e dalla pagina di ritorno: la riga in «ordini» fa sì che tutto accada una volta sola per sessione.
export async function registraServizio(s, env) {
  if (!s.livemode || s.mode !== 'payment' || s.payment_status !== 'paid' || s.currency !== 'eur' || s.metadata?.item !== ITEM) return json({ ok: false }, 400);
  const db = env.DB;
  await setupServizi(db);
  const p = await db.prepare('SELECT * FROM pagamenti_servizi WHERE token = ?').bind(String(s.client_reference_id || '')).first();
  if (!p || p.importo_cent !== s.amount_total) return json({ ok: false }, 400);
  const cd = s.customer_details || {};
  const campo = (k) => (s.custom_fields || []).find((f) => f.key === k)?.text?.value || '';
  const fattura = { intestazione: campo('intestazione'), codice: campo('codice'), recapito: campo('recapito'), indirizzo: cd.address || {} };
  const nome = fattura.intestazione || p.cliente_nome || cd.name || '';
  const nuovo = await db.prepare(`INSERT OR IGNORE INTO ordini (stripe_session, prodotto_id, importo_cent, valuta, cliente_nome, cliente_email, indirizzo, note)
    VALUES (?, 'servizi', ?, 'eur', ?, ?, ?, ?)`).bind(s.id, s.amount_total, nome, p.cliente_email, JSON.stringify(fattura.indirizzo), 'Servizio: ' + p.titolo).run();
  const primo = await db.prepare("UPDATE pagamenti_servizi SET stato = 'pagato', stripe_session = ?, fattura = ?, pagato_il = datetime('now') WHERE id = ? AND stato <> 'pagato'").bind(s.id, JSON.stringify(fattura), p.id).run();
  if (!nuovo.meta.changes) return json({ ok: true, duplicato: true });
  if (p.richiesta_id) await db.prepare("UPDATE richieste SET fase = 'cliente' WHERE id = ? AND tipo = 'studio'").bind(p.richiesta_id).run();
  const doppio = !primo.meta.changes;
  const n = primoNome(p.cliente_nome);
  const invia = (m) => brevoEmail(env, { mittente: 'Giulia Di Lorenzo', da: env.BREVO_SENDER_STUDIO, ...m }).catch(() => false);
  if (!(await invia({
    to: p.cliente_email, name: p.cliente_nome, rispondi: STUDIO_EMAIL, subject: 'Pagamento ricevuto',
    html: `<div style="font:17px/1.55 Helvetica,Arial,sans-serif;color:#3B3431;max-width:560px"><p>Ciao${n ? ' ' + esc(n) : ''},</p><p>ho ricevuto il pagamento di <b>${euro(p.importo_cent)}</b> per <b>${esc(p.titolo)}</b>.</p><p>Ti scrivo per concordare i prossimi passi e ti invio la fattura con i dati che hai indicato. Se vuoi aggiungere qualcosa, rispondi a questa email.</p><p>A presto,<br>Giulia Di Lorenzo</p></div>`,
  }))) console.error('Servizi: conferma al cliente non inviata');
  if (env.NOTIFICHE_EMAIL) await invia({
    to: env.NOTIFICHE_EMAIL, subject: `${doppio ? 'Pagamento doppio, da rimborsare' : 'Pagamento ricevuto'}: ${euro(p.importo_cent)}`,
    html: `<p>${esc(nome)} (${esc(p.cliente_email)}) ha pagato ${euro(p.importo_cent)} per ${esc(p.titolo)}.</p>${doppio ? '<p><b>Questo link risultava già pagato: controlla su Stripe e rimborsa uno dei due pagamenti.</b></p>' : p.stato === 'annullato' ? '<p><b>Avevi annullato questo link: il cliente era già nella pagina di pagamento.</b></p>' : ''}<p>Dati per la fattura<br>Intestazione: ${esc(fattura.intestazione)}<br>Codice fiscale o partita IVA: ${esc(fattura.codice)}<br>Codice SDI o PEC: ${esc(fattura.recapito || 'non indicato')}</p>`,
  });
  return json({ ok: true });
}
