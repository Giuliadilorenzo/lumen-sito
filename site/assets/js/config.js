/* ============================================================
   lumen · configurazione del sito
   È l'unico file da modificare per collegare pagamenti, moduli e pixel.
   Lascia una voce vuota ("") finché non hai il valore: il sito funziona lo stesso.
   ============================================================ */
window.LUMEN = {
  email: "ciao@ehilumen.com", // (contatti, sposi, collab)
  piva: "",                  // es. "IT01234567890"
  instagram: "",             // es. "https://instagram.com/lumen"
  tiktok: "",                // es. "https://tiktok.com/@lumen"

  // Link di pagamento Stripe (Stripe → Payment Links), uno per prodotto.
  // Come URL di conferma imposta: https://TUODOMINIO/grazie/?p=caso-chiuso
  stripe: {
    "caso-chiuso": "",
    "kakebo-2027": ""
  },
  // Link Amazon di riserva, mostrato come alternativa nella scheda prodotto.
  amazon: {
    "caso-chiuso": "",
    "kakebo-2027": ""
  },

  // Moduli: vanno al database del sito (Cloudflare D1) e la newsletter anche a Brevo.
  // Non serve cambiarli.
  forms: {
    newsletter: "/api/newsletter",
    matrimonio: "/api/richiesta",
    collab: "/api/richiesta",
    pubblica: "/api/richiesta"
  },

  // Meta Pixel: si attiva SOLO dopo il consenso ai cookie di marketing.
  metaPixelId: ""
};
