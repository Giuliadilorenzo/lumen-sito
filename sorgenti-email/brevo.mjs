// Email caricate su Brevo (automazioni #1 e #2). Dopo una modifica: node sorgenti-email/genera.mjs, poi aggiornare Brevo.
import { mail } from '../functions/_lib/mail.js';
const root = 'https://ehilumen.com';
const amazon = 'https://www.amazon.it/dp/B0HWFBJ1S6';
const utm = (c) => `?utm_source=brevo&amp;utm_medium=email&amp;utm_campaign=${c}`;
const piede = 'Ricevi questa mail perché hai lasciato la tua email su ehilumen.com.';
const m = (o) => mail({ piede, disiscrizione: true, ...o });
export default [
  { id: 2, chiave: 'benvenuto-1', quando: 'Benvenuto, dopo 1 giorno', oggetto: 'Piacere, Lumen', html: m({
    anteprima: 'Cose di carta per la vita di tutti i giorni.', foto: ['l-benvenuto.jpg', 'Una persona sdraiata a faccia in giù su un divano rosso'],
    titolo: 'piacere, Lumen.', testo: ['Facciamo cose di carta per la vita di tutti i giorni: agende, quaderni, libri di enigmi.', 'Nei prossimi giorni ti raccontiamo il kakebo, in tre mail corte. Poi ti scriviamo solo quando c’è una novità.'],
    cta: 'Guarda cosa facciamo', link: root + '/shop/' + utm('benvenuto-1'), nota: 'Quale sfondo hai messo? Rispondi a questa mail e diccelo.' }) },
  { id: 3, chiave: 'benvenuto-2', quando: 'Benvenuto, dopo 3 giorni', oggetto: 'Due minuti la sera, una penna', html: m({
    anteprima: 'Così capisci dove vanno i soldi.', foto: ['l-metodo.jpg', 'Il Kakebo 2027 aperto sul piano del mese'],
    titolo: 'due minuti la sera.', testo: 'Il kakebo è il quaderno dei conti giapponese. Funziona dal 1904, così:',
    passi: ['A inizio mese scrivi quanto entra e quanto vuoi mettere da parte.', 'Ogni sera segna cosa hai speso.', 'La domenica fai le somme.'],
    cta: 'Leggi come si fa', link: root + '/blog/cos-e-il-kakebo/' + utm('benvenuto-2') }) },
  { id: 4, chiave: 'benvenuto-3', quando: 'Benvenuto, dopo 6 giorni', oggetto: 'Kakebo 2027, per sapere dove vanno i soldi', html: m({
    anteprima: '12 mesi, 196 pagine a colori, 17,90 €.', foto: ['l-kakebo.jpg', 'Il Kakebo 2027 con una scala appoggiata alla copertina'],
    titolo: 'dove sono finiti i soldi?', testo: ['Nel Kakebo 2027 lo scrivi, e a fine mese lo sai.', '12 mesi, settimana per settimana, in 196 pagine a colori. Costa 17,90 €.', 'Cominci a febbraio? Va benissimo.'],
    cta: 'Acquista su Amazon', link: amazon }) },
  { id: 5, chiave: 'benvenuto-4', quando: 'Benvenuto, dopo 10 giorni', oggetto: 'Quattro domande per chiudere il mese', html: m({
    anteprima: 'Bastano cinque minuti e un foglio.', foto: ['l-domande.jpg', 'Una persona a letto con il cuscino sul viso'],
    titolo: 'quattro domande, poi dormi.', passi: ['Quanti soldi avevo?', 'Quanti ne volevo mettere da parte?', 'Quanti ne ho spesi?', 'Cosa cambio il mese prossimo?'],
    dopo: 'Nel Kakebo 2027 le trovi alla fine di ogni mese, con lo spazio per rispondere.', cta: 'Scopri il Kakebo 2027', link: root + '/kakebo-2027/' + utm('benvenuto-4') }) },
  { id: 1, chiave: 'kakebo-25-giorni', quando: 'Dopo il PDF Kakebo, 25 giorni', oggetto: 'Com’è andato il tuo mese di kakebo?', html: m({
    anteprima: 'Se ti è servito, continua per tutto il 2027.', foto: ['l-mese.jpg', 'Il Kakebo 2027'],
    titolo: 'e il mese prossimo?', testo: ['Hai provato il kakebo per un mese. Se ti è servito, il Kakebo 2027 ha le pagine per tutto l’anno.', '12 mesi, 196 pagine a colori, 17,90 €.'],
    cta: 'Acquista su Amazon', link: amazon, nota: 'Ce l’hai già? Racconta come ti trovi in una recensione su Amazon.' }) },
];
