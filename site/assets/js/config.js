/* ============================================================
   lumen · configurazione del sito
   È l'unico file da modificare per collegare pagamenti, moduli e pixel.
   Lascia una voce vuota ("") finché non hai il valore: il sito funziona lo stesso.
   ============================================================ */
window.LUMEN = {
  email: "",                 // es. "ciao@lumen.it" (contatti, sposi, collab)
  piva: "",                  // es. "IT01234567890"
  instagram: "",             // es. "https://instagram.com/lumen"
  tiktok: "",                // es. "https://tiktok.com/@lumen"

  // Link di pagamento Stripe (Stripe → Payment Links), uno per prodotto.
  // Come URL di conferma imposta: https://TUODOMINIO/grazie/?p=caso-chiuso
  stripe: {
    "caso-chiuso": ""
  },
  // Link Amazon di riserva, mostrato come alternativa nella scheda prodotto.
  amazon: {
    "caso-chiuso": ""
  },

  // Moduli: indirizzo a cui inviare i dati (es. Formspree, Brevo, Basin).
  // Se vuoto, il modulo apre l'app email con il messaggio già scritto.
  forms: {
    newsletter: "",
    matrimonio: "",
    collab: ""
  },

  // Meta Pixel: si attiva SOLO dopo il consenso ai cookie di marketing.
  metaPixelId: ""
};
