// Conti del check-up dei numeri (/check-up/). Unica fonte: studio.py copia questo file nella pagina
// (togliendo «export»), il server lo usa per l'email. Nessuna dipendenza e nessun accesso alla pagina.

// Ipotesi di partenza per il costo di un clic, modificabile nella pagina.
export const CK_CLIC = 0.5;
// Oltre 3 ordini ogni 100 visite l'obiettivo è difficile da chiedere al solo sito: secondo Littledata, citata da Shopify
// (shopify.com/blog/ecommerce-benchmarks, novembre 2026), la media è 1,3 e solo un negozio su cinque arriva a 2,8.
export const CK_SOGLIA = 3;
// Sotto queste quantità il tasso di conversione dipende troppo dal caso.
export const CK_VISITE = 300;
export const CK_ORDINI = 10;

export function ckNumero(v) {
  let s = String(v ?? '').replace(/[\s€]/g, '');
  // 1.250,50 e 1.250 sono migliaia all'italiana; 12.50 resta un decimale.
  if (s.includes(',')) s = s.replace(/\./g, '').replace(',', '.');
  else if (/^[1-9]\d{0,2}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, '');
  return /^\d+(\.\d+)?$/.test(s) ? Number(s) : NaN;
}

// d: { prezzo, iva (22, 10, 5, 4, 0), prodotto, spedizione, visite, ordini, ads, clic }
// Restituisce { errore: {campo, testo} } oppure tutti i risultati.
export function ckConti(d) {
  const err = (campo, testo) => ({ errore: { campo, testo } });
  const nomi = { prezzo: 'quanto paga un cliente', prodotto: 'il costo dei prodotti', spedizione: 'spedizione, imballo e commissioni', visite: 'le visite', ordini: 'gli ordini', ads: 'la spesa in pubblicità', clic: 'il costo di un clic' };
  for (const k of Object.keys(nomi)) if (!Number.isFinite(d[k]) || d[k] < 0 || d[k] > 1e8) return err(k, 'Controlla ' + nomi[k] + (k === 'prezzo' || k === 'clic' ? ': serve un numero.' : ': serve un numero, anche zero.'));
  if (![22, 10, 5, 4, 0].includes(d.iva)) return err('iva', 'Scegli l’aliquota IVA.');
  if (!d.prezzo) return err('prezzo', 'Scrivi quanto paga in media un cliente.');
  if (!d.clic) return err('clic', 'Il costo di un clic deve essere più di zero.');
  if (!Number.isInteger(d.visite) || !Number.isInteger(d.ordini)) return err(Number.isInteger(d.visite) ? 'ordini' : 'visite', 'Visite e ordini sono numeri interi.');
  if (d.ordini > d.visite) return err('ordini', 'Gli ordini sono più delle visite: ricontrolla i due numeri, e che siano dello stesso mese.');

  const netto = d.prezzo / (1 + d.iva / 100);
  // Al centesimo, come si legge a schermo.
  const margine = Math.round((netto - d.prodotto - d.spedizione) * 100) / 100;
  const r = { netto, margine, iva: d.prezzo - netto, quota: d.visite ? d.ordini / d.visite * 100 : 0, pochi: d.ordini < CK_ORDINI };
  // Una visita, in media, non può costare meno di spesa diviso tutte le visite: se supera il clic indicato, vale questa.
  const minimo = d.visite ? d.ads / d.visite : 0;
  r.clic = Math.max(d.clic, minimo); r.clicDaiDati = minimo > d.clic;
  if (margine > 0) {
    r.roas = d.prezzo / margine; r.roasNetto = netto / margine;
    r.visita = margine * r.quota / 100;
    r.serve = r.clic / margine * 100; // ordini ogni 100 visite per andare in pari
  }
  r.resta = margine * d.ordini - d.ads;
  r.esito = margine <= 0 ? 'margine' : r.serve > CK_SOGLIA && r.quota < r.serve ? 'margine' : d.visite < CK_VISITE ? 'presto' : r.quota >= r.serve ? 'campagne' : 'sito';
  return r;
}

const ckF = (n, dec) => n.toLocaleString('it-IT', { useGrouping: 'always', minimumFractionDigits: dec, maximumFractionDigits: dec });
export const ckEuro = (n) => ckF(Object.is(n, -0) ? 0 : n, 2) + ' €';
// Una cifra decimale, due se il numero è sotto 1.
export const ckCento = (n) => n.toLocaleString('it-IT', { maximumFractionDigits: n < 1 ? 2 : 1 });
export const ckRoas = (n) => ckF(Math.ceil(n * 100 - 1e-9) / 100, 2);

// Testi dell'esito, uguali a schermo e nell'email.
export function ckTesti(r) {
  const q = ckCento(r.quota), s = r.serve ? ckCento(r.serve) : '';
  const t = {
    margine: r.margine <= 0 ? {
      titolo: 'Partirei dal margine',
      perche: r.margine < 0 ? `Tolti i costi, ogni ordine è in perdita di ${ckEuro(-r.margine)} già prima della pubblicità. Più ordini porterebbero più perdita, quindi aspetterei a fare campagne.` : 'Tolti i costi, da ogni ordine non resta nulla per la pubblicità. Prima di fare campagne conviene creare un po’ di spazio.',
      passi: ['Rivedi il prezzo dei prodotti più venduti, anche di poco.', 'Prova ad aumentare il valore dell’ordine: un secondo prodotto, un set, una soglia per la spedizione gratuita.', 'Chiedi un altro preventivo per spedizione e imballo.'],
    } : {
      titolo: 'Partirei dal margine',
      perche: `Da ogni ordine restano ${ckEuro(r.margine)}. Con clic da ${ckEuro(r.clic)} servirebbero ${s} ordini ogni 100 visite solo per andare in pari: è un obiettivo che pochi negozi raggiungono.`,
      passi: ['Prova ad aumentare il valore dell’ordine: un secondo prodotto, un set, una soglia per la spedizione gratuita.', 'Guarda quali prodotti lasciano di più e parti da quelli, invece che da tutto il catalogo.', 'Se i clienti tornano, calcola quanto lasciano in un anno: potresti avere più spazio di quello che si vede qui.'],
    },
    presto: {
      titolo: 'È presto per dirlo',
      perche: `Il margine c’è, ${ckEuro(r.margine)} a ordine, ma con meno di ${CK_VISITE} visite al mese il numero di ordini dipende molto dal caso. Raccoglierei qualche visita in più prima di decidere.`,
      passi: ['Rifai il conto sommando gli ultimi due o tre mesi, sia per le visite sia per gli ordini.', 'Nel frattempo fai un acquisto di prova dal telefono e segna dove ti fermi.', `Se fai un test a pagamento, segui un solo numero: il costo per ordine, che deve restare sotto ${ckEuro(r.margine)}.`],
    },
    sito: {
      titolo: 'Partirei dal sito',
      perche: `Oggi ${r.quota ? `ordinano ${q} persone ogni 100 visite` : 'le visite non diventano ancora ordini'}. Con clic da ${ckEuro(r.clic)} ne servono almeno ${s} per andare in pari, e il tuo margine permette di arrivarci. Prima di pagare altre visite, farei rendere meglio quelle che hai già.`,
      passi: ['Apri la pagina del prodotto più visto dal telefono: prezzo, spedizione e tempi si leggono senza cercare?', 'Guarda in quale passaggio se ne vanno: pagina prodotto, carrello o pagamento.', 'Cambia una cosa alla volta e segnati la data, così capisci cosa ha funzionato.'],
    },
    campagne: {
      titolo: 'Partirei dalle campagne',
      perche: `Oggi ordinano ${q} persone ogni 100 visite e con clic da ${ckEuro(r.clic)} ne bastano ${s} per andare in pari. Ogni visita ti può costare fino a ${ckEuro(r.visita || 0)}: c’è spazio per provare a portarne altre.`,
      passi: [`Parti con un budget piccolo e un solo obiettivo: un costo per ordine sotto ${ckEuro(r.margine)}.`, 'Controlla prima che gli ordini vengano registrati bene, altrimenti i numeri degli annunci non sono affidabili.', 'Chi arriva da un annuncio spesso compra meno di chi ti conosce già: aumenta la spesa un po’ alla volta.'],
    },
  }[r.esito];
  const note = [];
  if (r.pochi && (r.esito === 'sito' || r.esito === 'campagne')) note.push('Gli ordini sono meno di 10: bastano due o tre ordini in più per cambiare il risultato. Prendilo come un indizio.');
  if (r.esito === 'campagne' && r.visita < r.clic * 1.3) note.push(`Lo spazio però è poco: una visita ti può costare al massimo ${ckEuro(r.visita)} e un clic ne costa ${ckEuro(r.clic)}. Parti con una cifra piccola e intanto prova a migliorare il sito.`);
  if (r.clicDaiDati) note.push(`Dai tuoi dati ogni visita costa in media almeno ${ckEuro(r.clic)}, quindi ho usato questa cifra al posto del costo per clic indicato.`);
  return { ...t, note };
}
