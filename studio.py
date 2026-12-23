# Lumen Studio: sito separato su studio.ehilumen.com.
# Le pagine vengono scritte in site/studio/; functions/_middleware.js serve quella cartella
# quando la visita arriva da studio.ehilumen.com (stesso progetto Cloudflare, stessi moduli).
STUDIO_DOMAIN = "https://studio.ehilumen.com"

STUDIO_PAGES = []

def studio_page(path, title, desc, body, extra=""):
    STUDIO_PAGES.append(path)
    html = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{STUDIO_DOMAIN}{path}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta name="theme-color" content="#FBF1E6">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/Gabarito.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/BigShoulders.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v={ver("assets/css/style.css")}">
{extra}</head>
<body data-page="studio" class="studio">
<header class="wrap top st-top">
<a class="logo st-logo" href="/" aria-label="Lumen Studio, home">{wordmark(label=False)}<i class="st-tg" aria-hidden="true"></i><span>studio</span></a>
<nav class="st-nav" aria-label="Menu principale"><a href="/#ads">Campagne</a><a href="/#siti">Siti e landing</a><a href="/#email">Email marketing</a><a href="/creator-desk/">Creator Desk</a><a class="btn btn-ink" href="/#contatto">Contattaci</a></nav>
</header>
<main id="contenuto">
{body}
</main>
<footer class="foot">
<div class="wrap cols">
<div class="stack" style="gap:12px"><a class="logo logo-foot st-logo" href="/" aria-label="Lumen Studio, home">{wordmark("#F7A8C8", label=False)}<i class="st-tg" aria-hidden="true"></i><span>studio</span></a><p style="margin:0">Campagne, siti ed email marketing per attività.</p></div>
<div><h4>Servizi</h4><ul><li><a href="/#ads">Campagne pubblicitarie</a></li><li><a href="/#siti">Siti e landing page</a></li><li><a href="/#email">Email marketing e automazioni</a></li><li><a href="/creator-desk/">Creator Desk</a></li></ul></div>
<div><h4>Studio</h4><ul><li><a href="/#contatto">Contatti</a></li><li><a data-email href="#">Email</a></li><li><a href="https://ehilumen.com/">Lumen, agende e libri</a></li></ul></div>
<div><h4>Aiuto</h4><ul><li><a href="/creator-desk/condizioni/">Condizioni di vendita</a></li><li><a href="https://ehilumen.com/privacy/">Privacy</a></li><li><a href="https://ehilumen.com/cookie/">Cookie</a></li><li><a href="#" data-open-cookie>Preferenze cookie</a></li></ul></div>
</div>
<div class="wrap legal"><span>© {datetime.date.today().year} Lumen Studio · <span data-piva>P.IVA 04611870983</span></span></div>
</footer>
<div class="cookie" role="dialog" aria-label="Preferenze cookie">
<p style="margin:0">Usiamo cookie tecnici per far funzionare il sito e, solo con il tuo consenso, cookie di statistica (Google Analytics) e di marketing (Meta) per capire come usi il sito e misurare le nostre campagne. <a href="https://ehilumen.com/cookie/">Dettagli</a></p>
<div class="acts"><button class="btn btn-lime" data-consent="si" type="button">Accetta</button><button class="btn btn-line" style="color:#FFF8F2;border-color:#FFF8F2" data-consent="no" type="button">Solo necessari</button></div>
</div>
<script src="/assets/js/config.js?v={ver("assets/js/config.js")}"></script>
<script src="/assets/js/main.js?v={ver("assets/js/main.js")}"></script>
</body>
</html>'''
    out = os.path.join(ROOT, "studio", path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)

# I tre servizi: (id, sigla gigante, classe colore, titolo, frase, cosa facciamo, adatto se, voce del modulo, oggetto illustrato)
st_serv = [
    ("ads", "ADS", "sv-blu", "Campagne pubblicitarie", "Annunci su Meta, Google, TikTok, Amazon, Pinterest e LinkedIn che portano richieste e vendite, non solo visualizzazioni.",
     ["Scelta delle piattaforme giuste per la tua attività", "Strategia, pubblico e messaggi da testare", "Grafiche e testi degli annunci", "Pixel e conversioni impostati e verificati", "Ottimizzazione continua e report mensile"],
     "hai un’offerta che funziona e vuoi farla vedere a più persone.", "Campagne pubblicitarie",
     '<div class="sv-ui"><div class="st-card">Messaggio A<span class="st-bar"><i style="width:82%"></i></span></div><div class="st-card st-in">Messaggio B<span class="st-bar"><i style="width:34%"></i></span></div></div>'),
    ("siti", "SITI", "sv-lime", "Siti e landing page", "Pagine veloci e chiare, che spiegano cosa fai e portano a un’azione sola: comprare, prenotare o scriverti.",
     ["Siti vetrina e piccoli shop", "Landing per una campagna o un prodotto", "Testi, struttura e grafica su misura", "Moduli, pagamenti e statistiche collegati"],
     "non hai un sito, oppure ne hai uno che nessuno usa per contattarti.", "Sito o landing page",
     '<div class="sv-ui"><div class="sv-web"><i></i><i></i><i></i><b></b><p></p><p></p><span>Prenota</span></div></div>'),
    ("email", "EMAIL", "sv-nero", "Email marketing e automazioni", "Newsletter e messaggi automatici che partono al momento giusto, per far tornare chi ti conosce già.",
     ["Impostazione della piattaforma e dei moduli di iscrizione", "Benvenuto, carrello abbandonato, promemoria, richieste senza risposta", "Newsletter periodiche: testi, grafica e invio", "Segmenti e report su aperture, clic e vendite"],
     "hai contatti e clienti che non senti da mesi.", "Email marketing e automazioni",
     '<div class="sv-ui"><div class="st-card">Benvenuto<span class="st-sw on"></span></div><div class="st-card st-in">Carrello abbandonato<span class="st-sw on"></span></div><div class="st-card">Ci manchi<span class="st-sw on"></span></div></div>'),
]
def st_card(c):
    i, sigla, cls, t, p, items, per, voce, ui = c
    li = "".join(f"<li>{x}</li>" for x in items)
    return (f'<article class="sv {cls}" id="{i}"><div class="sv-art" aria-hidden="true"><span>{sigla}</span>{ui}</div>'
            f'<div class="sv-txt"><h3>{t}</h3><p class="sv-p">{p}</p><ul>{li}</ul><p class="sv-per"><b>Fa per te se</b> {per}</p>'
            f'<a class="btn btn-ink" href="#contatto" data-servizio="{voce}">Chiedi un’analisi gratuita</a></div></article>')
st_faq = [("Lavorate anche con attività piccole?", "Sì, sono quelle a cui pensiamo per prime: negozi, studi, professionisti e shop online con budget contenuti. Ti diciamo subito se il budget che hai in mente basta per avere risultati misurabili."),
          ("Quanto budget pubblicitario serve?", "Per un primo test significativo consigliamo almeno 300-600 € al mese di budget pubblicitario, pagato da te direttamente alle piattaforme. Il nostro compenso è separato e definito prima di partire."),
          ("Garantite i risultati?", "No, e diffida di chi lo fa. Garantiamo un metodo, obiettivi misurabili concordati all’inizio e report chiari su cosa funziona e cosa no."),
          ("Quanto dura un incarico?", "Per le campagne proponiamo un primo periodo di test di 3 mesi, poi decidiamo insieme se continuare, cambiare budget o fermarsi. Siti, landing e automazioni sono progetti a preventivo."),
          ("Posso chiedere un solo servizio?", "Sì. Puoi partire da quello che ti serve adesso, per esempio solo la landing o solo le newsletter, e aggiungere il resto quando ha senso.")]
st_faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in st_faq)
st_form = '''<section class="mini-wrap" id="contatto"><div class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:10px">Parliamo del tuo progetto.</h2>
<p class="muted" style="margin:0 0 26px">Raccontaci la tua attività e dove vuoi arrivare. Rispondiamo entro due giorni lavorativi con una prima analisi e una proposta.</p>
<form class="form" data-form="studio" data-ok="Grazie! Abbiamo ricevuto la richiesta: ti rispondiamo entro due giorni lavorativi." novalidate>
<input type="hidden" name="tipo" value="studio"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Nome e cognome<input name="nome" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Sito o profilo social, se ce l’hai<input name="sito" placeholder="https:// oppure @nome"></label>
<label class="field">La tua attività<select name="settore"><option>Negozio online</option><option>Attività locale</option><option>Professionista o studio</option><option>Altro</option></select></label>
<label class="field">Servizio che ti interessa<select name="servizio"><option>Campagne pubblicitarie</option><option>Sito o landing page</option><option>Email marketing e automazioni</option><option>Più servizi insieme</option><option>Non lo so ancora</option></select></label>
<label class="field">Budget pubblicitario mensile previsto<select name="budget"><option>Meno di 300 €</option><option>300-600 €</option><option>600-1.500 €</option><option>Oltre 1.500 €</option><option>Non mi servono campagne</option><option>Non lo so ancora</option></select></label>
<label class="field full">Raccontaci il progetto<textarea name="note" placeholder="Cosa fai, per chi, cosa hai già provato e cosa vorresti ottenere"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="https://ehilumen.com/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia la richiesta</button><p class="form-msg" role="status"></p></div>
</form>
</div></section>'''

st_home = f'''<section class="hx3"><div class="wrap hd"><div class="hd-txt">
<p class="st-lab">lumen studio · marketing per attività</p>
<h1 class="h hx-h1">Più clienti per la tua attività, <span class="hd-b">senza sprecare budget.</span></h1>
<p class="lead">Campagne pubblicitarie, siti e landing page, email marketing e automazioni. Gli stessi strumenti che usiamo ogni giorno per vendere le agende e i libri di Lumen, il nostro marchio di carta.</p>
<div class="hx-btns"><a class="btn btn-ink" href="#contatto">Parliamo del tuo progetto</a><a class="btn btn-line" href="#servizi">Vedi i servizi</a></div>
</div>
<aside class="hd-box"><span class="hx3-giant" aria-hidden="true">ADS</span><p class="hd-k">Cosa facciamo</p><ul class="hd-ads"><li>Meta Ads</li><li>Google Ads</li><li>TikTok Ads</li><li>Amazon Ads</li><li>Pinterest Ads</li><li>LinkedIn Ads</li></ul><ul><li>Siti e landing page</li><li>Newsletter e automazioni</li></ul><a href="#servizi">Vedi i servizi →</a></aside>
</div></section>

<section class="st-points"><div class="wrap">
<div><b>01</b><span>Partiamo dai numeri: margini, costo per cliente, obiettivo</span></div>
<div><b>02</b><span>Budget pubblicitario pagato da te, sempre sotto controllo</span></div>
<div><b>03</b><span>Ads, sito ed email seguiti da un unico team</span></div>
<div><b>04</b><span>Report chiari, senza gergo</span></div>
</div></section>

<section class="wrap sv-sec" id="servizi">
<p class="st-lab">servizi</p>
<h2 class="h h-l" style="margin:14px 0 12px">Farti trovare, farti scegliere, farli tornare.</h2>
<p class="lead" style="margin:0 0 34px;color:var(--ink-2)">Tre servizi che puoi chiedere da soli o insieme. Prezzi su preventivo, dopo una prima analisi gratuita.</p>
<div class="sv-list">{"".join(st_card(c) for c in st_serv)}</div>
</section>

<section class="st-dark"><div class="wrap">
<p class="st-lab st-lab-rosa">insieme rendono di più</p>
<h2 class="h h-l" style="margin:14px 0 34px;max-width:16em">Un annuncio da solo non basta.</h2>
<ol class="sv-giro">
<li><b>L’annuncio</b><span>porta la persona giusta sulla tua pagina.</span></li>
<li><b>La pagina</b><span>le spiega perché scegliere te e la fa agire.</span></li>
<li><b>L’email</b><span>la ricontatta se non ha deciso e la fa tornare dopo il primo acquisto.</span></li>
</ol>
</div></section>

<section class="wrap st-gloss-sec">
<p class="st-lab">glossario minimo</p>
<h2 class="h h-l" style="margin:14px 0 30px">Tre sigle, spiegate bene.</h2>
<div class="st-gloss">
<div class="g-rosa"><span>CPA</span><p>Quanto paghi per ogni cliente che arriva dalle ads. È il numero da cui partiamo.</p></div>
<div class="g-nero"><span>ROAS</span><p>Quanti euro di vendite tornano per ogni euro speso in pubblicità.</p></div>
<div class="g-blu"><span>CTR</span><p>Su cento persone che vedono l'annuncio, quante cliccano. Dice se il messaggio funziona.</p></div>
</div>
</section>

<section class="bg-white" id="settori"><div class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Per chi lavoriamo.</h2>
<div class="grid">
<div class="step c-bianco"><h3>Attività locali</h3><p>Negozi, ristoranti, centri estetici e palestre che vogliono più prenotazioni e più visite.</p></div>
<div class="step c-bianco"><h3>Professionisti e studi</h3><p>Chi offre un servizio e cerca richieste di contatto in linea con quello che fa.</p></div>
<div class="step c-bianco"><h3>Negozi online</h3><p>Shop che vogliono più vendite a un costo sostenibile e clienti che tornano a comprare.</p></div>
</div>
</div></section>

<section class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Come lavoriamo.</h2>
<div class="timeline">
<div><b>01</b><h3>Analisi</h3><p>Sito, offerta, prezzi e numeri attuali. Capiamo dove si perdono clienti prima di spendere in pubblicità.</p></div>
<div><b>02</b><h3>Piano</h3><p>Obiettivo, budget e priorità: cosa fare subito, cosa può aspettare e quanto può costarti un nuovo cliente.</p></div>
<div><b>03</b><h3>Lancio</h3><p>Mettiamo online pagine, campagne ed email e confrontiamo più messaggi. Teniamo ciò che funziona, spegniamo il resto.</p></div>
<div><b>04</b><h3>Crescita</h3><p>Report mensile, nuove idee e decisioni chiare su dove investire.</p></div>
</div>
</section>

<section class="wrap split">
<div class="stack">
<p class="lab" style="color:var(--cobalto);margin:0">Lo facciamo prima su Lumen</p>
<h2 class="h h-m">Il nostro shop è il primo banco di prova.</h2>
<p class="lead" style="margin:0">Sito, schede prodotto, newsletter e campagne di Lumen li progettiamo e gestiamo noi. Ogni metodo che proponiamo lo abbiamo provato prima sui nostri prodotti.</p>
</div>
<a class="feature" href="https://ehilumen.com{K_URL}" style="flex:1 1 380px">
<img src="/assets/img/{K["cover"]}" alt="Copertina del Kakebo 2027" loading="lazy">
<div class="stack"><p class="lab" style="color:var(--cobalto);margin:0">Caso studio in corso</p><h3 class="h h-m">Kakebo 2027</h3><p>Lancio con Amazon Ads, Meta Ads e newsletter.</p><span class="go">Vedi il prodotto →</span></div>
</a>
</section>

{st_form}

<section class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:20px">Domande frequenti.</h2>
{st_faq_html}
</section>
<script>
/* Dal servizio al modulo: la voce giusta è già selezionata */
document.querySelectorAll('[data-servizio]').forEach(function(a){{a.addEventListener('click',function(){{document.querySelector('#contatto [name=servizio]').value=a.dataset.servizio}})}});
</script>'''
# Dati strutturati per Google: chi è lo Studio, cosa fa, domande frequenti.
st_org_ld = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Lumen Studio",
    "url": f"{STUDIO_DOMAIN}/", "logo": "https://ehilumen.com/assets/brand/apple-touch-icon.png",
    "description": "Agenzia di marketing digitale: campagne pubblicitarie, siti e landing page, email marketing e automazioni per attività, professionisti e negozi online.",
    "areaServed": {"@type": "Country", "name": "Italia"}, "inLanguage": "it",
    "parentOrganization": {"@type": "Organization", "name": "Lumen", "url": "https://ehilumen.com/"},
    "knowsAbout": ["Meta Ads", "Facebook Ads", "Instagram Ads", "Google Ads", "TikTok Ads", "Amazon Ads", "Pinterest Ads", "LinkedIn Ads", "Landing page", "Siti web", "Email marketing", "Marketing automation"]}, ensure_ascii=False)
st_faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in st_faq]}, ensure_ascii=False)
studio_page("/", "Lumen Studio · Campagne, siti ed email marketing per attività",
            "Campagne Meta, Google, TikTok e Amazon Ads, siti e landing page, newsletter e automazioni email per attività, professionisti e negozi online in Italia.", st_home,
            f'<script type="application/ld+json">{st_org_ld}</script>\n<script type="application/ld+json">{st_faq_ld}</script>\n')

studio_page("/creator-desk/", "Creator Desk · Gestionale per creator | Lumen Studio", "Calendario, collaborazioni, spese e media kit in un gestionale personale per creator. Download per computer a 29,70 €, senza abbonamento.", "<div id=\"cd\" data-view-content=\"creator-desk\" data-price=\"29.70\">\n<section class=\"wrap cdhero\">\n<div><small>CREATOR DESK　/　PER CHI CREA CONTENUTI</small>\n<h1>Chi ti deve<br>ancora <em>pagare?</em></h1>\n<p>Il brief è su WhatsApp, le scadenze nelle note e il saldo in una vecchia mail. Con Creator Desk organizzi collaborazioni, contenuti e pagamenti in un solo posto.</p>\n<div class=\"actions\"><a href=\"#acquista\" class=\"buybtn\">Acquista · 29,70 €</a><a href=\"#demo\" id=\"start\">▶ Demo di 30 secondi</a></div>\n<p class=\"hint\">Pagamento unico · Per computer · Funziona anche offline</p></div>\n<div id=\"demo\">\n<div class=\"device\"><div id=\"monitor\"><iframe title=\"Schermate illustrative di Creator Desk\" id=\"screen\" tabindex=\"-1\" inert></iframe></div></div>\n<div class=\"control\"><button id=\"backSlide\" aria-label=\"Schermata precedente\">←</button><button id=\"playSlide\">▶ Avvia demo</button><button id=\"nextSlide\" aria-label=\"Schermata successiva\">→</button><button id=\"fullSlide\">Ingrandisci</button></div>\n<div id=\"steps\"></div><p id=\"caption\" aria-live=\"polite\">Anteprima con dati di esempio</p>\n<noscript>Attiva JavaScript per esplorare la demo e utilizzare il gestionale.</noscript>\n</div></section>\n<section class=\"stripe\"><div class=\"wrap split\"><div><small>FACCIAMO DUE CONTI</small><h2>Un Reel da 250 €.<br>Quanto ti resta?</h2><p>Il brand ti ha versato un acconto e hai già pagato i materiali. Prova a cambiare le cifre per vedere cosa hai incassato e quanto devi ancora ricevere.</p></div>\n<div class=\"calc\"><div class=\"trio\"><label>Compenso (€)<input type=\"number\" id=\"fee\" min=\"0\" step=\"0.01\" value=\"250\"></label><label>Incassato (€)<input type=\"number\" id=\"paid\" min=\"0\" step=\"0.01\" value=\"100\"></label><label>Spese (€)<input type=\"number\" id=\"cost\" min=\"0\" step=\"0.01\" value=\"20\"></label></div>\n<div id=\"sums\" aria-live=\"polite\"><div>Da ricevere<b id=\"pending\">150 €</b></div><div>Incassi meno spese<b id=\"cash\">80 €</b></div></div><p class=\"hint\" id=\"tip\">Esempio prima delle imposte. I dati inseriti qui non vengono salvati.</p></div></div></section>\n<section class=\"wrap cdlead\" id=\"calcolatore\"><div class=\"leadbox\"><div><small>GRATIS · CALCOLATORE PER CREATOR</small><h2>Vuoi fare i conti<br>con <em>tutte</em> le collaborazioni?</h2><p>Il calcolatore completo: aggiungi tutte le collaborazioni, scopri chi ti deve ancora pagare e quanto puoi spendere dopo aver messo da parte le tasse. Lo usi dal telefono o dal computer.</p></div><div><form class=\"inline-form\" data-form=\"newsletter\" data-download=\"/calcolatore-reel/\" data-download-label=\"Apri il calcolatore\" data-no-autodownload data-ok=\"Fatto! Ti abbiamo mandato anche il link via email.\"><input type=\"hidden\" name=\"fonte\" value=\"risorsa-calcolatore-reel\"><input type=\"text\" name=\"website\" tabindex=\"-1\" autocomplete=\"off\" class=\"sr\" aria-hidden=\"true\"><label class=\"sr\" for=\"cd-email\">La tua email</label><input id=\"cd-email\" name=\"email\" type=\"email\" required placeholder=\"la-tua@email.it\" autocomplete=\"email\"><button type=\"submit\">Ricevi il calcolatore</button><p class=\"form-msg\" role=\"status\"></p></form><p class=\"hint\">Lasciando l’email ti iscrivi anche alla newsletter di Lumen (<a href=\"https://ehilumen.com/privacy/\">privacy</a>). Ti cancelli con un clic.</p></div></div></section>\n<section class=\"wrap features\"><small>DAL PRIMO MESSAGGIO ALLA CONSEGNA</small><h2>Un brand ti ha scritto.<br><em>Da dove inizi?</em></h2>\n<div class=\"trio\"><article><small>01　/　ACCORDI</small><h3>«Ci mandi un preventivo?»</h3>Annota contatto, compenso, revisioni e diritti d’uso. Se ricevi prodotti, tienili separati dai compensi in denaro.</article>\n<article><small>02　/　CALENDARIO</small><h3>«Va online giovedì.»</h3>Dal brief crea una scheda per il contenuto. Segna quando consegni la bozza e quando pubblichi. Le due date compaiono nel calendario mensile.</article>\n<article><small>03　/　MOVIMENTI</small><h3>«Il saldo arriva a fine mese.»</h3>Registra costi e incassi. Controlla le scadenze dalla dashboard e scarica le tabelle in CSV per fare il punto.</article></div></section>\n<section class=\"wrap extras split\"><div><small>INCLUSI NEI 29,70 €</small><h2>Hai anche<br>qualcosa da <em>mostrare.</em></h2><p>Ti serve una presentazione per rispondere a un brand o uno spunto per il prossimo video?</p><a class=\"buybtn\" href=\"#acquista\">Voglio Creator Desk ↓</a></div><div>\n<h3>Media kit e portfolio UGC</h3><p>Aggiungi foto, statistiche e link ai lavori. Condividi il PDF senza mostrare accordi e compensi.</p>\n<h3>50 idee per Reel e 30 aperture</h3><p>Scegli una traccia su lifestyle, beauty, viaggi, tutorial o contenuti per i brand e portala nel calendario.</p>\n<h3>4 modelli per le Storie</h3><p>Personalizza titolo e firma, scarica il PNG verticale e aggiungi le tue risposte su Instagram.</p></div></section>\n<section class=\"wrap info\"><h2>Fa per te?</h2><div class=\"split\"><p><b>Sì, se</b> gestisci le tue prime collaborazioni in autonomia e vuoi un solo file da aprire sul computer, senza account o canoni.</p><p><b>Se invece</b> lavori solo dal telefono, vuoi collaborare in tempo reale con un team o hai bisogno di fatturazione elettronica, Creator Desk non copre queste esigenze.</p></div>\n<details><summary>Serve un numero minimo di follower?</summary><p>No. Puoi usarlo anche prima della prima collaborazione pagata, per pianificare contenuti o preparare il portfolio.</p></details>\n<details><summary>Posso usarlo su Mac, Windows o dal telefono?</summary><p>È progettato per computer Mac e Windows con un browser moderno, preferibilmente Chrome. Puoi acquistarlo dal telefono e aprire il link dell’email sul computer. Non è un’app per smartphone.</p></details>\n<details><summary>Che cosa ricevo dopo il pagamento?</summary><p>Un link personale nella pagina di conferma e via email. Salva il file Creator-Desk.html in una cartella stabile e aprilo con il browser. Non servono Excel o Canva. Se il link non arriva, controlla lo spam e scrivi a ciao@ehilumen.com.</p></details>\n<details><summary>Dove finiscono i dati dei miei clienti?</summary><p>Restano nel browser sul tuo dispositivo. Apri sempre lo stesso file con lo stesso profilo del browser ed evita la navigazione privata. Lumen non riceve le informazioni che inserisci nel gestionale.</p></details>\n<details><summary>Come cambio computer senza perdere i progetti?</summary><p>Premi Backup e conserva il file JSON in un luogo sicuro. Trasferisci il gestionale e il backup, apri Creator Desk e premi Importa. Fai una copia anche prima di spostare il file o cancellare i dati del browser. Scaricare di nuovo il gestionale non recupera il tuo archivio.</p></details>\n<details><summary>Ci sono rinnovi o altre spese?</summary><p>Paghi 29,70 € una volta per la licenza individuale della versione acquistata. Puoi condividere i materiali che esporti con i brand.</p></details></section>\n<div id=\"dock\"><a class=\"buybtn\" href=\"#acquista\">Acquista Creator Desk · 29,70 €</a></div>\n<section class=\"wrap buy split\" id=\"acquista\"><div><small>LUMEN STUDIO / LICENZA PERSONALE</small><h2>Creator Desk</h2><p class=\"price\"><b>29,70 €</b><span>una volta sola<br>niente abbonamento</span></p><ul class=\"incl\"><li>Calendario, collaborazioni e movimenti</li><li>Media kit e portfolio UGC</li><li>50 idee per Reel e 30 aperture</li><li>4 modelli per le Storie</li></ul><p class=\"hint\">Per computer Mac e Windows, meglio con Chrome. Funziona anche offline.</p></div>\n<div class=\"buybox\"><h3>Prima di pagare</h3><ul class=\"know\"><li><b>Ricevi subito il file.</b> Il link per scaricarlo arriva nella pagina di conferma e via email.</li><li><b>I dati restano tuoi.</b> Sono salvati nel browser del tuo computer: scarica spesso il backup.</li><li><b>Non emette fatture.</b> È un registro per organizzarti, non un gestionale fiscale.</li></ul>\n<form method=\"post\" action=\"/api/creator-desk\" data-checkout=\"creator-desk\" data-price=\"29.70\"><label><input type=\"checkbox\" required name=\"accept\" value=\"yes\"><span>Ho letto le <a href=\"/creator-desk/condizioni/\" target=\"_blank\" rel=\"noopener\">condizioni di vendita</a> e l’<a href=\"https://ehilumen.com/privacy/\" target=\"_blank\" rel=\"noopener\">informativa privacy</a>. Chiedo di ricevere subito il contenuto digitale e so che, con l’inizio della fornitura, perdo il diritto di recesso.</span></label><button class=\"btn btn-ink\" type=\"submit\">Acquista per 29,70 € ↗</button><p class=\"secure\">Pagamento sicuro con Stripe · carta o Apple Pay</p></form></div></section>\n<dialog id=\"carrello\" aria-labelledby=\"carrello-titolo\"><div class=\"cart-head\"><h2 id=\"carrello-titolo\">Il tuo carrello</h2><button type=\"button\" id=\"cartClose\" aria-label=\"Chiudi il carrello\">×</button></div>\n<div class=\"cart-item\"><img src=\"/assets/img/creator-desk-prodotto.jpg\" width=\"520\" height=\"373\" alt=\"\"><div><h3>Creator Desk</h3><p>Licenza personale, file da scaricare</p></div></div>\n<ul><li>Calendario, collaborazioni e movimenti</li><li>Media kit e portfolio UGC</li><li>50 idee per Reel e 30 aperture</li><li>4 modelli per le Storie</li></ul>\n<div class=\"cart-tot\"><span>Totale, una volta sola</span><b>29,70 €</b></div>\n<div id=\"cartForm\"></div></dialog>\n<section class=\"wrap terms\" id=\"condizioni\"><p>Condizioni di vendita, diritto di recesso e dati del venditore: <a href=\"/creator-desk/condizioni/\" target=\"_blank\" rel=\"noopener\">leggi le condizioni</a>.</p></section>\n</div>", extra="<style>body.studio .st-top{display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:nowrap;padding-block:20px}\n.st-top .st-nav{display:none!important}.st-top:after{content:'CREATOR DESK';font:600 12px monospace;letter-spacing:.04em}\n#cd{overflow:clip;--blue:#2b4bf2;--pink:#f7a8c8;--green:#d6f27e;--black:#1f1a1c;color:var(--black);font:500 18px/1.48 Figtree,sans-serif}\n#cd h1,#cd h2,#cd h3{font:850 clamp(36px,4.2vw,68px)/1 Gabarito,sans-serif;letter-spacing:-.043em;margin:20px 0}\n#cd h1{font-size:clamp(52px,5.6vw,89px);line-height:1.04}\n#cd h3{font-size:29px;letter-spacing:-.025em}\n#cd em{font-style:normal;background:linear-gradient(transparent 25%,var(--pink) 25% 94%,transparent 94%)}\n#cd small{font:600 13px/1.4 'Geist Mono',monospace}\n#cd p{margin:16px 0 24px}#cd .hint{font-size:15px;margin:14px 0}\n.cdhero,.split,.trio,#sums{display:grid;grid-template-columns:1fr 1fr;gap:5%;align-items:center}\n.cdhero{grid-template-columns:.94fr 1.06fr;padding-block:62px 76px}.cdhero>* , .split>*,.trio>*{min-width:0}\n#cd .actions,.control,#steps{display:flex;gap:12px;align-items:center;flex-wrap:wrap}\n#cd .buybtn,#cd button,#start{background:var(--black);color:white;padding:16px 22px;display:inline-flex;justify-content:center;align-items:center;border-radius:60px;font:750 17px Gabarito,sans-serif;text-decoration:none;border:0;cursor:pointer}\n#start{background:none;color:var(--black);padding-inline:6px;text-decoration:underline;text-underline-offset:5px}\n#cd .buybtn:hover,#cd button:hover{background:var(--blue);color:white}\n#demo{scroll-margin:20px;text-align:center;padding:32px 24px 18px;border-radius:35px;background:#f7a8c8}\n.device{margin:0 auto 21px;width:92%;background:#1f1a1c;border-radius:17px 17px 4px 4px;padding:2%;position:relative}\n.device:after{content:'';position:absolute;top:100%;height:10px;left:-6%;width:112%;background:linear-gradient(#999,#dadada 35%,#9f9e9d);border-radius:1px 1px 20px 20px}\n#monitor{aspect-ratio:1120/790;position:relative;overflow:hidden;background:#fbf1e6}\n#screen{position:absolute;inset:0;width:1120px;height:790px;max-width:none;transform-origin:top left;border:none;pointer-events:none}\n.control,#steps{justify-content:center;gap:7px}#cd .control button{font-size:15px;padding:11px 14px}#cd #fullSlide{background:white;color:var(--black)}\n#steps{margin-top:14px}#cd #steps button{font:600 12px Figtree;padding:6px 9px;background:transparent;color:var(--black);border:1px solid #1f1a1c55}\n#cd #steps button[aria-pressed=true]{background:var(--black);color:white}#cd #caption{font-size:16px;margin:12px auto 0;min-height:48px}\n#cd #demo.large{position:fixed;inset:0;z-index:99999;overflow:auto;border-radius:0;padding:24px 12px}#demo.large .device{max-width:min(1000px,88vh);padding:8px}#demo.large #monitor{overflow:auto}#demo.large #fullSlide{position:sticky;top:0}\n.stripe{background:var(--blue);color:white;padding-block:70px}.stripe h2{color:white}\n.calc{background:white;color:var(--black);border-radius:28px;padding:28px}.trio{grid-template-columns:repeat(3,1fr);gap:14px;align-items:stretch}\n.calc label{font-size:14px;font-weight:700}.calc input{margin-top:8px;display:block;width:100%;min-width:0;background:#fbf1e6;border:0;padding:14px 10px;font:700 22px Gabarito;color:var(--black);border-radius:12px}\n#sums{gap:10px;margin-top:22px;align-items:stretch}#sums div{padding:18px;border-radius:16px;background:var(--pink);font-size:15px;overflow-wrap:anywhere}#sums div+div{background:var(--green)}#sums b{display:block;font:800 30px Gabarito}\n.features,.info{padding-block:80px}#cd .features h2{margin-bottom:38px}.features article{padding:32px;border-radius:28px;background:white}.features article+article{background:var(--pink)}.features article:last-child{background:var(--green)}\n#cd .extras{background:var(--black);color:white;border-radius:30px;padding:5%}#cd .extras h2,#cd .extras h3{color:white}#cd .extras em{background:none;color:var(--pink)}#cd .extras a{background:var(--green);color:var(--black)}#cd .extras h3{font-size:25px;margin-bottom:8px}#cd .extras p{margin-top:4px}\n#cd .info details{border-top:1px solid #1f1a1c44;padding-block:19px}#cd summary{font:700 22px Gabarito;cursor:pointer}#cd details p{max-width:70ch}\n#cd .buy{background:white;border-radius:32px;padding:5%;scroll-margin:22px;align-items:start}#cd .buy .price{display:flex;align-items:center;gap:14px;margin:8px 0 18px}#cd .buy .price b{font:850 54px/1 Gabarito,sans-serif;letter-spacing:-.03em}#cd .buy .price span{font-size:15px;line-height:1.3}#cd .incl{list-style:none;margin:0 0 8px;padding:16px 0 0;border-top:2px solid var(--black)}#cd .incl li{padding:5px 0 5px 26px;position:relative}#cd .incl li:before{content:'✦';position:absolute;left:0;color:var(--blue)}#cd .buybox{background:#fbf1e6;border-radius:24px;padding:28px}#cd .buybox h3{font-size:24px;margin:0 0 12px}#cd .know{list-style:none;margin:0 0 20px;padding:0;font-size:15px;line-height:1.45}#cd .know li{padding:10px 0;border-bottom:1px solid #1f1a1c22}#cd .know b{display:block;font-size:16px}#cd form[data-checkout] label{display:flex;gap:12px;align-items:flex-start;font-size:14px;line-height:1.45;cursor:pointer}#cd form[data-checkout] input[type=checkbox]{flex:none;width:20px;height:20px;margin:1px 0 0;accent-color:var(--black)}#cd form[data-checkout] button{width:100%;margin-top:18px}#cd form[data-checkout] .secure{text-align:center;font-size:13px;margin:10px 0 0;opacity:.75}@media(max-width:900px){#cd .buybox{padding:20px}#cd .buy .price b{font-size:44px}}\n#cd .terms{font-size:15px;padding-block:48px}#cd .terms h2{font-size:30px}#dock{display:none}\n#cd .cdlead{padding-top:70px}#cd .leadbox{display:grid;grid-template-columns:1.1fr 1fr;gap:5%;align-items:center;background:var(--green);border-radius:32px;padding:5%}#cd .leadbox h2{font-size:clamp(32px,3.6vw,56px)}#cd .leadbox form{display:flex;flex-wrap:wrap;gap:10px}#cd .leadbox input[type=email]{flex:1 1 220px;min-width:0;border:0;border-radius:60px;padding:16px 20px;font:600 17px Figtree,sans-serif;background:white}#cd .leadbox .form-msg{width:100%;margin:4px 0 0;font-weight:700}#cd .leadbox .form-msg a{background:var(--black);color:white}@media(max-width:900px){#cd .leadbox{grid-template-columns:1fr;padding:26px}#cd .cdlead{padding-top:44px}}\n@media(max-width:900px){.cdhero,.split,.features .trio{grid-template-columns:1fr;gap:24px}.cdhero{padding-block:24px 50px}.features,.info,.stripe{padding-block:44px}#cd .extras,#cd .buy{padding:26px}#cd h1{font-size:clamp(45px,11vw,70px)}#cd{font-size:17px}.st-top .st-logo{gap:6px}.st-top .wordmark{width:94px}#demo{padding:20px 10px}#cd .control button{padding:10px;font-size:14px}#cd .actions{gap:7px}#cd .actions a{font-size:15px;padding:13px 10px}.calc{padding:17px}.calc .trio{gap:6px}.calc label{font-size:12px}.calc input{padding:12px 6px;font-size:18px}#sums div{padding:13px;font-size:13px}#sums b{font-size:23px}#dock.active{position:fixed;bottom:0;left:0;right:0;background:#fbf1e6;z-index:50;padding:10px 14px calc(10px + env(safe-area-inset-bottom));display:block}#dock a{width:100%}#cd #demo.large .device{width:96%;margin-top:5px}#demo.large #monitor{height:55vh;aspect-ratio:auto}#demo.large #screen{pointer-events:none}}\n@media(max-width:380px){.st-top:after{font-size:10px}.st-top .st-tg{display:none}#cd h1{font-size:40px}#cd .actions{flex-direction:column;align-items:stretch}#cd .control{gap:3px}}\n/* carrello laterale */\nhtml:has(#carrello[open]){overflow:hidden}\n#carrello{position:fixed;inset:0 0 0 auto;width:min(460px,100%);height:100dvh;max-width:none;max-height:none;margin:0;border:0;padding:24px 28px calc(24px + env(safe-area-inset-bottom));overflow:auto;overscroll-behavior:contain;background:#fbf1e6;color:var(--black);transform:translateX(100%);transition:transform .3s ease,overlay .3s allow-discrete,display .3s allow-discrete}\n#carrello[open]{transform:none}@starting-style{#carrello[open]{transform:translateX(100%)}}\n#carrello::backdrop{background:#1f1a1c80}\n.cart-head,.cart-tot{display:flex;justify-content:space-between;align-items:center;gap:12px}#cd .cart-head h2{font-size:34px;margin:0}\n#cd #cartClose{width:46px;height:46px;padding:0;font-size:26px;background:white;color:var(--black)}#cd #cartClose:hover{background:var(--black);color:white}\n.cart-item{display:grid;grid-template-columns:44% 1fr;gap:16px;align-items:center;margin-top:20px;padding:14px;border-radius:24px;background:var(--pink)}.cart-item img{display:block;width:100%;height:auto;border-radius:12px}#cd .cart-item h3{margin:0;font-size:25px}#cd .cart-item p{margin:6px 0 0;font-size:15px;line-height:1.35}\n#carrello ul{list-style:none;margin:16px 0;padding:0;font-size:16px}#carrello li{padding:4px 0 4px 26px;position:relative}#carrello li:before{content:'✦';position:absolute;left:0;color:var(--blue)}\n.cart-tot{border-top:2px solid var(--black);padding:16px 0}.cart-tot b{white-space:nowrap;font:800 32px Gabarito,sans-serif}\n\n#carrello .cookie{position:static;margin:0 0 20px;box-shadow:none}#cd .cookie button{padding:10px 20px;font-size:15px}#cd .cookie .btn-lime{background:var(--green);color:var(--black)}#cd .cookie .btn-line{background:none}\n@media(prefers-reduced-motion:reduce){#carrello{transition:none}}\n</style><script defer src=\"/assets/js/creator-tour.js?v=3\"></script>")

studio_page("/creator-desk/condizioni/", "Condizioni di vendita · Creator Desk | Lumen Studio", "Condizioni di vendita, diritto di recesso e dati del venditore di Creator Desk.", "<section class=\"wrap terms\" style=\"padding-block:56px 80px;max-width:820px\"><small><a href=\"/creator-desk/\">← Creator Desk</a></small><h1 style=\"font:850 clamp(34px,4vw,52px)/1.05 Gabarito,sans-serif;letter-spacing:-.04em;margin:18px 0 24px\">Condizioni di vendita</h1><p>Venditore: Lumen Studio di Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia, Italia. Tel. 3315949004, ciao@ehilumen.com. Creator Desk 1.0, licenza individuale per uso anche professionale. Prezzo totale 29,70 € una tantum. Dopo il pagamento ricevi via email e sulla pagina di conferma un link personale per scaricare il file HTML. Conservane una copia. Richiede computer, browser moderno con JavaScript e memoria locale. Salva periodicamente il backup JSON. Nessun servizio cloud o abbonamento. Puoi usare e condividere i materiali che crei, senza rivendere o distribuire il software. Per i consumatori il termine di recesso è di 14 giorni dalla conclusione del contratto. Con la tua richiesta espressa di esecuzione immediata e la tua accettazione della perdita del diritto, il recesso viene meno all’inizio della fornitura digitale. Fino a quel momento puoi scrivere a ciao@ehilumen.com indicando nome, ordine, data e volontà di recedere. Resta ferma la garanzia legale di conformità, inclusi i rimedi previsti dalla legge. Per assistenza e reclami contatta il venditore.</p><p>Per problemi tecnici o richieste relative all’ordine, scrivi dall’indirizzo usato per il pagamento indicando la data. Non inviare dati della carta. Per gestire pagamento e consegna utilizziamo Stripe e Brevo. Registriamo i dati necessari all’ordine e all’assistenza separatamente dai dati che inserisci nel gestionale. L’acquisto non ti iscrive alla newsletter.</p></section>")

# Pagina di iscrizione per gli annunci: chiede l'email e apre il calcolatore gratuito (/calcolatore-reel/).
calc_css = """<style>.st-top .st-nav{display:none!important}body.studio .st-top{padding-block:20px}
#cl{overflow:clip;color:#1f1a1c;font:500 18px/1.48 Figtree,sans-serif}
#cl h1,#cl h2,#cl h3{font:850 clamp(32px,3.8vw,56px)/1 Gabarito,sans-serif;letter-spacing:-.043em;margin:0}
#cl h1{font-size:clamp(46px,5.6vw,84px);margin:16px 0 18px}
#cl em{font-style:normal;background:linear-gradient(transparent 25%,#f7a8c8 25% 94%,transparent 94%)}
#cl small{font:600 13px/1.4 'Geist Mono',monospace}
#cl p{margin:0}
.clhero{display:grid;grid-template-columns:1.02fr .98fr;gap:6%;align-items:center;padding-block:36px 72px}.clhero>*{min-width:0}
#cl .lead{max-width:34em}
#cl form{display:flex;flex-wrap:wrap;gap:10px;margin:24px 0 12px}
#cl input[type=email]{flex:1 1 230px;min-width:0;border:2px solid #1f1a1c;border-radius:60px;padding:16px 20px;font:600 17px Figtree,sans-serif;background:#fff;color:#1f1a1c}
#cl button{border:0;cursor:pointer;background:#1f1a1c;color:#fff;border-radius:60px;padding:17px 24px;font:750 17px Gabarito,sans-serif}
#cl button:hover{background:#2b4bf2}#cl .form-msg{flex:1 1 100%;font-weight:700}#cl .form-msg:empty{display:none}
#cl .hint{font-size:14px;line-height:1.45;max-width:44em}
#cl .clsheet{background:#d6f27e;border-radius:32px;padding:26px}
#cl .in{background:#fff;border-radius:20px;padding:18px 20px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
#cl .in label{font-size:14px;font-weight:700;min-width:0;white-space:nowrap}#cl .in input{display:block;width:100%;min-width:0;margin-top:7px;background:#fbf1e6;border:0;border-radius:12px;padding:13px 10px;font:700 21px Gabarito,sans-serif;color:#1f1a1c}
#cl .out{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
#cl .out div{background:#f7a8c8;border-radius:20px;padding:16px 20px;font-size:15px}#cl .out .big{grid-column:1/-1;background:#2b4bf2;color:#fff}
#cl .out b{display:block;font:850 32px/1.1 Gabarito,sans-serif;letter-spacing:-.03em}#cl .out .big b{font-size:clamp(60px,8vw,104px);line-height:.95}
#cl .clsheet .hint{margin-top:14px}
.clwhat{background:#1f1a1c;color:#fff;padding-block:64px}#cl .clwhat h2{color:#fff;margin-bottom:30px}
#cl dl{margin:0}#cl dl div{display:grid;grid-template-columns:.8fr 1.2fr;gap:5%;padding:20px 0;border-top:1px solid #ffffff44}#cl dt{font:800 25px/1.1 Gabarito,sans-serif;letter-spacing:-.025em}#cl dd{margin:0}
#cl .again{display:inline-block;margin-top:26px;background:#d6f27e;color:#1f1a1c;border-radius:60px;padding:17px 24px;font:750 17px Gabarito,sans-serif;text-decoration:none}
@media(max-width:900px){.clhero{grid-template-columns:1fr;gap:34px;padding-block:14px 52px}#cl .clsheet{padding:16px;border-radius:26px}#cl form button{flex:1 1 100%}#cl dl div{grid-template-columns:1fr;gap:6px}#cl .in{padding:14px;gap:9px}#cl .in label{font-size:13px;letter-spacing:-.01em}}
</style>
"""
calc_body = """<div id="cl"><section class="wrap clhero"><div><small>GRATIS · PER CHI FA COLLABORAZIONI</small>
<h1>Un Reel da 250&nbsp;€.<br>Quanto puoi <em>spendere?</em></h1>
<p class="lead">Il calcolatore mette in fila tutte le tue collaborazioni: chi ti deve ancora pagare, quanto hai speso e quanto ti resta dopo aver messo da parte le tasse.</p>
<form data-form="newsletter" data-evento="Lead" data-download="/calcolatore-reel/" data-download-label="Apri il calcolatore" data-no-autodownload data-ok="Fatto! Ti abbiamo mandato anche il link via email." id="iscrizione">
<input type="hidden" name="fonte" value="risorsa-calcolatore-reel"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="sr" for="cl-email">La tua email</label><input id="cl-email" name="email" type="email" required placeholder="la-tua@email.it" autocomplete="email"><button type="submit">Ricevi il calcolatore</button><p class="form-msg" role="status"></p></form>
<p class="hint">Ti arrivano il calcolatore, qualche email su come lavorare con i brand e su Creator Desk, il nostro gestionale a pagamento, e la newsletter di Lumen. Ti cancelli con un clic. <a href="https://ehilumen.com/privacy/">Privacy</a></p></div>
<div class="clsheet"><div class="in"><label>Compenso (€)<input type="number" inputmode="decimal" min="0" step="0.01" id="cf" value="250"></label><label>Incassato (€)<input type="number" inputmode="decimal" min="0" step="0.01" id="cp" value="100"></label><label>Spese (€)<input type="number" inputmode="decimal" min="0" step="0.01" id="cc" value="20"></label></div>
<div class="out" aria-live="polite"><div>Da ricevere<b id="r1">150 €</b></div><div>Incassi meno spese<b id="r2">80 €</b></div><div class="big">Oggi puoi spendere<b id="r3">60 €</b></div></div>
<p class="hint">Prova a cambiare le cifre. Qui mettiamo da parte il 25% per tasse e contributi: è un esempio, nel calcolatore scegli tu la percentuale.</p></div></section>
<section class="clwhat"><div class="wrap"><h2>Cosa trovi nel calcolatore</h2>
<dl><div><dt>Tutte le collaborazioni</dt><dd>Una riga per ogni brand: compenso, incassato e spese. Ne aggiungi quante vuoi.</dd></div>
<div><dt>Il totale da ricevere</dt><dd>Vedi subito chi non ha ancora saldato, senza cercare nelle mail.</dd></div>
<div><dt>I tuoi dati restano tuoi</dt><dd>Le cifre restano nel browser che usi. Lo apri da telefono o computer e puoi scaricare la tabella in CSV.</dd></div></dl>
<a class="again" href="#iscrizione">Ricevi il calcolatore gratis</a></div></section></div>
<script>(function(){var g=function(i){return document.getElementById(i)},n=function(i){return Math.max(0,parseFloat(g(i).value)||0)},e=function(v){return (Math.round(v*100)/100).toLocaleString('it-IT')+' €'};
function c(){var f=n('cf'),p=n('cp'),s=p-n('cc');g('r1').textContent=e(Math.max(0,f-p));g('r2').textContent=e(s);g('r3').textContent=e(Math.max(0,s*.75))}
['cf','cp','cc'].forEach(function(i){g(i).addEventListener('input',c)})})();</script>"""
studio_page("/calcolatore/", "Quanto ti resta di un Reel? Calcolatore gratuito per creator | Lumen Studio", "Calcolatore gratuito per creator: scopri chi ti deve ancora pagare e quanto ti resta di ogni collaborazione, tolte spese e tasse.", calc_body, extra=calc_css)

# File di servizio dello Studio: il middleware serve /robots.txt e /sitemap.xml di studio.ehilumen.com da questa cartella.
open(os.path.join(ROOT, "studio", "robots.txt"), "w").write(f"User-agent: *\nDisallow: /api/\nSitemap: {STUDIO_DOMAIN}/sitemap.xml\n")
open(os.path.join(ROOT, "studio", "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{STUDIO_DOMAIN}{p}</loc></url>" for p in STUDIO_PAGES) + '</urlset>\n')
