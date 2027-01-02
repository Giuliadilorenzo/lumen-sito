// Due back office sullo stesso database: Lumen (/admin/) e Marketing (/admin/marketing/).
// Ogni vista chiede solo i suoi dati con ?ambito=marketing; senza parametro vale «lumen».
import { listeDaRiprovare } from './iscrizioni.js';
import { BREVO_STUDIO_EMAIL_LIST, BREVO_CHECKUP_LIST } from './util.js';

// Prodotti e liste Brevo del marketing: tutto il resto è di Lumen.
const PRODOTTI_MARKETING = ['creator-desk', 'servizi'];
const LISTE_MARKETING = [13, BREVO_STUDIO_EMAIL_LIST, BREVO_CHECKUP_LIST]; // Calcolatore Reel, Email · Lumen Studio, Email · Check-up attività

export const ambitoDi = (request) => (new URL(request.url).searchParams.get('ambito') === 'marketing' ? 'marketing' : 'lumen');

// Condizione SQL sul prodotto: colonna è un nome fisso del codice, mai un dato ricevuto.
export const soloAmbito = (ambito, colonna) =>
  `COALESCE(${colonna}, '') ${ambito === 'marketing' ? 'IN' : 'NOT IN'} (${PRODOTTI_MARKETING.map((p) => `'${p}'`).join(', ')})`;

// Liste dell'iscritto che appartengono all'ambito. Una persona può stare in entrambi i back office.
export const listeAmbito = (ambito, iscritto) =>
  listeDaRiprovare(iscritto).filter((n) => LISTE_MARKETING.includes(n) === (ambito === 'marketing'));
