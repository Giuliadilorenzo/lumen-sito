/* ============================================================
   lumen · configurazione del sito
   È l'unico file da modificare per collegare pagamenti, moduli e pixel.
   Lascia una voce vuota ("") finché non hai il valore: il sito funziona lo stesso.
   ============================================================ */
window.LUMEN = {
  email: "ciao@ehilumen.com", // (contatti, sposi, collab)
  piva: "04611870983",        // Partita IVA Lumen
  instagram: "https://www.instagram.com/ehilumen/",           // es. "https://instagram.com/lumen"
  facebook: "https://www.facebook.com/profile.php?id=61597402634166",
  tiktok: "",                // es. "https://tiktok.com/@lumen"

  // Link di pagamento Stripe (Stripe → Payment Links), uno per prodotto.
  // Come URL di conferma imposta: https://TUODOMINIO/grazie/?p=caso-chiuso
  stripe: {
    "caso-chiuso": "",
    "kakebo-2027": ""
  },
  // Link Amazon: finché il carrello è spento (checkout: false) tutti i pulsanti "Acquista" portano qui.
  amazon: {
    "caso-chiuso": "https://www.amazon.it/dp/B0HW9FXXVY",
    "kakebo-2027": "https://www.amazon.it/dp/B0HWFBJ1S6",
    // Nuove uscite: incolla il link quando il libro risulta Online su KDP. Finché è vuoto il pulsante dice "Su Amazon a breve".
    "lato-a-lato-b": "https://www.amazon.it/dp/B0HX64Z2GK",
    "uno-due-tre-corea": "https://amzn.eu/d/03oh1Nly",
    "visualizzato-2347": "https://www.amazon.it/dp/B0HY3JRMVG",
    "venerdi-1759": "https://www.amazon.it/dp/B0HY3DQY4V",
    "vostro-onore": ""
  },
  // Tag Amazon Attribution (Amazon Ads → Misurazione → Amazon Attribution), usati dalla landing delle ads.
  // Incolla qui l'URL completo del tag. Se è vuoto la landing usa il link Amazon normale.
  amazonAds: {
    "kakebo-2027": ""
  },

  // Moduli: vanno al database del sito (Cloudflare D1) e la newsletter anche a Brevo.
  // Non serve cambiarli.
  forms: {
    newsletter: "/api/newsletter",
    matrimonio: "/api/richiesta",
    collab: "/api/richiesta",
    pubblica: "/api/richiesta",
    autori: "/api/richiesta",
    studio: "/api/richiesta",
    ambassador: "/api/richiesta",
    illustratori: "/api/richiesta"
  },

  // Carrello: resta false finché le vendite dirette non sono pronte e autorizzate.
  // Per vederlo in anteprima prima: apri il sito con ?anteprima=carrello
  checkout: false,
  // Soglia della spedizione gratuita mostrata nel carrello (null = non mostrarla)
  spedizioneGratisDa: null,
  // Popup di benvenuto: regala gli sfondi per il telefono in cambio dell’email. attivo: true per accenderlo.
  // Per vederlo in anteprima: ?anteprima=popup
  benvenuto: { attivo: true, dopoSecondi: 15 },

  // Meta Pixel: si attiva SOLO dopo il consenso ai cookie di marketing.
  metaPixelId: "1525568139508109",
  // Google Analytics 4 (ID misurazione G-...): anche questo si attiva SOLO dopo il consenso ai cookie.
  ga4Id: "G-2HTN9S6VWX"
};
