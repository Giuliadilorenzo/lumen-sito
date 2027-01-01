// Aggiorna il database alla struttura del backoffice (una volta per avvio del server).
// Le colonne nuove vengono aggiunte solo se mancano: i dati esistenti restano intatti.
const COLONNE_PRODOTTI = [
  ['sottotitolo', 'TEXT'],          // riga breve sotto il nome (se vuota si usa descrizione)
  ['testo', 'TEXT'],                // descrizione lunga della scheda prodotto
  ['galleria', 'TEXT'],             // JSON: altre foto
  ['prezzo_barrato_cent', 'INTEGER'],
  ['scorte', 'INTEGER'],            // NULL = illimitate (stampa su richiesta)
  ['ordine', 'INTEGER DEFAULT 0'],  // posizione nello shop
  ['pagina', 'TEXT'],               // pagina dedicata già esistente (es. /kakebo-2027/)
  ['sku', 'TEXT'],
  ['aggiornato_il', 'TEXT'],
];

// Prodotti che hanno già una pagina scritta a mano nel sito.
export const CATALOGO = [
  ['caso-chiuso', 'Caso Chiuso', 'giochi', 1399, '200 enigmi gialli per allenare la mente', '/assets/img/caso-chiuso-copertina.jpg', 'attivo', '/prodotti/caso-chiuso/', 2],
  ['kakebo-2027', 'Kakebo 2027', 'agende', 1690, 'Il quaderno dei conti di casa', '/assets/img/kakebo-copertina.jpg', 'attivo', '/kakebo-2027/', 1],
  ['lato-a-lato-b', 'Lato A / Lato B', 'agende', 1699, 'Agenda non datata a due facciate · edizione Vinile', '/assets/img/drop/agenda-lato-vinile-a.jpg', 'attivo', '/prodotti/lato-a-lato-b/', 0],
  ['uno-due-tre-corea', 'Uno, due, tre, Corea!', 'agende', 1399, 'Diario di viaggio per la Corea del Sud', '/assets/img/corea/corea-copertina.jpg', 'attivo', '/prodotti/uno-due-tre-corea/', 0],
  // Prodotto digitale venduto su dilorenzogiulia.com: nascosto nello shop, serve per ordini e conteggio venduti.
  ['creator-desk', 'Creator Desk', 'digitale', 2970, 'Gestionale per creator · download digitale su Lumen Studio', '/assets/img/creator-desk-prodotto.jpg', 'nascosto', 'https://dilorenzogiulia.com/creator-desk/', 0],
];

let pronto = null;
export function ensureSchema(env) {
  if (!env.DB) return Promise.resolve();
  if (!pronto) pronto = aggiorna(env.DB).catch((e) => { pronto = null; throw e; });
  return pronto;
}

// Due richieste contemporanee possono aggiornare il database insieme: se la colonna c'è già, va bene così.
async function aggiungiColonna(db, tabella, colonna) {
  try { await db.prepare(`ALTER TABLE ${tabella} ADD COLUMN ${colonna}`).run(); }
  catch (e) { if (!/duplicate column/i.test(String(e && e.message))) throw e; }
}

async function aggiorna(db) {
  const { results } = await db.prepare('PRAGMA table_info(prodotti)').all();
  const ci = new Set(results.map((r) => r.name));
  for (const [nome, tipo] of COLONNE_PRODOTTI) {
    if (!ci.has(nome)) await aggiungiColonna(db, 'prodotti', `${nome} ${tipo}`);
  }
  const ord = new Set((await db.prepare('PRAGMA table_info(ordini)').all()).results.map((r) => r.name));
  if (!ord.has('nota_interna')) await aggiungiColonna(db, 'ordini', 'nota_interna TEXT');
  // Trattative dello Studio, sulle richieste di tipo «studio» (fase vuota = nuovo, ricontatta_il = AAAA-MM-GG).
  const ric = new Set((await db.prepare('PRAGMA table_info(richieste)').all()).results.map((r) => r.name));
  for (const [nome, tipo] of [['fase', 'TEXT'], ['valore_cent', 'INTEGER'], ['ricontatta_il', 'TEXT'], ['nota_interna', 'TEXT']]) {
    if (!ric.has(nome)) await aggiungiColonna(db, 'richieste', `${nome} ${tipo}`);
  }
  // newsletter = 0 per chi ha chiesto solo un avviso o la challenge; liste = ID delle liste Brevo.
  const isc = new Set((await db.prepare('PRAGMA table_info(iscritti)').all()).results.map((r) => r.name));
  if (!isc.has('newsletter')) await aggiungiColonna(db, 'iscritti', 'newsletter INTEGER NOT NULL DEFAULT 1');
  if (!isc.has('liste')) await aggiungiColonna(db, 'iscritti', 'liste TEXT');
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS media (
      id TEXT PRIMARY KEY, tipo TEXT NOT NULL, dati BLOB NOT NULL, nome TEXT, peso INTEGER,
      creato_il TEXT NOT NULL DEFAULT (datetime('now')))`),
    ...CATALOGO.map((r) => db.prepare(
      'INSERT OR IGNORE INTO prodotti (id, nome, linea, prezzo_cent, descrizione, foto, stato, pagina, ordine) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)').bind(...r)),
    ...CATALOGO.map((r) => db.prepare('UPDATE prodotti SET pagina = ? WHERE id = ? AND pagina IS NULL').bind(r[7], r[0])),
    db.prepare('CREATE TABLE IF NOT EXISTS impostazioni (chiave TEXT PRIMARY KEY, valore TEXT)'),
    db.prepare("UPDATE ordini SET prodotto_id = 'creator-desk' WHERE prodotto_id IS NULL AND note LIKE 'Creator Desk%'"),
  ]);
  // Una volta sola: il Kakebo 2027 è in vendita (nel vecchio database risultava «in arrivo»).
  const fatto = await db.prepare("SELECT 1 FROM impostazioni WHERE chiave = 'migr_kakebo_attivo'").first();
  if (!fatto) {
    await db.batch([
      db.prepare("UPDATE prodotti SET stato = 'attivo' WHERE id = 'kakebo-2027' AND stato = 'in_arrivo'"),
      db.prepare("INSERT OR IGNORE INTO impostazioni (chiave, valore) VALUES ('migr_kakebo_attivo', datetime('now'))"),
    ]);
  }
  // Una volta sola: toglie le righe delle prove tecniche dei moduli del 21/12/2026.
  const proveTolte = await db.prepare("SELECT 1 FROM impostazioni WHERE chiave = 'migr_prove_moduli_20261221'").first();
  if (!proveTolte) {
    await db.batch([
      db.prepare("DELETE FROM iscritti WHERE email LIKE 'ciao+test-%@ehilumen.com'"),
      db.prepare("DELETE FROM richieste WHERE email LIKE 'ciao+test-%@ehilumen.com'"),
      db.prepare("INSERT OR IGNORE INTO impostazioni (chiave, valore) VALUES ('migr_prove_moduli_20261221', datetime('now'))"),
    ]);
  }
  // Una volta sola: toglie i contatti delle prove dei moduli del 28/12/2026, dopo il passaggio a marketing.ehilumen.com.
  const proveMarketingTolte = await db.prepare("SELECT 1 FROM impostazioni WHERE chiave = 'migr_prove_moduli_20261228'").first();
  if (!proveMarketingTolte) {
    await db.batch([
      db.prepare("DELETE FROM richieste WHERE email = 'ciao+test-modulo@ehilumen.com'"),
      db.prepare("DELETE FROM iscritti WHERE email IN ('ciao+test-calcolatore@ehilumen.com', 'ciao+test-desk@ehilumen.com')"),
      db.prepare("DELETE FROM iscritti WHERE email = 'ciao@ehilumen.com' AND creato_il >= '2026-12-28 14:18:00'"),
      db.prepare("INSERT OR IGNORE INTO impostazioni (chiave, valore) VALUES ('migr_prove_moduli_20261228', datetime('now'))"),
    ]);
  }
  // Una volta sola: la pagina di Creator Desk segue il sito nel passaggio a dilorenzogiulia.com.
  const paginaDesk = await db.prepare("SELECT 1 FROM impostazioni WHERE chiave = 'migr_dominio_dilorenzogiulia'").first();
  if (!paginaDesk) {
    await db.batch([
      db.prepare("UPDATE prodotti SET pagina = 'https://dilorenzogiulia.com/creator-desk/' WHERE id = 'creator-desk' AND pagina LIKE 'https://%.ehilumen.com/creator-desk/'"),
      db.prepare("INSERT OR IGNORE INTO impostazioni (chiave, valore) VALUES ('migr_dominio_dilorenzogiulia', datetime('now'))"),
    ]);
  }
  // Allinea una volta il vecchio prezzo di riferimento al prezzo Amazon, senza sovrascrivere modifiche successive.
  const prezzoAllineato = await db.prepare("SELECT 1 FROM impostazioni WHERE chiave = 'migr_kakebo_prezzo_1690'").first();
  if (!prezzoAllineato) {
    await db.batch([
      db.prepare("UPDATE prodotti SET prezzo_cent = 1690 WHERE id = 'kakebo-2027' AND prezzo_cent = 1699"),
      db.prepare("INSERT OR IGNORE INTO impostazioni (chiave, valore) VALUES ('migr_kakebo_prezzo_1690', datetime('now'))"),
    ]);
  }
}

// Righe dell'ordine: dal carrello (nota "Carrello: 2× A, 1× B") o dal singolo prodotto.
export function righeOrdine(o) {
  if (o.note && o.note.indexOf('Carrello: ') === 0) {
    return o.note.slice(10).split(', ').map((s) => { const m = s.match(/^(\d+)× (.+)$/); return m ? { qty: Number(m[1]), nome: m[2] } : { qty: 1, nome: s }; });
  }
  return [{ qty: 1, nome: o.prodotto_nome || o.prodotto_id || 'Prodotto' }];
}
