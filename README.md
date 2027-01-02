# lumen · sito

Sito statico di **lumen** (cose di carta, fatte a più mani). Nessun server, nessun database: pagine HTML pronte in `site/`, pubblicate con **Cloudflare Pages**. I pagamenti passano da **Stripe Payment Links**.

## Com'è fatto

```
site/                 ← la cartella pubblicata (è il sito)
  index.html          home
  prodotti/caso-chiuso/   scheda prodotto con pulsante Acquista
  linee/giochi|agende|adesivi/
  matrimonio/         linea sposi + modulo richiesta catalogo
  collab/             pagina per artisti + modulo
  chi-siamo/  grazie/  404.html
  termini-di-vendita/  spedizioni-e-resi/  privacy/  cookie/   ← BOZZE da completare
  assets/js/config.js ← L'UNICO FILE DA MODIFICARE per collegare tutto
  assets/img/         foto (vedi sotto)
build.py              rigenera le pagine se cambi testi o prodotti
```

## 1. Pubblicare su Cloudflare Pages (una volta sola)

1. Cloudflare → **Workers & Pages** → **Create** → **Pages** → **Connect to Git** → scegli `lumen-sito`.
2. Impostazioni di build:
   - Framework preset: **None**
   - Build command: *(vuoto)*
   - Build output directory: **`site`**
3. **Save and Deploy**. Da quel momento ogni modifica caricata su GitHub va online da sola.
4. Dominio: in Pages → **Custom domains** → aggiungi il dominio (se è già su Cloudflare si collega in automatico).
5. Poi sostituisci `https://www.DOMINIO.it` in `build.py` con il dominio vero e rilancia `python3 build.py`.

## 2. Collegare i pagamenti (Stripe)

1. Stripe → **Payment Links** → crea un link per *Caso Chiuso* a 13,99 €.
2. Attiva la **raccolta dell'indirizzo di spedizione** (Italia e paesi che servi).
3. In *Dopo il pagamento* scegli **Non mostrare la pagina di conferma → reindirizza** a `https://TUODOMINIO/grazie/?p=caso-chiuso`.
4. Incolla il link in `config.js` → `stripe["caso-chiuso"]`.

Finché il link è vuoto il pulsante mostra «Disponibile a breve».

**Evasione ordine:** a ogni vendita Stripe ti manda un'email. Ordina la copia autore da KDP con l'indirizzo del cliente, oppure spedisci dalla tua scorta.

## 3. Moduli e newsletter

Ogni modulo salva nel backoffice (tabelle `richieste` o `iscritti`) e poi iscrive alla sua lista Brevo. Le liste delle richieste sono in `functions/_lib/util.js`, quelle d’attesa in `functions/_lib/iscrizioni.js`, quelle delle risorse in `functions/api/newsletter.js`.

## 4. Meta Pixel

Metti l'ID in `config.js` → `metaPixelId`. Si carica **solo dopo il consenso** al banner cookie. Eventi tracciati: `PageView`, `ViewContent` (scheda prodotto), `InitiateCheckout` (clic su Acquista), `Purchase` (pagina grazie), `Lead` (moduli sposi e collab), `CompleteRegistration` (newsletter).

## 5. Foto

Ogni riquadro colorato è un segnaposto: basta caricare in `site/assets/img/` un file con il nome giusto e la foto compare da sola.

| File | Dove appare |
|---|---|
| `ugc-1.jpg` … `ugc-4.jpg` (verticali 9:16) | card in apertura della home |
| `voi-1.jpg` … `voi-5.jpg` (4:5) | sezione "visti da voi" |
| `linea-matrimonio.jpg`, `linea-agende.jpg`, `linea-adesivi.jpg` (quadrate) | card delle linee |
| `matrimonio-1.jpg` … `matrimonio-4.jpg` | pagina e sezione matrimonio |
| `caso-chiuso-interno-1.jpg`, `caso-chiuso-mano.jpg` (quadrate) | scheda prodotto |

Consiglio: JPG larghi 1200 px al massimo, sotto i 300 KB.

## 6. Prima di andare online

- [ ] Completare e far verificare **termini di vendita, privacy, cookie, spedizioni e resi** (le parti `[tra parentesi]`).
- [ ] Inserire email, P.IVA e social in `config.js`.
- [ ] Indicare i tempi di consegna reali nella scheda prodotto (`build.py`, sezione PRODOTTO).
- [ ] Verificare con la commercialista l'inquadramento per la vendita online.
- [ ] Aggiornare la copertina di Caso Chiuso con il nuovo logo lumen.

## Modificare testi e prodotti

I testi stanno in `build.py`. Dopo una modifica:

```
python3 build.py
```

e carica le modifiche su GitHub.

## Backoffice e database

- **Database:** Cloudflare D1 `lumen-db`, collegato al progetto Pages con il nome **`DB`**. Struttura in `db/schema.sql` (prodotti, ordini, richieste, iscritti).
- **API** (cartella `functions/`):
  - `POST /api/newsletter` iscrive al database e alla lista Brevo
  - Anche se Brevo non è raggiungibile, i moduli salvano localmente i dati; il backoffice mostra lo stato e permette di riprovare la sincronizzazione senza inventare consensi.
  - `POST /api/richiesta` salva ogni richiesta nel database, la sincronizza con la lista CRM Brevo dedicata (7 matrimonio, 8 pubblicazione, 9 servizi autori, 10 collaborazioni) e aggiunge alla lista Newsletter lumen (#3) solo chi sceglie il consenso marketing facoltativo; conserva testo e data del consenso nei dati della richiesta.
  - `POST /api/stripe-webhook` salva gli ordini pagati (evento `checkout.session.completed`)
  - `/api/admin/*` dati del backoffice, solo per utenti autorizzati
- **Backoffice:** due viste separate sullo stesso database, `/admin/` (solo Lumen) e `/admin/marketing/` (contatti Studio, Creator Desk, calcolatore). Cosa va dove è deciso in `functions/_lib/ambito.js`.
- **Backoffice:** `/admin/`, protetto da **Cloudflare Access** (entri con la tua email e un codice). Le API admin verificano anche il token di Access.

### Variabili e segreti (Pages → lumen-sito → Impostazioni → Variabili e segreti)

| Nome | Cosa | Tipo |
|---|---|---|
| `ACCESS_TEAM_DOMAIN` | es. `nometeam.cloudflareaccess.com` | testo |
| `ACCESS_AUD` | Application Audience (AUD) dell'app Access | testo |
| `BREVO_API_KEY` | chiave API Brevo | **segreto** |
| `BREVO_LIST_ID` | configurazione storica; lista Newsletter lumen verificata: #3 | testo |
| `BREVO_SENDER` | email mittente verificata su Brevo | testo |
| `NOTIFICHE_EMAIL` | dove ricevere gli avvisi di ordini e richieste | testo |
| `STRIPE_WEBHOOK_SECRET` | `whsec_...` del webhook Stripe | **segreto** |

Dopo aver cambiato le variabili serve un nuovo deploy (basta un push o "Retry deployment").

### Webhook Stripe
Stripe → Sviluppatori → Webhook → aggiungi endpoint `https://TUODOMINIO/api/stripe-webhook`, eventi `checkout.session.completed` e `checkout.session.async_payment_succeeded`. Copia il segreto `whsec_...` in `STRIPE_WEBHOOK_SECRET`. Nel backoffice, scheda Prodotti, inserisci l'ID del Payment Link (`plink_...`) per collegare gli ordini al prodotto.

## Dominio

- Dominio principale: **https://ehilumen.com** (registrato su Cloudflare, stesso account).
- `www.ehilumen.com` e `lumen-sito.pages.dev` fanno redirect 301 al dominio principale (`functions/_middleware.js`).
- Sito Marketing (Giulia Di Lorenzo): **https://www.dilorenzogiulia.com**. I vecchi `marketing.ehilumen.com` e `studio.ehilumen.com` devono restare collegati al progetto Pages: rimandano le pagine al nuovo indirizzo e tengono vivi link personali, immagini delle email e caratteri.
- Backoffice: https://ehilumen.com/admin, protetto da Cloudflare Access (app "Lumen backoffice", team `long-hill-633f`).

## Link di pagamento dei servizi (sito Marketing)
Back office marketing → **Pagamenti**: si crea un link personale `www.dilorenzogiulia.com/paga/…`, il cliente paga con Stripe Checkout e il webhook segna l'incasso, sposta il contatto in «Cliente» e invia le email. Usa `STRIPE_SECRET_KEY` e `STRIPE_WEBHOOK_SECRET` già impostate (permesso Checkout Sessions in scrittura). Servizi e prezzi fissi stanno in `functions/_lib/servizi.js`. Gli stessi prezzi alimentano le pagine del sito (`studio.py` li legge da lì).

Acquisto diretto: i servizi con `diretto: true` si comprano da `/consulenza/` e `/ottimizzazione-shopify/#formule` tramite `/api/acquista`; con `cent: null` il pulsante resta spento. La riga e il contatto nascono solo a pagamento confermato. Dopo il pagamento il cliente risponde alle domande su `/paga/…`. Variabile facoltativa `AGENDA_CONSULENZA`: link alla pagina di prenotazione di Google Calendar; se manca, si chiedono tre orari.

## Carrello e pagamenti (Stripe Checkout)

Il carrello vive nel browser; al pagamento `functions/api/checkout.js` ricalcola tutto dai prezzi del database
(Backoffice → Prodotti: solo i prodotti con stato «attivo» sono acquistabili).

| Variabile (Cloudflare → lumen-sito → Variabili e segreti) | Cosa | Tipo |
|---|---|---|
| `STRIPE_SECRET_KEY` | chiave Stripe live, preferibilmente con permessi limitati | segreto |
| `DIRECT_CHECKOUT_ENABLED` | `true` solo quando vendite, scorte e spedizioni sono pronte; altrimenti il checkout server resta disabilitato | testo |
| `STRIPE_WEBHOOK_SECRET` | firma del webhook `checkout.session.completed` | segreto |
| `SPEDIZIONE_CENT` | costo spedizione in centesimi (es. `490`); se manca, nessun costo | testo |
| `SPEDIZIONE_GRATIS_DA_CENT` | soglia spedizione gratuita (es. `3900`) | testo |
| `CODICE_BENVENUTO` | codice promozionale creato in Stripe (es. `BENVENUTO10`), inviato da chi si iscrive dal popup | testo |

Solo al lancio delle vendite dirette, imposta anche `DIRECT_CHECKOUT_ENABLED=true` su Cloudflare e poi in `site/assets/js/config.js`: `checkout: true` (mostra il carrello), `spedizioneGratisDa: 39` (barra nel carrello),
`benvenuto.attivo: true` (popup). Anteprime senza attivare nulla: `?anteprima=carrello`, `?anteprima=popup`.

## Recensioni e foto dei clienti

In `pagine.py`: liste `RECENSIONI` e `UGC`. Finché sono vuote le sezioni non compaiono. Hashtag: `#ehilumen`.

## Marchio e versioni del sito

- **Marchio v2** (ramo `v2`): logo, bollino smerlato e simbolo presi dallo studio `marchio-lumen-v1`. I file originali sono in `site/assets/brand/`.
  Palette: cobalto `#2B4BF2`, nero `#141414`, crema `#FFF8F2`, lime `#D6F27E`, rosa `#F7A8C8`. Le regole CSS nuove sono raccolte in fondo a `style.css` («Marchio v2»).
  In `build.py`: `wordmark()` disegna il logo, `bollino()` il bollino smerlato.
- **Versione 1** (ramo `v1`): copia ferma del sito com'era online prima del marchio v2.
- Anteprima della v2 senza toccare il sito online: Cloudflare Pages → lumen-sito → Deployments, alla voce del ramo `v2` (indirizzo tipo `v2.lumen-sito.pages.dev`).
- Per mettere online la v2: su GitHub apri una pull request da `v2` a `main` e uniscila. Per tornare indietro: pull request da `v1` a `main` (oppure "Revert" della pull request).
- **Versione 3** (ramo `v3`): marchio spinto al massimo. Hero cobalto con adesivi trascinabili, nastri incrociati, foglio adesivi interattivo, bottoni "pop", inclinazione 3D, stelline al clic, comparsa allo scroll, grana della carta. Le interazioni stanno in `site/assets/js/v3.js` (se non si carica, il sito funziona uguale). Anteprima: `v3.lumen-sito.pages.dev`.
