// Testi delle email di Lumen inviate dal codice. Oggetto e HTML insieme, così restano allineati.
import { mail } from './mail.js';
import { esc } from './util.js';
const root = 'https://ehilumen.com';
const RISORSA = 'Ricevi questa mail perché hai scaricato una risorsa gratuita su ehilumen.com. Puoi disiscriverti dal link nelle nostre newsletter.';
const ORDINE = 'Ricevi questa mail perché hai fatto un ordine su ehilumen.com.';
// Deve corrispondere alla descrizione dell'addebito impostata su Stripe (Impostazioni > Dati pubblici).
const ADDEBITO = 'Sull’estratto conto troverai Giulia Di Lorenzo.';
const ciao = (nome) => (nome ? `Ciao ${esc(nome)},` : 'Ciao,');

export const mailSfondi = (file) => ({
  subject: 'I tuoi sfondi sono qui',
  html: mail({
    anteprima: 'Sei sfondi per il telefono, da scaricare.', foto: ['l-sfondi.jpg', 'Tre degli sfondi di Lumen per il telefono'],
    titolo: 'scegline uno.', testo: 'Sono sei sfondi per il telefono. Scarica la cartella, scegli il tuo e impostalo.',
    cta: 'Scarica gli sfondi', link: file, piede: RISORSA,
  }),
});

export const mailPdfKakebo = (file) => ({
  subject: 'Il tuo mese di kakebo è qui',
  html: mail({
    anteprima: 'Dieci pagine da stampare, due minuti la sera.', foto: ['l-pdf.jpg', 'Copertina e pagina della settimana di Un mese di kakebo'],
    titolo: 'un mese di kakebo.', passi: ['Stampa le 10 pagine, anche in bianco e nero.', 'Scrivi quanto entra e quanto vuoi mettere da parte.', 'Ogni sera segna cosa hai speso. Bastano due minuti.'],
    cta: 'Scarica il PDF', link: file, piede: RISORSA,
  }),
});

export const mailOrdine = (nome, prodotto, pagato = true) => ({
  subject: 'Abbiamo ricevuto il tuo ordine',
  html: mail({
    anteprima: 'Lo stiamo preparando.', titolo: 'ordine ricevuto.',
    testo: [ciao(nome), `grazie per il tuo ordine${prodotto ? ` di <b>${esc(prodotto)}</b>` : ''}. Lo stiamo preparando: ti scriviamo appena parte.`],
    nota: `${pagato ? ADDEBITO + ' ' : ''}Per qualsiasi domanda rispondi a questa mail.`, piede: ORDINE,
  }),
});

export const mailSpedito = (nome, prodotto, tracking) => ({
  subject: 'Il tuo ordine è partito',
  html: mail({
    anteprima: 'È in viaggio verso di te.', titolo: 'è partito.',
    testo: [ciao(nome), `il tuo ordine${prodotto ? ` di <b>${esc(prodotto)}</b>` : ''} è in viaggio.`, tracking ? `Codice per seguirlo: <b>${esc(tracking)}</b>` : ''],
    nota: 'Quando arriva, se ti va, fai una foto e taggaci con #ehilumen.', piede: ORDINE,
  }),
});

// indirizzo: righe già passate da esc()
export const mailFoglio = (nome, totale, indirizzo, condizioni) => ({
  subject: 'Il tuo foglio Vita vera è confermato',
  html: mail({
    anteprima: 'Lo spediamo entro 1 giorno lavorativo.', titolo: 'Vita vera è tuo.',
    testo: [ciao(nome), `il pagamento di ${totale} è confermato. Spediamo il foglio adesivi entro 1 giorno lavorativo a:`, `${esc(nome)}<br>${indirizzo}`,
      'Viaggia in busta con Posta Ordinaria, senza codice di tracciamento. Di solito arriva in circa 5 giorni lavorativi.'],
    nota: `${ADDEBITO}<br><br>L’indirizzo è da correggere? Rispondi a questa mail. Hai 14 giorni dalla consegna per ripensarci: trovi tutto nelle <a href="${condizioni}" style="color:#6B665E;">condizioni di vendita</a>.`, piede: ORDINE,
  }),
});

export const mailInDue = (nome, link) => ({
  subject: 'Il vostro Kakebo in due è pronto',
  html: mail({
    anteprima: 'Crea la tua copia e condividila.', titolo: 'ora tocca a voi due.',
    testo: [ciao(nome), 'il pagamento è confermato. Ecco il vostro foglio.'],
    passi: ['Apri il link con il tuo account Google e premi “Crea una copia”.', 'Nella pagina “Inizia qui” scrivi i vostri nomi e l’anno.', 'Premi Condividi e aggiungi l’altra persona come Editor. Basta una copia per tutti e due.'],
    cta: 'Crea la tua copia', link,
    nota: `${ADDEBITO}<br><br>Conserva questa mail: il link serve anche per fare una copia nuova l’anno prossimo. È personale, non inoltrarlo. Se qualcosa non torna, rispondi qui.<br><br>Confermiamo la tua richiesta di ricevere subito il contenuto digitale e la tua accettazione della perdita del diritto di recesso con l’inizio della fornitura. Resta ferma la garanzia legale di conformità. Venditore e condizioni complete: <a href="${root}/prodotti/kakebo-in-due/condizioni/" style="color:#6B665E;">condizioni di vendita</a>.`,
    piede: ORDINE,
  }),
});
