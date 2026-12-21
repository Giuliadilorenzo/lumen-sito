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
<nav class="st-nav" aria-label="Menu principale"><a href="/#servizi">Servizi</a><a href="/#settori">Per chi</a><a href="/autori/">Autori</a><a href="/creator-desk/">Creator Desk</a><a class="btn btn-ink" href="/#contatto">Contattaci</a></nav>
</header>
<main id="contenuto">
{body}
</main>
<footer class="foot">
<div class="wrap cols">
<div class="stack" style="gap:12px"><a class="logo logo-foot st-logo" href="/" aria-label="Lumen Studio, home">{wordmark("#F7A8C8", label=False)}<i class="st-tg" aria-hidden="true"></i><span>studio</span></a><p style="margin:0">Ads, siti e newsletter per chi vende online.</p></div>
<div><h4>Servizi</h4><ul><li><a href="/#servizi">Campagne Meta Ads</a></li><li><a href="/#servizi">Google e Amazon Ads</a></li><li><a href="/#servizi">Siti e landing page</a></li><li><a href="/#servizi">Newsletter e automazioni</a></li><li><a href="/autori/">Ads per autori</a></li></ul></div>
<div><h4>Studio</h4><ul><li><a href="/#contatto">Contatti</a></li><li><a data-email href="#">Email</a></li><li><a href="https://ehilumen.com/">Lumen, la casa editrice</a></li></ul></div>
<div><h4>Aiuto</h4><ul><li><a href="https://ehilumen.com/privacy/">Privacy</a></li><li><a href="https://ehilumen.com/cookie/">Cookie</a></li><li><a href="#" data-open-cookie>Preferenze cookie</a></li></ul></div>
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

st_serv = [
    ("c-blu", "Campagne Meta Ads", "Facebook e Instagram per portare vendite o contatti.",
     ["Strategia, pubblico e messaggi da testare", "Creatività e testi delle inserzioni", "Pixel e conversioni impostati e verificati", "Ottimizzazione continua e report mensile"]),
    ("c-lime", "Google e Amazon Ads", "Per farti trovare da chi sta già cercando quello che vendi.",
     ["Ricerca delle parole chiave", "Campagne sulla rete di ricerca e Shopping", "Sponsored Products per chi vende su Amazon", "Controllo di costi e margini"]),
    ("c-bianco", "Siti e landing page", "Pagine veloci e chiare, costruite per convertire.",
     ["Landing per una campagna o un prodotto", "Siti vetrina e piccoli shop", "Testi, struttura e grafica", "Moduli, pixel e statistiche collegati"]),
    ("c-rosa", "Newsletter e automazioni", "Per vendere ancora a chi ti conosce già.",
     ["Impostazione della piattaforma email", "Sequenze di benvenuto e carrello abbandonato", "Newsletter periodiche", "Segmenti e report su aperture e vendite"]),
]
def st_card(c, i):
    cls, t, p, items = c
    li = "".join(f"<li>{x}</li>" for x in items)
    return f'<article class="st-row"><span class="st-n">0{i}</span><div><h3>{t}</h3><p>{p}</p></div><ul>{li}</ul></article>'
st_faq = [("Lavorate anche con attività piccole?", "Sì. Molti progetti partono da negozi online e attività con budget contenuti. Ti diciamo subito se il budget che hai in mente basta per avere risultati misurabili."),
          ("Quanto budget pubblicitario serve?", "Per un primo test significativo consigliamo almeno 300-600 € al mese di budget pubblicitario, pagato da te direttamente a Meta, Google o Amazon. Il nostro compenso è separato e definito prima di partire."),
          ("Garantite i risultati?", "No, e diffida di chi lo fa. Garantiamo un metodo, obiettivi misurabili concordati all’inizio e report chiari su cosa funziona e cosa no."),
          ("Quanto dura un incarico?", "Per le campagne proponiamo un primo periodo di test di 3 mesi, poi decidiamo insieme se continuare, cambiare budget o fermarsi. Siti, landing e automazioni sono progetti a preventivo."),
          ("Seguite anche autori e libri?", "Sì, con pacchetti a prezzo fisso per chi pubblica su Amazon KDP. Li trovi nella pagina Autori.")]
st_faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in st_faq)
st_form = '''<section class="mini-wrap" id="contatto"><div class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:10px">Parliamo del tuo progetto.</h2>
<p class="muted" style="margin:0 0 26px">Raccontaci cosa vendi e dove vuoi arrivare. Rispondiamo entro due giorni lavorativi con una prima analisi e una proposta.</p>
<form class="form" data-form="studio" data-ok="Grazie! Abbiamo ricevuto la richiesta: ti rispondiamo entro due giorni lavorativi." novalidate>
<input type="hidden" name="tipo" value="studio"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Nome e cognome<input name="nome" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Sito, negozio o link Amazon<input name="sito" required placeholder="https://"></label>
<label class="field">Settore<select name="settore"><option>E-commerce</option><option>Attività o servizi</option><option>Autore o editore</option><option>Altro</option></select></label>
<label class="field">Servizio che ti interessa<select name="servizio"><option>Campagne Meta Ads</option><option>Google o Amazon Ads</option><option>Sito o landing page</option><option>Newsletter e automazioni</option><option>Pacchetto per autori</option><option>Più servizi insieme</option><option>Non lo so ancora</option></select></label>
<label class="field">Budget pubblicitario mensile previsto<select name="budget"><option>Meno di 300 €</option><option>300-600 €</option><option>600-1.500 €</option><option>Oltre 1.500 €</option><option>Non lo so ancora</option></select></label>
<label class="field full">Raccontaci il progetto<textarea name="note" placeholder="Cosa vendi, a chi, cosa hai già provato e cosa vorresti ottenere"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="https://ehilumen.com/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia la richiesta</button><p class="form-msg" role="status"></p></div>
</form>
</div></section>'''

st_home = f'''<section class="hx3"><div class="wrap hd"><div class="hd-txt">
<p class="st-lab">lumen studio · marketing per chi vende online</p>
<h1 class="h hx-h1">Più clienti per il tuo negozio online, <span class="hd-b">senza sprecare budget.</span></h1>
<p class="lead">Campagne pubblicitarie, siti, landing page e newsletter per e-commerce e attività che vendono online. Gli stessi strumenti che usiamo ogni giorno per vendere i prodotti di Lumen, la nostra casa editrice.</p>
<div class="hx-btns"><a class="btn btn-ink" href="#contatto">Parliamo del tuo progetto</a><a class="btn btn-line" href="#servizi">Vedi i servizi</a></div>
</div>
<aside class="hd-box"><span class="hx3-giant" aria-hidden="true">ADS</span><p class="hd-k">Cosa facciamo</p><ul><li>Meta Ads</li><li>Google Ads</li><li>Amazon Ads</li><li>Siti e landing page</li><li>Newsletter e automazioni</li></ul><a href="#servizi">Vedi i servizi →</a></aside>
</div></section>

<section class="st-points"><div class="wrap">
<div><b>01</b><span>Partiamo dai numeri: margine, costo per cliente, obiettivo</span></div>
<div><b>02</b><span>Budget pubblicitario pagato da te, sempre sotto controllo</span></div>
<div><b>03</b><span>Ads, sito ed email seguiti da un unico team</span></div>
<div><b>04</b><span>Report chiari, senza gergo</span></div>
</div></section>

<section class="st-dark" id="servizi"><div class="wrap">
<p class="st-lab st-lab-rosa">servizi</p>
<h2 class="h h-l" style="margin:14px 0 12px">Tutto quello che serve per vendere online.</h2>
<p style="margin:0 0 34px;max-width:46em;color:#B9AFB3">Puoi scegliere un solo servizio o metterli insieme. Prezzi su preventivo, dopo una prima analisi gratuita del tuo progetto.</p>
<div class="st-rows">{"".join(st_card(c, i) for i, c in enumerate(st_serv, 1))}</div>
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
<div class="step c-bianco"><h3>E-commerce</h3><p>Negozi online che vogliono più vendite a un costo sostenibile, su Meta, Google o Amazon.</p></div>
<div class="step c-bianco"><h3>Attività e servizi</h3><p>Studi, professionisti e attività che cercano richieste di contatto qualificate.</p></div>
<a class="step c-blu st-aut" href="/autori/" style="text-decoration:none"><h3>Autori ed editori</h3><p>Pacchetti a prezzo fisso per chi pubblica su Amazon KDP, da 390 €.</p><span style="font-weight:800;color:var(--lime)">Vedi i pacchetti →</span></a>
</div>
</div></section>

<section class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Come lavoriamo.</h2>
<div class="timeline">
<div><b>01</b><h3>Analisi</h3><p>Sito, prodotti, prezzi e numeri attuali. Capiamo dove si perdono clienti prima di spendere in pubblicità.</p></div>
<div><b>02</b><h3>Piano</h3><p>Obiettivo, budget e canali, con il costo massimo per cliente che puoi permetterti.</p></div>
<div><b>03</b><h3>Test</h3><p>Lanciamo poche campagne con messaggi diversi. Teniamo ciò che vende, spegniamo il resto.</p></div>
<div><b>04</b><h3>Crescita</h3><p>Report mensile, nuove creatività e decisioni chiare su dove investire.</p></div>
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
</section>'''
# Dati strutturati per Google: chi è lo Studio, cosa fa, domande frequenti.
st_org_ld = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Lumen Studio",
    "url": f"{STUDIO_DOMAIN}/", "logo": "https://ehilumen.com/assets/brand/apple-touch-icon.png",
    "description": "Agenzia di marketing digitale: campagne Meta Ads, Google Ads e Amazon Ads, siti, landing page e newsletter per e-commerce e attività che vendono online.",
    "areaServed": {"@type": "Country", "name": "Italia"}, "inLanguage": "it",
    "parentOrganization": {"@type": "Organization", "name": "Lumen", "url": "https://ehilumen.com/"},
    "knowsAbout": ["Meta Ads", "Facebook Ads", "Instagram Ads", "Google Ads", "Amazon Ads", "Landing page", "Email marketing", "E-commerce"]}, ensure_ascii=False)
st_faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in st_faq]}, ensure_ascii=False)
studio_page("/", "Lumen Studio · Meta Ads, Google Ads e siti per e-commerce",
            "Lumen Studio: campagne Meta Ads, Google Ads e Amazon Ads, siti, landing page e newsletter per e-commerce e attività che vendono online in Italia.", st_home,
            f'<script type="application/ld+json">{st_org_ld}</script>\n<script type="application/ld+json">{st_faq_ld}</script>\n')

# pagina autori: stessi pacchetti della pagina sul sito Lumen
st_autori = autori.replace('<a href="/" style="color:inherit">Home</a> / <a href="/per-autori/" style="color:inherit">Per autori e creator</a> / Ads per autori', '<a href="/" style="color:inherit">Lumen Studio</a> / Autori')
st_autori = st_autori.replace(f'href="{K_URL}"', f'href="https://ehilumen.com{K_URL}"').replace('href="/privacy/"', 'href="https://ehilumen.com/privacy/"')
studio_page("/autori/", "Amazon Ads e Meta Ads per autori · Lumen Studio",
            "Campagne Amazon Ads e Meta Ads per autori indipendenti su Amazon KDP: check della scheda, pacchetti chiari e report senza gergo. Da 390 €.", st_autori,
            '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Service", "name": "Amazon Ads e Meta Ads per autori",
                "serviceType": "Pubblicità per libri self-publishing", "url": f"{STUDIO_DOMAIN}/autori/", "areaServed": {"@type": "Country", "name": "Italia"},
                "provider": {"@type": "ProfessionalService", "name": "Lumen Studio", "url": f"{STUDIO_DOMAIN}/"},
                "offers": {"@type": "Offer", "price": "390", "priceCurrency": "EUR"}}, ensure_ascii=False) + '</script>\n')

studio_page("/creator-desk/", "Creator Desk · Gestionale per creator | Lumen Studio", "Calendario, collaborazioni, spese e media kit in un gestionale personale per creator. Download per computer a 29,70 €, senza abbonamento.", "<section class=\"wrap deskhero\"><div><span class=\"st-lab\">CREATOR DESK &nbsp; / &nbsp; 01</span>\n<h1>Il tuo lavoro<br>da creator,<br><em>in ordine.</em></h1>\n<p>Dal primo «Ti va di collaborare?» al bonifico. Organizza i contenuti, ricorda le consegne e controlla chi deve ancora pagarti.</p>\n<a class=\"btn btn-ink\" href=\"#acquista\">Scopri Creator Desk · 29,70 € ↓</a>\n<p class=\"fine\">Una volta sola. Sul tuo computer, anche offline.</p></div>\n<div class=\"sample\"><small>ESEMPIO &nbsp; / &nbsp; MERCOLEDÌ 12</small><h2>Ciao, Ale.</h2><div class=\"fig\"><b>180 €<small>Incassato</small></b><b>90 €<small>Da ricevere</small></b></div><h3>Da tenere a mente</h3><p><time>12</time> Consegna Reel skincare</p><p><time>14</time> Pubblica la guida a Milano</p><p><time>18</time> Saldo campagna beauty</p></div></section>\n<section class=\"wrap\"><h2>Una collaborazione, dall’inizio alla fine.</h2><div class=\"cards\">\n<article><small>01 / ACCORDI</small><h3>Ti scrive un brand.</h3>Salva contatto, compenso, scadenze, revisioni e diritti d’uso. Se lo scambio è in prodotti, annotalo a parte.</article>\n<article><small>02 / CALENDARIO</small><h3>Devi girare un video.</h3>Parti dal brief e crea una scheda con data, canale e idea. Scegli fra 50 tracce e 30 aperture per rompere il ghiaccio.</article>\n<article><small>03 / CONTI</small><h3>È arrivato il saldo?</h3>Confronta incassi e costi per mese. Vedi i pagamenti scaduti e scarica le tabelle in CSV.</article></div>\n<p>In più, crea un media kit con le tue foto e i tuoi progetti, salvalo in PDF e personalizza quattro modelli di Storie verticali.</p></section>\n<section class=\"wrap buy\" id=\"acquista\"><div><small>LUMEN STUDIO / LICENZA PERSONALE</small><h2>Creator Desk</h2><p>29,70 € totali · Pagamento unico con carta su Stripe. Nessuna spedizione o rinnovo.</p><p>Ricevi un file HTML da scaricare dopo il pagamento, con link anche via email. Aprilo da computer in un browser aggiornato con JavaScript e archiviazione locale. Consigliamo Chrome.</p></div>\n<div><p>I dati restano nel browser scelto. Prima di cambiare dispositivo, spostare il file o cancellare i dati del browser, scarica il backup JSON. Nessuna sincronizzazione cloud. Il registro è organizzativo e non emette fatture.</p>\n<form method=\"post\" action=\"/api/creator-desk\"><label><input type=\"checkbox\" required name=\"accept\" value=\"yes\"> Ho letto le <a href=\"#condizioni\">condizioni di vendita</a> e l’<a href=\"https://ehilumen.com/privacy/\" target=\"_blank\" rel=\"noopener\">informativa privacy</a>. Richiedo la fornitura immediata del contenuto digitale e riconosco che, con l’inizio della fornitura, perderò il diritto di recesso.</label><button class=\"btn btn-ink\" type=\"submit\">Acquista per 29,70 € ↗</button></form></div></section>\n<section class=\"wrap terms\" id=\"condizioni\"><h2>Prima dell’acquisto</h2><p>Venditore: Lumen Studio di Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia, Italia. Tel. 3315949004, ciao@ehilumen.com. Creator Desk 1.0, licenza individuale per uso anche professionale. Prezzo totale 29,70 € una tantum. Dopo il pagamento ricevi via email e sulla pagina di conferma un link personale per scaricare il file HTML. Conservane una copia. Richiede computer, browser moderno con JavaScript e memoria locale. Salva periodicamente il backup JSON. Nessun servizio cloud o abbonamento. Puoi usare e condividere i materiali che crei, senza rivendere o distribuire il software. Per i consumatori il termine di recesso è di 14 giorni dalla conclusione del contratto. Con la tua richiesta espressa di esecuzione immediata e la tua accettazione della perdita del diritto, il recesso viene meno all’inizio della fornitura digitale. Fino a quel momento puoi scrivere a ciao@ehilumen.com indicando nome, ordine, data e volontà di recedere. Resta ferma la garanzia legale di conformità, inclusi i rimedi previsti dalla legge. Per assistenza e reclami contatta il venditore.</p><p>Per problemi tecnici o richieste relative all’ordine, scrivi dall’indirizzo usato per il pagamento indicando la data. Non inviare dati della carta. Per gestire pagamento e consegna utilizziamo Stripe e Brevo. Registriamo i dati necessari all’ordine e all’assistenza separatamente dai dati che inserisci nel gestionale. L’acquisto non ti iscrive alla newsletter.</p></section>\n", extra="<style>\n.deskhero,.buy{display:grid;grid-template-columns:1.12fr 1fr;gap:6%;align-items:center;padding-block:75px}\n.deskhero h1{font:900 clamp(58px,7vw,108px)/.93 Gabarito,sans-serif;letter-spacing:-.055em;margin:28px 0}.deskhero em{font-style:normal;background:#f7a8c8;border-radius:20px;padding:0 12px}\n#contenuto p{font-size:19px;line-height:1.45;margin:22px 0}#contenuto h2{font:850 clamp(33px,4vw,60px)/1 Gabarito,sans-serif;letter-spacing:-.04em;margin:18px 0}#contenuto h3{font:800 25px/1.1 Gabarito,sans-serif;margin:19px 0}\n#contenuto small{font:600 13px monospace;display:block}.sample{background:#fffaf6;box-shadow:12px 16px #2b4bf2;transform:rotate(2deg);padding:8%;border-radius:34px;margin:12px 20px 30px 0}.fig,.cards{display:grid;grid-template-columns:1fr 1fr;gap:13px}.fig b,.cards article{background:#d6f27e;border-radius:20px;padding:20px}.fig b{font:850 32px Gabarito,sans-serif}.fig b+b,.cards article:nth-child(2){background:#f7a8c8}.sample time{background:#1f1a1c;color:white;border-radius:12px;padding:6px;margin-right:8px}.cards{grid-template-columns:repeat(3,1fr)}.cards article{padding:30px;font-size:18px}.cards article:last-child{background:#2b4bf2;color:white}.buy{margin-block:50px;background:#fff;border-radius:30px;padding:5%;gap:5%}.buy button{margin-top:22px}.buy input{width:20px;height:20px;vertical-align:middle}.terms{padding-bottom:50px}#contenuto .terms p,#contenuto .fine{font-size:16px}\n@media(max-width:760px){.deskhero,.buy,.cards{grid-template-columns:1fr;gap:18px}.deskhero{padding-block:35px}.fig b{padding:11px;font-size:24px}.sample{padding:6%}.sample p{font-size:16px!important}.buy{padding:24px}.st-top{flex-wrap:wrap}}\n</style>\n")

# File di servizio dello Studio: il middleware serve /robots.txt e /sitemap.xml di studio.ehilumen.com da questa cartella.
open(os.path.join(ROOT, "studio", "robots.txt"), "w").write(f"User-agent: *\nDisallow: /api/\nSitemap: {STUDIO_DOMAIN}/sitemap.xml\n")
open(os.path.join(ROOT, "studio", "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{STUDIO_DOMAIN}{p}</loc></url>" for p in STUDIO_PAGES) + '</urlset>\n')
