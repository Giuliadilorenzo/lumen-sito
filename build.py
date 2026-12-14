#!/usr/bin/env python3
"""Genera le pagine statiche del sito lumen in ./site.
Uso: python3 build.py   (nessuna dipendenza esterna)
Per cambiare testi o prodotti modifica questo file e rilancialo;
per pagamenti, moduli e pixel modifica site/assets/js/config.js."""
import os, json, datetime, hashlib

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
DOMAIN = "https://ehilumen.com"
FREE_SHIPPING_DRAFT = 39
KAKEBO_URL = "/prodotti/kakebo-2027/"
KAKEBO_PRICE = 16.90

def ver(rel):
    """Versione del file per forzare il browser a scaricare quella nuova dopo una modifica."""
    return hashlib.md5(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:8]

SPARK = 'M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z'
def spark(color="#2B4BF2", size=16, extra=""):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" {extra}><path d="{SPARK}" fill="{color}"/></svg>'

PRODUCTS = {
    "caso-chiuso": {
        "name": "Caso Chiuso", "line": "giochi", "price": 13.99,
        "subtitle": "200 enigmi gialli per allenare la mente",
        "cover": "caso-chiuso-copertina.jpg",
        "desc": ("Una villa avvolta nella nebbia, un commendatore trovato senza vita, cinque ospiti che non possono andarsene. "
                 "Per scoprire il colpevole servono 200 casi da risolvere, dal più semplice al più astuto: delitti in pianta, "
                 "casseforti, interrogatori, messaggi cifrati, crucipuzzle e labirinti. Alla fine, il caso di Villa Ferri."),
        "specs": [("Formato", "21,6 × 27,9 cm, brossura"), ("Pagine", "246"), ("Giochi", "200 più il caso finale"),
                  ("Difficoltà", "tre livelli, con tutte le soluzioni"), ("Per chi", "per adulti, da soli o in compagnia")],
    }
}

def head(title, desc, path):
    site_schema = ""
    if path == "/":
        structured_data = {"@context": "https://schema.org", "@type": "WebSite", "name": "Lumen", "url": f"{DOMAIN}/"}
        site_schema = f'<script type="application/ld+json">{json.dumps(structured_data)}</script>\n'
    og_image = f'<meta property="og:image" content="{DOMAIN}/assets/img/og.jpg">\n' if path == "/prodotti/caso-chiuso/" else ""
    kakebo_style = ""
    if path in (KAKEBO_URL, "/linee/agende/"):
        css = "assets/css/kakebo.css"
        kakebo_style = f'<link rel="stylesheet" href="/{css}?v={ver(css)}">\n'
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
{og_image}<meta name="theme-color" content="#FFF8F2">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/Gabarito.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v={ver("assets/css/style.css")}">
{kakebo_style}{site_schema}</head>'''

NAV = [("/linee/giochi/", "Giochi"), ("/matrimonio/", "Matrimonio"), ("/collab/", "Collabora"), ("/chi-siamo/", "Chi siamo")]

def header(path):
    items = "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    product_link = ""
    if path in ("/linee/giochi/", "/prodotti/caso-chiuso/"):
        product_link = '<a class="btn btn-ink" href="/prodotti/caso-chiuso/">Scopri il libro</a>'
    elif path == KAKEBO_URL:
        product_link = '<a class="btn btn-ink" href="#novita">Avvisami al lancio</a>'
    shipping_label = f"Spedizione gratuita da {FREE_SHIPPING_DRAFT} € · in programma" if path == "/" else "Spedizioni e resi"
    return f'''<a class="bar" href="/spedizioni-e-resi/">{shipping_label}</a>
<header class="wrap top">
<a class="logo" href="/" aria-label="lumen, home"><span class="wm">lumen</span>{spark()}</a>
<nav class="nav" aria-label="Menu principale">{items}{product_link}</nav>
</header>'''

FOOTER = f'''<footer class="foot">
<div class="wrap cols">
<div class="stack" style="gap:12px"><a class="logo" href="/" style="color:#FFF8F2" aria-label="lumen, home"><span class="wm" style="font-size:40px">lumen</span>{spark("#F7A8C8", 13)}</a><p style="margin:0">Piccole idee, su carta.</p></div>
<div><h4>Le linee</h4><ul><li><a href="/linee/giochi/">Giochi</a></li><li><a href="/matrimonio/">Matrimonio</a></li><li><a href="/linee/agende/">Agende</a></li><li><a href="/linee/adesivi/">Adesivi</a></li></ul></div>
<div><h4>lumen</h4><ul><li><a href="/chi-siamo/">Chi siamo</a></li><li><a href="/collab/">Collabora con noi</a></li><li><a data-social="instagram" href="#">Instagram</a></li><li><a data-social="tiktok" href="#">TikTok</a></li><li><a data-email href="#">Email</a></li></ul></div>
<div><h4>Aiuto</h4><ul><li><a href="/spedizioni-e-resi/">Spedizioni e resi</a></li><li><a href="/termini-di-vendita/">Termini di vendita</a></li><li><a href="/privacy/">Privacy</a></li><li><a href="/cookie/">Cookie</a></li><li><a href="#" data-open-cookie>Preferenze cookie</a></li></ul></div>
</div>
<div class="wrap legal"><span>© {datetime.date.today().year} lumen · <span data-piva></span></span><span>Pagamenti sicuri con Stripe</span></div>
</footer>
<div class="cookie" role="dialog" aria-label="Preferenze cookie">
<p style="margin:0">Usiamo cookie tecnici per far funzionare il sito e, solo con il tuo consenso, cookie di marketing per misurare le nostre campagne. <a href="/cookie/">Dettagli</a></p>
<div class="acts"><button class="btn btn-lime" data-consent="si" type="button">Accetta</button><button class="btn btn-line" style="color:#FFF8F2;border-color:#FFF8F2" data-consent="no" type="button">Solo necessari</button></div>
</div>
<script src="/assets/js/config.js?v={ver("assets/js/config.js")}"></script>
<script src="/assets/js/main.js?v={ver("assets/js/main.js")}"></script>
</body>
</html>'''

def page(path, title, desc, body, key=""):
    html = head(title, desc, path) + f'\n<body data-page="{key}">\n' + header(path) + '\n<main id="contenuto">\n' + body + '\n</main>\n' + FOOTER
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    return path

def newsletter(title="il prossimo drop, prima di tutti",
               text="Ti scriviamo solo quando esce qualcosa di nuovo, con anteprima e sconto per chi c'era dall'inizio.",
               submit="Iscrivimi", success="Fatto! Ti scriviamo al prossimo drop."):
    return f'''<section class="bg-blu newsletter" id="novita"><div class="wrap center" style="max-width:820px">
<h2 class="h h-l">{title}</h2>
<p class="lead">{text}</p>
<form class="inline-form" data-form="newsletter" data-ok="{success}"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="sr" for="nl-email">La tua email</label>
<input id="nl-email" name="email" type="email" required placeholder="la-tua@email.it" autocomplete="email">
<button class="btn btn-lime" type="submit">{submit}</button>
<p class="form-msg" role="status" style="width:100%"></p>
</form>
<p style="margin:0;font-size:13px;opacity:.85">Iscrivendoti accetti la <a href="/privacy/" style="color:inherit">privacy policy</a>. Puoi cancellarti quando vuoi.</p>
</div></section>'''

def eur(x): return f"{x:.2f}".replace(".", ",") + " €"

pages = []
P = PRODUCTS["caso-chiuso"]

PRODUCT_URL = "/prodotti/caso-chiuso/"

def mini_case():
    return """<div class="mini-case">
<p class="lab">Mini-enigma di Lumen</p>
<h3 class="h h-m">Dov’è la chiave?</h3>
<p>È in uno di tre cassetti: blu, rosa o verde. Il blu è vuoto. Se fosse nel verde, il cassetto sarebbe aperto, ma è chiuso.</p>
<details><summary>Scopri la soluzione</summary><p>Nel cassetto rosa. Il blu è vuoto e il verde è chiuso: resta solo il rosa.</p></details>
</div>"""

# ---------------- HOME ----------------
home = f'''<section class="drop-hero wrap line-hero" aria-labelledby="titolo-home">
<div class="drop-copy stack">
<h1 class="h" id="titolo-home">Piccole idee, <em>su carta.</em></h1>
<p class="lead">Lumen è uno studio indipendente che crea libri, agende e altre cose di carta. Da leggere, da usare e da regalare.</p>
<div class="drop-actions"><a class="btn btn-blu" href="#linee">Esplora le linee</a><a href="/chi-siamo/" class="jump-link">Chi siamo</a></div>
</div>
<div class="drop-art" aria-hidden="true" style="display:grid;place-items:center;aspect-ratio:1.55">
<div style="display:flex;align-items:center;justify-content:center;gap:clamp(8px,2vw,24px)">
{spark("#F7A8C8", 54)}{spark("#2B4BF2", 140)}{spark("#D6F27E", 36)}
</div>
</div>
</section>
<section class="wrap collections" id="linee">
<div class="row-head"><h2 class="h h-l">Le linee di Lumen.</h2></div>
<div class="grid">
<a class="card" href="/linee/giochi/"><div class="body"><h3 class="h h-s">Giochi</h3><p>Giochi di carta per menti curiose.</p><span class="go">Esplora i giochi</span></div></a>
<a class="card c-rosa" href="/matrimonio/"><div class="body"><h3 class="h h-s">Matrimonio</h3><p>Agende e libri da sfogliare mentre preparate il vostro sì.</p><span class="go">Scopri le agende e i libri</span></div></a>
<a class="card" href="/linee/agende/"><div class="body"><h3 class="h h-s">Agende</h3><p>Copertine d’artista, pagine per tutti i giorni.</p><span class="go">Avvisami al lancio</span></div></a>
<a class="card c-lime" href="/linee/adesivi/"><div class="body"><h3 class="h h-s">Adesivi</h3><p>Piccole illustrazioni per le cose che usi ogni giorno.</p><span class="go">Avvisami al lancio</span></div></a>
</div>
</section>
<section class="bg-white" aria-labelledby="titolo-storia"><div class="wrap split">
<div class="stack">
<h2 class="h h-l" id="titolo-storia">Da una pagina a Lumen.</h2>
<p class="lead">Tutto è iniziato con il desiderio di fare un libro. Da quelle prime pagine sono nate altre idee da sfogliare, usare e regalare. È così che ha preso forma Lumen.</p>
<a class="jump-link" href="/chi-siamo/" style="align-self:flex-start">Leggi la storia di Lumen</a>
</div>
<div class="mini-case">
<h2 class="h h-m">Disegni, scrivi o inventi giochi?</h2>
<p>Mi piacerebbe conoscere il tuo lavoro e immaginare cosa potremmo creare insieme.</p>
<a class="jump-link" href="/collab/">Collabora con Lumen</a>
</div>
</div></section>
''' + newsletter("Il prossimo drop, prima di tutti.", "Una mail quando esce qualcosa di nuovo, con le anteprime di Lumen.")
pages.append(page("/", "Lumen | Libri, agende e progetti di carta", "Lumen è uno studio italiano indipendente che crea libri, agende, adesivi e progetti di carta per il matrimonio. Esplora le linee e scopri la storia di Lumen.", home, "home"))

# ---------------- PRODOTTO ----------------
specs = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in P["specs"])
pdp = f'''<section class="wrap product-intro">
<p class="crumb"><a href="/">Home</a> / <a href="/linee/giochi/">Giochi</a> / {P["name"]}</p>
<div class="pdp" data-view-content="caso-chiuso" data-price="{P["price"]}">
<div class="product-cover"><img src="/assets/img/{P["cover"]}" alt="Copertina di Caso Chiuso: titolo nero e impronta digitale su fondo giallo" width="935" height="1210" fetchpriority="high"></div>
<div class="buy">
<p class="lab">Lumen Giochi · Libro di enigmi</p>
<h1 class="h h-l">{P["name"]}</h1>
<p class="lead">{P["subtitle"]}. Da risolvere da soli o con qualcuno che vede gli indizi che ti sfuggono.</p>
<ul class="product-points"><li>200 enigmi e un caso finale ambientato a Villa Ferri</li><li>Tre livelli di difficoltà, con tutte le soluzioni</li><li>Griglie ampie e 246 pagine in brossura</li></ul>
<div class="price">{eur(P["price"])} <span>IVA inclusa</span></div>
<div class="purchase" id="acquista">
<a class="btn btn-blu" data-buy="caso-chiuso" data-price="{P["price"]}" data-buy-fallback="#novita" href="#novita">Avvisami quando posso acquistarlo</a>
<a class="btn btn-line" data-amazon="caso-chiuso" href="#" hidden>Vedi il libro su Amazon</a>
<a class="shipping-link" href="/spedizioni-e-resi/">Informazioni su spedizioni e resi</a>
</div>
</div>
</div>
</section>
<section class="wrap split proof">
<div class="stack"><h2 class="h h-l">Il caso di Villa Ferri.</h2><p class="lead">{P["desc"]}</p></div>
{mini_case()}
</section>
<section class="wrap product-details">
<h2 class="h h-m">Dentro il libro.</h2>
<div class="details-grid">
<table class="specs"><tbody>{specs}</tbody></table>
<div>
<details><summary>Che giochi ci sono?</summary><p>Delitti in pianta, sudoku cassaforte, interrogatori a griglia logica, messaggi cifrati, crucipuzzle, labirinti, anagrammi e codici numerici.</p></details>
<details><summary>Da quale livello posso iniziare?</summary><p>Puoi partire dagli enigmi più semplici o scegliere subito una sfida. Le griglie sono ampie, i livelli sono tre e trovi tutte le soluzioni nel libro.</p></details>
<details><summary>Posso regalarlo?</summary><p>Se acquisti dal sito, al pagamento puoi indicare l’indirizzo della persona che riceverà il libro.</p></details>
</div>
</div>
</section>
<a href="#acquista" class="mobile-buy btn btn-blu">Vai alla sezione acquisto</a>
''' + newsletter("Novità su Caso Chiuso.", "Lascia la tua email per ricevere notizie sul libro e sui prossimi giochi di Lumen.")
pages.append(page(PRODUCT_URL, "Caso Chiuso · 200 enigmi gialli | lumen", "Caso Chiuso: 200 enigmi gialli per allenare la mente, con il caso finale di Villa Ferri. Libro di giochi di logica per adulti, con tre livelli e soluzioni.", pdp, "prodotto"))

# ---------------- LINEA GIOCHI ----------------
giochi = f'''<section class="drop-hero wrap" aria-labelledby="titolo-giochi">
<div class="drop-copy stack">
<p class="lab">Lumen Giochi</p>
<h1 class="h" id="titolo-giochi">Hai fiuto da <em>detective?</em></h1>
<p class="lead"><strong>Caso Chiuso</strong> è il nostro primo libro. Tra messaggi cifrati, interrogatori e griglie di logica, hai 200 enigmi per mettere alla prova il tuo intuito.</p>
<div class="drop-actions"><a class="btn btn-blu" href="{PRODUCT_URL}">Scopri Caso Chiuso · {eur(P["price"])}</a><a href="#prova" class="jump-link">Prova un enigma</a></div>
</div>
<figure class="drop-art"><img src="/assets/img/lumen-enigmi.svg" alt="Due mani risolvono un enigma a penna, accanto a una tazza di caffè" width="1000" height="667" fetchpriority="high"></figure>
</section>
<div class="drop-facts" aria-label="In breve"><span>200 enigmi</span>{spark()}<span>3 livelli di difficoltà</span>{spark()}<span>Un caso finale a Villa Ferri</span></div>
<section class="wrap split proof" id="prova">
<div class="stack">
<p class="lab">Un assaggio del gioco</p>
<h2 class="h h-l">Parti da un indizio.</h2>
<p class="lead">Ti bastano un minuto e un po’ di intuito. Leggi, escludi le ipotesi e poi controlla la soluzione.</p>
<a class="jump-link" href="{PRODUCT_URL}">Scopri cosa c’è nel libro</a>
</div>
{mini_case()}
</section>
''' + newsletter("Quale sarà il prossimo caso?", "Iscriviti per conoscere i prossimi libri di Lumen Giochi.")
pages.append(page("/linee/giochi/", "Libri di enigmi e giochi di logica | Lumen Giochi", "Scopri i libri di enigmi di Lumen. Prova un mini-enigma gratuito e scopri Caso Chiuso, il libro con 200 giochi di logica e un mistero finale.", giochi, "linea"))

# ---------------- KAKEBO 2027 ----------------
KAKEBO_PREVIEWS = [
    ("piano", "Il piano del mese", "Fissa l’obiettivo, poi metti in fila entrate e spese fisse.",
     "Pagina del piano di gennaio, con spese fisse e riquadri per obiettivo e budget."),
    ("settimana", "Le spese della settimana", "Una riga per spesa, con le quattro categorie a colori.",
     "Pagina delle spese dal 4 al 7 gennaio, con un riquadro per ogni giornata."),
    ("bilancio", "Il bilancio mensile", "Raccogli i totali e confronta il risparmio effettivo con quello che avevi previsto.",
     "Tabella di bilancio di gennaio con riepilogo delle settimane e saldo."),
    ("anno", "Il riepilogo dell’anno", "Ritrova in un colpo d’occhio come sono andati tutti e dodici i mesi.",
     "Tabella del 2027 con entrate, spese fisse, variabili e risparmio per ogni mese."),
]
preview_links = "".join(
    f'<a href="#anteprima-{slug}">{name}</a>' for slug, name, detail, alt in KAKEBO_PREVIEWS
)
preview_pages = "".join(
    f"""<figure class="kakebo-preview-card" id="anteprima-{slug}">
<a class="kakebo-page-link" href="/assets/img/kakebo-2027-{slug}.svg" target="_blank" rel="noopener" aria-label="Apri {name.lower()} in una nuova scheda">
<img src="/assets/img/kakebo-2027-{slug}.svg" alt="{alt}" width="648" height="972" loading="lazy" decoding="async">
</a>
<figcaption><h3 class="h h-s">{name}</h3><p>{detail}</p></figcaption>
</figure>"""
    for slug, name, detail, alt in KAKEBO_PREVIEWS
)

kakebo_cover = """<img src="/assets/img/kakebo-2027-copertina.svg"
alt="Copertina blu del Kakebo 2027 di Lumen, con la scritta verde e uno scontrino illustrato."
width="800" height="1200" fetchpriority="high">"""

kakebo = f'''<section class="wrap kakebo-hero">
<div class="kakebo-intro stack">
<a class="kakebo-crumb" href="/linee/agende/">Lumen Agende</a>
<h1 class="h">Kakebo <span>2027.</span></h1>
<p class="kakebo-deck">Il quaderno dei conti di casa.</p>
<p class="lead">Ti è mai capitato di arrivare a fine mese e chiederti dove sono finiti i soldi? Il Kakebo ti aiuta a ricostruirlo, una spesa alla volta. Metti su carta le entrate, scegli quanto vorresti risparmiare e segui le tue spese lungo tutto il 2027.</p>
<p class="kakebo-price"><strong>{eur(KAKEBO_PRICE)}</strong><span>Prezzo previsto · In arrivo</span></p>
<div class="drop-actions">
<a class="btn btn-blu" href="#novita">Avvisami al lancio</a>
<a class="jump-link" href="#anteprima">Sfoglia l’anteprima</a>
</div>
</div>
<figure class="kakebo-cover">{kakebo_cover}</figure>
</section>
<div class="drop-facts" aria-label="Caratteristiche">
<span>Gennaio–dicembre 2027</span>{spark()}<span>196 pagine a colori</span>{spark()}<span>15,2 × 22,9 cm</span>
</div>
<section class="wrap kakebo-rhythm" aria-labelledby="metodo">
<div class="kakebo-section-head">
<h2 class="h h-l" id="metodo">Come si usa il Kakebo.</h2>
<p class="lead">Il metodo giapponese dei conti di casa, su carta. Puoi cominciare dal mese in cui sei e riprendere da dove vuoi se salti qualche giorno.</p>
</div>
<div class="grid kakebo-steps">
<div class="step"><h3>A inizio mese</h3><p>Scrivi quanto entra, sottrai le spese fisse e decidi quanto vuoi mettere da parte.</p></div>
<div class="step c-rosa"><h3>Durante il mese</h3><p>Appunta le spese e segnala la categoria. A fine settimana trovi lo spazio per i totali.</p></div>
<div class="step c-lime"><h3>A fine mese</h3><p>Fai il bilancio e rispondi alle quattro domande. Usa quello che hai osservato per il mese dopo.</p></div>
</div>
<ul class="kakebo-categories" aria-label="Le quattro categorie di spesa">
<li>Necessità</li><li>Optional</li><li>Cultura</li><li>Extra</li>
</ul>
</section>
<section class="kakebo-preview" id="anteprima" aria-labelledby="titolo-anteprima">
<div class="wrap">
<div class="kakebo-section-head">
<h2 class="h h-l" id="titolo-anteprima">Sfoglia alcune pagine.</h2>
<p class="lead">Dal piano del mese al riepilogo dell’anno. Scegli una pagina oppure scorri le anteprime.</p>
</div>
<nav class="kakebo-preview-links" aria-label="Pagine in anteprima">{preview_links}</nav>
<div class="kakebo-preview-rail" role="region" aria-label="Anteprima delle pagine del Kakebo" tabindex="0">{preview_pages}</div>
</div>
</section>
<section class="wrap split kakebo-faq" aria-labelledby="titolo-dettagli">
<div class="stack">
<h2 class="h h-l" id="titolo-dettagli">Cosa trovi nel quaderno.</h2>
<p class="lead">Oltre ai conti del mese, hai il calendario 2027, le scadenze dell’anno, gli obiettivi di risparmio e le pagine per abbonamenti, desideri e prestiti.</p>
</div>
<div>
<details><summary>È un quaderno cartaceo?</summary><p>Sì. Il formato previsto è 15,2 × 22,9 cm e l’interno ha 196 pagine a colori.</p></details>
<details><summary>Devo iniziare per forza a gennaio?</summary><p>Puoi aprirlo al mese in cui sei. Le pagine sono datate da gennaio a dicembre 2027.</p></details>
<details><summary>Quando potrò acquistarlo?</summary><p>Il Kakebo 2027 è in preparazione. Lascia la tua email per ricevere l’avviso quando sarà disponibile.</p></details>
</div>
</section>
''' + newsletter("Ti avviso quando esce.", "Iscriviti per sapere quando il Kakebo 2027 sarà disponibile.",
                  submit="Avvisami al lancio", success="Fatto! Ti scriveremo quando il Kakebo 2027 sarà disponibile.")
pages.append(page(KAKEBO_URL, "Kakebo 2027 | Quaderno dei conti di casa | Lumen",
                  "Kakebo 2027 di Lumen è il quaderno cartaceo dei conti di casa. Scopri 196 pagine a colori per pianificare il budget, seguire le spese e annotare il risparmio.", kakebo, "kakebo"))

# ---------------- AGENDE E ADESIVI ----------------
agende = f'''<section class="wrap kakebo-hero">
<div class="kakebo-intro stack">
<h1 class="h">Lumen <span>Agende.</span></h1>
<h2 class="h h-m">Kakebo 2027</h2>
<p class="lead">Il quaderno dei conti di casa. Dodici mesi per fare un piano, annotare le spese e capire quanto riesci a mettere da parte.</p>
<p class="kakebo-price"><strong>{eur(KAKEBO_PRICE)}</strong><span>Prezzo previsto · In arrivo</span></p>
<div class="drop-actions"><a class="btn btn-blu" href="{KAKEBO_URL}">Scopri il Kakebo 2027</a></div>
</div>
<figure class="kakebo-cover">{kakebo_cover}</figure>
</section>
''' + newsletter("Le novità di Lumen Agende.", "Iscriviti per ricevere le anteprime e gli aggiornamenti sulle agende Lumen.")
pages.append(page("/linee/agende/", "Agende e quaderni | Lumen Agende",
                  "Scopri Lumen Agende e il Kakebo 2027, il quaderno cartaceo per annotare le spese e seguire il bilancio di casa.", agende, "linea"))

adesivi_text = "Fogli di adesivi e sticker singoli firmati dai nostri creativi, per agende, laptop e borracce."
adesivi = f'''<section class="wrap center" style="padding-bottom:40px">
<span class="lab">In arrivo</span>
<h1 style="margin:0;display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px"><span class="wm" style="font-size:clamp(50px,9vw,72px)">lumen</span><span class="hand" style="font-size:clamp(44px,8vw,62px);color:var(--cobalto);transform:rotate(-4deg)">adesivi</span></h1>
<p class="lead">{adesivi_text} Stiamo scegliendo artisti e carte: lascia la tua email e sarai tra i primi a vederle.</p>
</section>''' + newsletter("avvisami quando escono le adesivi", "Una sola email al lancio, con l'anteprima e lo sconto per i primi.")
pages.append(page("/linee/adesivi/", "Adesivi · lumen", adesivi_text, adesivi, "linea"))

# ---------------- MATRIMONIO ----------------
matr = f'''<section class="wrap split">
<div class="stack">
<p class="lab" style="color:var(--cobalto);margin:0">Lumen Matrimonio</p>
<h1 class="h h-l">Agende e libri per il matrimonio.</h1>
<p class="lead">Ci sono mille cose da scegliere prima di dire sì. Ho pensato a un’agenda per rimetterle in ordine e a libri da sfogliare quando vi serve un’idea o un punto da cui partire.</p>
<a class="btn btn-blu" href="#richiesta" style="align-self:flex-start">Chiedi informazioni sulla linea sposi</a>
</div>
<div class="wedding-art" aria-hidden="true">{spark(size=104)}<span class="hand">sì.</span></div>
</section>
<section class="bg-white"><div class="wrap">
<h2 class="h h-m" style="margin-bottom:28px">Per i mesi prima del sì.</h2>
<div class="grid">
<div class="step c-rosa"><h3>Agende per il matrimonio</h3><p>Per raccogliere le idee, tenere insieme le scadenze e ritrovare le cose importanti.</p></div>
<div class="step c-lime"><h3>Libri e manuali</h3><p>Da consultare quando cercate uno spunto o avete bisogno di fare chiarezza sulla prossima scelta.</p></div>
</div></div></section>
<section class="wrap" id="richiesta" style="max-width:860px">
<h2 class="h h-m" style="margin-bottom:10px">Scrivetemi per la linea sposi.</h2>
<p class="muted" style="margin:0 0 28px">Ditemi a che punto siete e cosa vi sarebbe utile. Vi risponderò via email.</p>
<form class="form" data-form="matrimonio" data-ok="Grazie! Vi risponderò via email." novalidate>
<input type="hidden" name="tipo" value="matrimonio"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">I vostri nomi<input name="nomi" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Data del matrimonio, se la sapete<input name="data" type="date"></label>
<label class="field">Cosa vi interessa<select name="interesse"><option>Agenda per il matrimonio</option><option>Libro o manuale per il matrimonio</option><option>Vorremmo saperne di più</option></select></label>
<label class="field full">Cos’altro vi sarebbe utile?<textarea name="messaggio"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia la richiesta</button><p class="form-msg" role="status"></p></div>
</form>
</section>'''
pages.append(page("/matrimonio/", "Agende, libri e manuali per il matrimonio | Lumen", "Scopri la linea matrimonio di Lumen: agende per organizzare il matrimonio e libri e manuali da consultare durante i preparativi. Scrivi per informazioni.", matr, "matrimonio"))

# ---------------- COLLAB ----------------
collab = f'''<section class="bg-ink"><div class="wrap stack" style="gap:26px">
<h1 class="h h-l">Collabora con Lumen.</h1>
<p class="lead" style="color:#D8D3CC;max-width:720px">Cerco illustratrici, illustratori, designer, autrici e autori con cui creare libri, agende e adesivi. Se hai un’idea che vorresti vedere su carta, oppure vuoi farmi conoscere il tuo lavoro, scrivimi.</p>
<a class="btn btn-rosa" href="#proposta" style="align-self:flex-start">Proponi una collaborazione</a>
<div class="grid">
<div class="step c-blu"><h2 class="h h-s">Mi presenti il tuo lavoro</h2><p>Mandami il tuo portfolio o profilo e raccontami cosa ti piacerebbe creare.</p></div>
<div class="step c-man" style="color:var(--ink)"><h2 class="h h-s">Parliamo dell’idea</h2><p>Se il progetto si incastra con Lumen, ragioniamo insieme su formato, ruoli e condizioni.</p></div>
<div class="step c-lime" style="color:var(--ink)"><h2 class="h h-s">Le diamo forma</h2><p>Dalla prima bozza al prodotto, il tuo contributo avrà la tua firma.</p></div>
</div></div></section>
<section class="wrap" id="proposta" style="max-width:860px">
<h2 class="h h-m" style="margin-bottom:12px">Raccontami la tua idea.</h2>
<p class="muted" style="margin:0 0 24px">Bastano un link e poche righe. Puoi scrivermi anche se il progetto è ancora tutto da immaginare.</p>
<form class="form" data-form="collab" data-ok="Grazie! Ho ricevuto la tua proposta." novalidate>
<input type="hidden" name="tipo" value="collab"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Nome e cognome<input name="nome" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Portfolio o profilo social<input name="portfolio" required placeholder="https://"></label>
<label class="field">Cosa ti piacerebbe creare?<select name="prodotto"><option>Ho voglia di parlarne</option><option>Agenda</option><option>Adesivi</option><option>Libro o gioco</option><option>Altro</option></select></label>
<label class="field full">Parlami di te o del tuo progetto<textarea name="idea" required></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="/privacy/">privacy policy</a>.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia la proposta</button><p class="form-msg" role="status"></p></div>
</form>
</section>'''
pages.append(page("/collab/", "Collaborazioni per illustratori, designer e autori | Lumen", "Proponi una collaborazione con Lumen per creare libri, giochi, agende e adesivi. Invia il tuo portfolio e racconta la tua idea per un progetto su carta.", collab, "collab"))

# ---------------- CHI SIAMO ----------------
chi = f'''<section class="wrap split">
<div class="stack">
<p class="lab" style="color:var(--cobalto);margin:0">Ciao, sono Giulia.</p>
<h1 class="h h-l">Tutto è cominciato da una pagina.</h1>
<p class="lead">Mi piace quando una pagina ti rimane in testa anche dopo aver chiuso il libro. È la sensazione da cui sono partita quando ho immaginato Caso Chiuso, il mio primo libro.</p>
<p class="lead">Da quelle prime pagine mi è venuta voglia di inventare altre cose da tenere a portata di mano: un’agenda da riempire, un libro da regalare, una piccola illustrazione da incollare dove capita. A un certo punto, tutte quelle idee avevano bisogno di un nome. È nato Lumen.</p>
<p class="lead">Oggi mi piace immaginare dove finiranno quelle pagine: su un tavolo accanto al caffè, in fondo a una borsa o aperte sul comodino, mentre qualcuno si promette che leggerà soltanto un’altra pagina prima di dormire.</p>
<div class="drop-actions"><a class="btn btn-blu" href="/#linee">Esplora le linee di Lumen</a><a class="jump-link" href="/collab/">Crea qualcosa con me</a></div>
</div>
<div class="wedding-art" aria-hidden="true">{spark("#2B4BF2", 140)}</div>
</section>''' + newsletter()
pages.append(page("/chi-siamo/", "La storia di Lumen | Dai primi libri ai progetti di carta", "Scopri la storia di Giulia e di Lumen, lo studio indipendente nato dal desiderio di creare un libro e cresciuto con agende, adesivi e altre idee su carta.", chi, "chi"))

# ---------------- GRAZIE ----------------
grazie = '''<section class="wrap center" style="min-height:50vh;justify-content:center">
<span class="hand" style="font-size:40px;color:var(--cobalto)">grazie! ✿</span>
<h1 class="h h-l">ordine ricevuto.</h1>
<p class="lead">La conferma dell’ordine arriva via email. Buona indagine!</p>
<a class="btn btn-ink" href="/">Torna alla home</a>
</section>'''
pages.append(page("/grazie/", "Grazie per il tuo ordine · lumen", "Conferma d'ordine lumen.", grazie, "grazie"))

# ---------------- PAGINE LEGALI (bozze da completare e far verificare) ----------------
NOTE = '<p class="todo" style="padding:12px 14px;border-radius:12px">Bozza da completare e far verificare da un professionista prima della pubblicazione. Le parti tra parentesi quadre vanno sostituite.</p>'
legal = {
 "termini-di-vendita": ("Termini di vendita", [
  ("Chi vende", "Il venditore è [NOME E COGNOME / DITTA], con sede in [INDIRIZZO], P.IVA [NUMERO], email [EMAIL]."),
  ("Prodotti e prezzi", "I prezzi sono in euro e comprendono l'IVA. Le caratteristiche di ogni prodotto sono descritte nella relativa scheda."),
  ("Ordine e pagamento", "L'ordine si conclude con il pagamento tramite Stripe. Al termine ricevi un'email di conferma. [Indicare i metodi di pagamento accettati.]"),
  ("Consegna", "I prodotti vengono stampati su richiesta e spediti tramite Amazon o direttamente da noi all'indirizzo indicato. Tempi indicativi: [X-Y] giorni lavorativi. [Indicare paesi serviti e costi di spedizione.]"),
  ("Diritto di recesso", "Puoi recedere dall'acquisto entro 14 giorni dalla consegna, senza indicarne il motivo, scrivendo a [EMAIL]. [Indicare chi sostiene le spese di restituzione e i tempi di rimborso.] Il recesso non si applica ai prodotti personalizzati, come gli articoli della linea matrimonio realizzati su misura."),
  ("Garanzia legale", "Tutti i prodotti sono coperti dalla garanzia legale di conformità prevista dal Codice del Consumo."),
  ("Legge applicabile", "[Da completare con il professionista.]")]),
 "spedizioni-e-resi": ("Spedizioni e resi", [
  ("Spedizione gratuita in programma", f"Stiamo valutando la spedizione gratuita a partire da {FREE_SHIPPING_DRAFT} € di prodotti. La soglia è provvisoria e le condizioni saranno confermate prima di attivare l'offerta."),
  ("Come spediamo", "I libri vengono stampati su richiesta e spediti tramite Amazon all'indirizzo che inserisci al pagamento. Alcuni prodotti possono essere spediti direttamente da noi, con il nostro imballaggio."),
  ("Tempi e costi", "Italia: [X-Y] giorni lavorativi, [costo]. Altri paesi: [da definire]."),
  ("Regalo", "Puoi far arrivare il prodotto direttamente a un'altra persona: inserisci il suo indirizzo come indirizzo di spedizione."),
  ("Resi", "Hai 14 giorni dalla consegna per cambiare idea: scrivici a [EMAIL] e ti spieghiamo come restituire il prodotto. [Indicare spese di reso e tempi di rimborso.]"),
  ("Prodotto danneggiato", "Se il prodotto arriva rovinato, mandaci una foto entro [X] giorni e lo sostituiamo.")]),
 "privacy": ("Privacy policy", [
  ("Titolare del trattamento", "[NOME E COGNOME / DITTA], [INDIRIZZO], email [EMAIL]."),
  ("Dati raccolti", "Dati che ci fornisci nei moduli (nome, email, messaggio), dati d'ordine gestiti da Stripe per il pagamento e la spedizione, e, solo con il tuo consenso, dati di navigazione raccolti dal Meta Pixel."),
  ("Finalità e basi giuridiche", "Gestire ordini e richieste (esecuzione del contratto), inviare la newsletter (consenso), misurare le campagne pubblicitarie (consenso), adempiere agli obblighi di legge."),
  ("Fornitori", "Stripe (pagamenti), Amazon (stampa e spedizione), [servizio newsletter], [servizio moduli], Meta Platforms (solo con consenso), Cloudflare (hosting)."),
  ("Conservazione", "[Indicare i tempi per ogni tipo di dato.]"),
  ("I tuoi diritti", "Puoi chiedere accesso, rettifica, cancellazione, limitazione, portabilità e opporti al trattamento scrivendo a [EMAIL]. Puoi anche presentare reclamo al Garante per la protezione dei dati personali.")]),
 "cookie": ("Cookie policy", [
  ("Cookie tecnici", "Il sito usa solo la memoria del browser per ricordare la tua scelta sui cookie. Non servono consenso."),
  ("Cookie di marketing", "Solo se accetti, carichiamo il Meta Pixel per misurare l'efficacia delle nostre campagne su Facebook e Instagram."),
  ("Font e risorse", "I caratteri tipografici sono ospitati sul nostro sito: nessuna richiesta a servizi esterni per i font."),
  ("Cambiare idea", "Puoi modificare la tua scelta in qualsiasi momento dal link «Preferenze cookie» in fondo a ogni pagina.")])}
for slug, (title, secs) in legal.items():
    body = f'<section class="wrap"><div class="prose"><h1 class="h h-l">{title.lower()}</h1>{NOTE}' + "".join(f"<h2>{h}</h2><p>{t}</p>" for h, t in secs) + "</div></section>"
    pages.append(page(f"/{slug}/", f"{title} · lumen", f"{title} del sito lumen.", body, "legale"))

# ---------------- 404 ----------------
page("/404", "Pagina non trovata · lumen", "Pagina non trovata.", '''<section class="wrap center" style="min-height:50vh;justify-content:center"><span class="hand" style="font-size:40px;color:var(--cobalto)">ops</span><h1 class="h h-l">questa pagina si è persa.</h1><a class="btn btn-ink" href="/">Torna alla home</a></section>''', "404")

# ---------------- file di servizio ----------------
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nDisallow: /grazie/\nDisallow: /admin/\nDisallow: /api/\nSitemap: {DOMAIN}/sitemap.xml\n")
urls = "".join(f"<url><loc>{DOMAIN}{p}</loc></url>" for p in pages if p != "/grazie/")
open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
open(os.path.join(ROOT, "_headers"), "w").write("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  X-Frame-Options: SAMEORIGIN
/assets/*
  Cache-Control: public, max-age=86400
""")
open(os.path.join(ROOT, "assets/img/favicon.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="24" fill="#141414"/><path transform="translate(20 20) scale(.6)" d="{SPARK}" fill="#F7A8C8"/></svg>')
print(len(pages), "pagine generate")
open(os.path.join(ROOT, "_headers"), "a").write("""/admin/*
  X-Robots-Tag: noindex, nofollow
  Cache-Control: no-store
/api/*
  X-Robots-Tag: noindex
""")
