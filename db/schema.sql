-- lumen · struttura del database (Cloudflare D1)
CREATE TABLE IF NOT EXISTS prodotti (
  id TEXT PRIMARY KEY,                 -- es. 'caso-chiuso'
  nome TEXT NOT NULL,
  linea TEXT NOT NULL,                 -- giochi, matrimonio, agende, adesivi
  prezzo_cent INTEGER NOT NULL,        -- 1399 = 13,99 €
  descrizione TEXT,
  foto TEXT,                           -- percorso immagine
  stato TEXT NOT NULL DEFAULT 'attivo',-- attivo, in_arrivo, nascosto
  stripe_link TEXT,                    -- URL del Payment Link
  stripe_link_id TEXT,                 -- id plink_... per riconoscere gli ordini
  creato_il TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS ordini (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  stripe_session TEXT UNIQUE,
  prodotto_id TEXT REFERENCES prodotti(id),
  importo_cent INTEGER,
  valuta TEXT DEFAULT 'eur',
  cliente_nome TEXT,
  cliente_email TEXT,
  telefono TEXT,
  indirizzo TEXT,                      -- JSON con l'indirizzo di spedizione
  stato TEXT NOT NULL DEFAULT 'ricevuto', -- ricevuto, in_lavorazione, spedito, consegnato, annullato, rimborsato
  tracking TEXT,
  note TEXT,
  creato_il TEXT NOT NULL DEFAULT (datetime('now')),
  aggiornato_il TEXT
);
CREATE INDEX IF NOT EXISTS idx_ordini_stato ON ordini(stato);

CREATE TABLE IF NOT EXISTS richieste (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  tipo TEXT NOT NULL,                  -- matrimonio, collab
  nome TEXT,
  email TEXT,
  dati TEXT,                           -- JSON con tutti i campi del modulo
  stato TEXT NOT NULL DEFAULT 'nuova', -- nuova, in_corso, chiusa
  creato_il TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS iscritti (
  email TEXT PRIMARY KEY,
  fonte TEXT,                          -- pagina da cui si è iscritto
  brevo_ok INTEGER DEFAULT 0,
  newsletter INTEGER NOT NULL DEFAULT 1, -- 0 = solo avviso o challenge
  liste TEXT,                          -- ID delle liste Brevo, separati da virgola
  creato_il TEXT NOT NULL DEFAULT (datetime('now'))
);

INSERT OR IGNORE INTO prodotti (id, nome, linea, prezzo_cent, descrizione, foto, stato)
VALUES ('caso-chiuso', 'Caso Chiuso', 'giochi', 1399, '200 enigmi gialli per allenare la mente', '/assets/img/caso-chiuso-copertina.jpg', 'attivo');
INSERT OR IGNORE INTO prodotti (id, nome, linea, prezzo_cent, descrizione, foto, stato)
VALUES ('kakebo-2027', 'Kakebo 2027', 'agende', 1690, 'Il quaderno dei conti di casa', '/assets/img/kakebo-copertina.jpg', 'in_arrivo');
