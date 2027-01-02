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
// diretto: si compra anche dal sito (api/acquista.js). Senza prezzo il pulsante resta spento.
// studio.py legge i prezzi da qui: dopo una modifica eseguire python3 build.py.
export const SERVIZI = [
  { id: 'consulenza', diretto: true, nome: 'Consulenza di un’ora', cent: 9000, dettagli: 'Un’ora in videochiamata su sito, annunci e numeri. Entro due giorni lavorativi ricevi un riepilogo scritto con le priorità.' },
  { id: 'shopify-una', diretto: true, nome: 'Ottimizzazione Shopify, una pagina', cent: 39000, dettagli: 'Una pagina riordinata su telefono e computer, testi rivisti per un prodotto, un giro di modifiche e controllo dei dati dopo 30 giorni.' },
  { id: 'shopify-tutto', diretto: true, meta: true, nome: 'Ottimizzazione Shopify, percorso completo', cent: 89000, dettagli: 'Home, pagina prodotto e carrello su telefono e computer, testi rivisti per tre prodotti, impostazioni di pagamento e spedizione controllate, Google Analytics collegato e provato, un giro di modifiche e controllo dei dati dopo 30 giorni.' },
  { id: 'campagne', nome: 'Campagne pubblicitarie', cent: 30000, mensile: true, dettagli: '' },
  { id: 'sito', meta: true, nome: 'Sito e landing', cent: null, dettagli: '' },
  { id: 'email', meta: true, nome: 'Email e automazioni', cent: null, dettagli: '' },
  { id: 'numeri', nome: 'Tracciamento e numeri', cent: null, dettagli: '' },
  { id: 'altro', nome: 'Altro', cent: null, dettagli: '' },
];
// Quanto si paga subito comprando dal sito.
export const primoImporto = (s) => (s.cent && s.meta ? Math.ceil(s.cent / 2) : s.cent);
export const servizioDi = (id) => SERVIZI.find((x) => x.id === id);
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
  const cd = s.customer_details || {}, m = s.metadata, token = String(s.client_reference_id || '');
  // Acquisto dal sito: la riga nasce qui, a pagamento avvenuto.
  const scelto = m.diretto === 'si' && /^[a-f0-9-]{36}$/.test(token) && cd.email ? servizioDi(m.servizio) : null;
  if (scelto) await db.prepare("INSERT OR IGNORE INTO pagamenti_servizi (token, servizio, titolo, dettagli, importo_cent, cliente_nome, cliente_email) VALUES (?, ?, ?, ?, ?, ?, ?)")
    .bind(token, scelto.id, m.titolo || scelto.nome, scelto.dettagli, s.amount_total, cd.name || '', cd.email.toLowerCase()).run();
  const p = await db.prepare('SELECT * FROM pagamenti_servizi WHERE token = ?').bind(token).first();
  if (!p || p.importo_cent !== s.amount_total) return json({ ok: false }, 400);
  const campo = (k) => (s.custom_fields || []).find((f) => f.key === k)?.text?.value || '';
  const fattura = { intestazione: campo('intestazione'), codice: campo('codice'), recapito: campo('recapito'), indirizzo: cd.address || {} };
  const nome = fattura.intestazione || p.cliente_nome || cd.name || '';
  const nuovo = await db.prepare(`INSERT OR IGNORE INTO ordini (stripe_session, prodotto_id, importo_cent, valuta, cliente_nome, cliente_email, indirizzo, note)
    VALUES (?, 'servizi', ?, 'eur', ?, ?, ?, ?)`).bind(s.id, s.amount_total, nome, p.cliente_email, JSON.stringify(fattura.indirizzo), 'Servizio: ' + p.titolo).run();
  const primo = await db.prepare("UPDATE pagamenti_servizi SET stato = 'pagato', stripe_session = ?, fattura = ?, pagato_il = datetime('now') WHERE id = ? AND stato <> 'pagato'").bind(s.id, JSON.stringify(fattura), p.id).run();
  if (!nuovo.meta.changes) return json({ ok: true, duplicato: true });
  // Chi compra dal sito compare tra i «Clienti Studio», con la provenienza della visita.
  if (scelto && !p.richiesta_id) {
    const c = await db.prepare("INSERT INTO richieste (tipo, nome, email, dati, fase, valore_cent) VALUES ('studio', ?, ?, ?, 'cliente', ?)")
      .bind(nome, p.cliente_email, JSON.stringify({ acquisto: p.titolo, pagina: m.pagina || '', provenienza: m.provenienza || '', consenso_marketing: 'no' }), scelto.cent).run();
    await db.prepare('UPDATE pagamenti_servizi SET richiesta_id = ? WHERE id = ?').bind(c.meta.last_row_id, p.id).run();
  }
  if (p.richiesta_id) await db.prepare("UPDATE richieste SET fase = 'cliente' WHERE id = ? AND tipo = 'studio'").bind(p.richiesta_id).run();
  const doppio = !primo.meta.changes;
  const n = primoNome(p.cliente_nome);
  const invia = (m) => brevoEmail(env, { mittente: 'Giulia Di Lorenzo', da: STUDIO_EMAIL, ...m }).catch(() => false);
  if (!(await invia({
    to: p.cliente_email, name: p.cliente_nome, rispondi: STUDIO_EMAIL, subject: 'Pagamento ricevuto',
    html: `<div style="font:17px/1.55 Helvetica,Arial,sans-serif;color:#3B3431;max-width:560px"><p>Ciao${n ? ' ' + esc(n) : ''},</p><p>ho ricevuto il pagamento di <b>${euro(p.importo_cent)}</b> per <b>${esc(p.titolo)}</b>.</p><p>${scelto ? `Il prossimo passo è rispondere a poche domande, così arrivo preparata: <a href="${linkPagamento(token)}">apri la tua pagina</a>. Il link è personale.</p><p>Ti invio` : 'Ti scrivo per concordare i prossimi passi e ti invio'} la fattura con i dati che hai indicato. Se vuoi aggiungere qualcosa, rispondi a questa email.</p><p>A presto,<br>Giulia Di Lorenzo</p></div>`,
  }))) console.error('Servizi: conferma al cliente non inviata');
  if (env.NOTIFICHE_EMAIL) await invia({
    to: env.NOTIFICHE_EMAIL, subject: `${doppio ? 'Pagamento doppio, da rimborsare' : 'Pagamento ricevuto'}: ${euro(p.importo_cent)}`,
    html: `<p>${esc(nome)} (${esc(p.cliente_email)}) ha pagato ${euro(p.importo_cent)} per ${esc(p.titolo)}.</p>${doppio ? '<p><b>Questo link risultava già pagato: controlla su Stripe e rimborsa uno dei due pagamenti.</b></p>' : p.stato === 'annullato' ? '<p><b>Avevi annullato questo link: il cliente era già nella pagina di pagamento.</b></p>' : ''}<p>Dati per la fattura<br>Intestazione: ${esc(fattura.intestazione)}<br>Codice fiscale o partita IVA: ${esc(fattura.codice)}<br>Codice SDI o PEC: ${esc(fattura.recapito || 'non indicato')}</p>`,
  });
  return json({ ok: true });
}

// Parametri comuni alle due strade (link dal back office e acquisto dal sito).
export function parametriSessione(token, titolo, cent, successo, annulla) {
  const f = new URLSearchParams({
    mode: 'payment', locale: 'it', 'allowed_payment_method_types[0]': 'card', client_reference_id: token, 'metadata[item]': ITEM,
    billing_address_collection: 'required', success_url: successo, cancel_url: annulla,
    'line_items[0][quantity]': '1', 'line_items[0][price_data][currency]': 'eur', 'line_items[0][price_data][unit_amount]': String(cent), 'line_items[0][price_data][product_data][name]': titolo,
  });
  [['intestazione', 'Nome o ragione sociale per la fattura'], ['codice', 'Codice fiscale o partita IVA'], ['recapito', 'Codice SDI o PEC']].forEach(([k, l], i) => {
    f.set(`custom_fields[${i}][key]`, k); f.set(`custom_fields[${i}][type]`, 'text');
    f.set(`custom_fields[${i}][label][type]`, 'custom'); f.set(`custom_fields[${i}][label][custom]`, l);
    if (k === 'recapito') f.set(`custom_fields[${i}][optional]`, 'true');
  });
  return f;
}
export const sessioneValida = (r) => !!r?.ok && r.dati.livemode === true && String(r.dati.url).startsWith('https://checkout.stripe.com/');
