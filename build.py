#!/usr/bin/env python3
"""Genera le pagine statiche del sito lumen in ./site.
Uso: python3 build.py   (nessuna dipendenza esterna)
Per cambiare testi o prodotti modifica questo file e rilancialo;
per pagamenti, moduli e pixel modifica site/assets/js/config.js."""
import os, json, datetime, hashlib

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
DOMAIN = "https://ehilumen.com"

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
                  ("Difficoltà", "tre livelli, con tutte le soluzioni"), ("Per chi", "dagli adulti ai nonni, da soli o in compagnia")],
    }
}

def head(title, desc, path):
    og_image = f'<meta property="og:image" content="{DOMAIN}/assets/img/og.jpg">\n' if path == "/prodotti/caso-chiuso/" else ""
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
</head>'''

NAV = [("/linee/giochi/", "Giochi"), ("/matrimonio/", "Matrimonio"), ("/collab/", "Collab"), ("/chi-siamo/", "Chi siamo")]

def header(path):
    items = "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    promo = ""
    product_link = ""
    if path != "/":
        promo = '<a class="bar" href="/prodotti/caso-chiuso/">Caso Chiuso · Scopri il primo libro di Lumen</a>\n'
        product_link = '<a class="btn btn-ink" href="/prodotti/caso-chiuso/">Scopri il libro</a>'
    return f'''{promo}<header class="wrap top">
<a class="logo" href="/" aria-label="lumen, home"><span class="wm">lumen</span>{spark()}</a>
<nav class="nav" aria-label="Menu principale">{items}{product_link}</nav>
</header>'''

FOOTER = f'''<footer class="foot">
<div class="wrap cols">
<div class="stack" style="gap:12px"><a class="logo" href="/" style="color:#FFF8F2" aria-label="lumen, home"><span class="wm" style="font-size:40px">lumen</span>{spark("#F7A8C8", 13)}</a><p style="margin:0">Cose di carta, fatte a più mani.</p></div>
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

def newsletter(title="il prossimo drop, prima di tutti", text="Ti scriviamo solo quando esce qualcosa di nuovo, con anteprima e sconto per chi c'era dall'inizio."):
    return f'''<section class="bg-blu newsletter" id="novita"><div class="wrap center" style="max-width:820px">
<h2 class="h h-l">{title}</h2>
<p class="lead">{text}</p>
<form class="inline-form" data-form="newsletter" data-ok="Fatto! Ti scriviamo al prossimo drop."><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="sr" for="nl-email">La tua email</label>
<input id="nl-email" name="email" type="email" required placeholder="la-tua@email.it" autocomplete="email">
<button class="btn btn-lime" type="submit">Iscrivimi</button>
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
<h1 class="h" id="titolo-home">Cose di carta, <em>fatte a più mani.</em></h1>
<p class="lead">Libri da giocare, carta per il tuo matrimonio, agende e adesivi. Li progettiamo insieme ad artisti e creativi, per usarli ogni giorno o regalarli a qualcuno.</p>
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
<a class="card" href="/linee/giochi/"><div class="body"><h3 class="h h-s">Giochi</h3><p>Libri di enigmi per menti curiose.</p><span class="go">Esplora i giochi</span></div></a>
<a class="card c-rosa" href="/matrimonio/"><div class="body"><h3 class="h h-s">Matrimonio</h3><p>Guestbook, segnaposto e menù personalizzati.</p><span class="go">Scopri la linea</span></div></a>
<a class="card" href="/linee/agende/"><div class="body"><h3 class="h h-s">Agende</h3><p>Copertine d’artista, pagine per tutti i giorni.</p><span class="go">Avvisami al lancio</span></div></a>
<a class="card c-lime" href="/linee/adesivi/"><div class="body"><h3 class="h h-s">Adesivi</h3><p>Piccole illustrazioni per le cose che usi ogni giorno.</p><span class="go">Avvisami al lancio</span></div></a>
</div>
<div class="collab-link"><p>Sei un’artista o un creativo? Facciamo qualcosa insieme.</p><a class="jump-link" href="/collab/">Proponi una collab</a></div>
</section>
''' + newsletter("Il prossimo drop, prima di tutti.", "Una mail quando esce qualcosa di nuovo, con le anteprime di Lumen.")
pages.append(page("/", "lumen · cose di carta, fatte a più mani", "Lumen è un marchio di cose di carta, fatte a più mani. Scopri giochi, agende, adesivi e carta per matrimoni, disegnati insieme ad artisti.", home, "home"))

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
<details><summary>È adatto anche ai nonni?</summary><p>Le griglie sono ampie e gli enigmi sono divisi in tre livelli. Si può giocare anche insieme, nonni e nipoti.</p></details>
<details><summary>Posso regalarlo?</summary><p>Se acquisti dal sito, al pagamento puoi indicare l’indirizzo della persona che riceverà il libro.</p></details>
</div>
</div>
</section>
<a href="#acquista" class="mobile-buy btn btn-blu">Vai alla sezione acquisto</a>
''' + newsletter("Novità su Caso Chiuso.", "Lascia la tua email per ricevere notizie sul libro e sui prossimi giochi di Lumen.")
pages.append(page(PRODUCT_URL, "Caso Chiuso · 200 enigmi gialli | lumen", "Caso Chiuso: 200 enigmi gialli per allenare la mente, con il caso finale di Villa Ferri. Libro di giochi di logica per adulti e nonni.", pdp, "prodotto"))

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
pages.append(page("/linee/giochi/", "Giochi · lumen", "Libri di enigmi e giochi di logica per tutte le età, firmati lumen.", giochi, "linea"))

for slug, name, color, text in [("agende", "agende", "var(--gomma)", "Agende e quaderni con copertine d'artista e interni pensati per l'uso di tutti i giorni."),
                                ("adesivi", "adesivi", "var(--lime)", "Fogli di adesivi e sticker singoli firmati dai nostri creativi, per agende, laptop e borracce.")]:
    body = f'''<section class="wrap center" style="padding-bottom:40px">
<span class="lab">In arrivo</span>
<h1 style="margin:0;display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px"><span class="wm" style="font-size:clamp(50px,9vw,72px)">lumen</span><span class="hand" style="font-size:clamp(44px,8vw,62px);color:var(--cobalto);transform:rotate(-4deg)">{name}</span></h1>
<p class="lead">{text} Stiamo scegliendo artisti e carte: lascia la tua email e sarai tra i primi a vederle.</p>
</section>''' + newsletter(f"avvisami quando escono le {name}", "Una sola email al lancio, con l'anteprima e lo sconto per i primi.")
    pages.append(page(f"/linee/{slug}/", f"{name.capitalize()} · lumen", text, body, "linea"))

# ---------------- MATRIMONIO ----------------
matr = f'''<section class="wrap split">
<div class="stack">
<div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px"><span class="wm" style="font-size:clamp(46px,8vw,64px)">lumen</span><span class="hand" style="font-size:clamp(40px,7vw,56px);color:var(--cobalto);transform:rotate(-4deg)">matrimonio</span></div>
<h1 class="h h-l">il vostro sì, su carta.</h1>
<p class="lead">Guestbook da sfogliare negli anni, segnaposto e menù coordinati, adesivi per le bomboniere, l'agenda della sposa. Disegnati insieme ad artisti e personalizzati con i vostri nomi, i colori e la data.</p>
<div style="display:flex;flex-wrap:wrap;gap:10px"><span class="chip">Guestbook</span><span class="chip">Segnaposto</span><span class="chip">Menù</span><span class="chip">Adesivi bomboniere</span><span class="chip">Agenda della sposa</span></div>
<a class="btn btn-ink" href="#richiesta" style="align-self:flex-start">Richiedi il catalogo sposi</a>
</div>
<div class="wedding-art" aria-hidden="true">{spark(size=104)}<span class="hand">sì.</span></div>
</section>
<section class="bg-white"><div class="wrap">
<h2 class="h h-m" style="margin-bottom:28px">come funziona</h2>
<div class="grid">
<div class="step c-rosa"><span class="h" style="font-size:44px">1</span><h3>Ci raccontate il giorno</h3><p>Data, luogo, stile e cosa vi serve. Vi mandiamo il catalogo e le proposte.</p></div>
<div class="step c-lime"><span class="h" style="font-size:44px">2</span><h3>Scegliamo insieme</h3><p>Grafica, carta e personalizzazione. Vedete una bozza prima della stampa.</p></div>
<div class="step c-blu"><span class="h" style="font-size:44px">3</span><h3>Arriva tutto a casa</h3><p>Pronto per il grande giorno, con tempi concordati in anticipo.</p></div>
</div></div></section>
<section class="wrap" id="richiesta" style="max-width:860px">
<h2 class="h h-m" style="margin-bottom:10px">richiedi il catalogo sposi</h2>
<p class="muted" style="margin:0 0 28px">Raccontateci la vostra idea e vi rispondiamo via email con il catalogo.</p>
<form class="form" data-form="matrimonio" data-ok="Grazie! Vi scriviamo presto con il catalogo." novalidate>
<input type="hidden" name="tipo" value="matrimonio"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Nomi degli sposi<input name="nomi" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Data del matrimonio<input name="data" type="date"></label>
<label class="field">Numero di invitati<input name="invitati" type="number" min="1" inputmode="numeric"></label>
<label class="field full">Cosa vi interessa<select name="interesse"><option>Un po' di tutto</option><option>Guestbook</option><option>Segnaposto e menù</option><option>Adesivi per bomboniere</option><option>Agenda della sposa</option></select></label>
<label class="field full">Raccontateci il vostro giorno<textarea name="messaggio" placeholder="Stile, colori, location, idee..."></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia la richiesta</button><p class="form-msg" role="status"></p></div>
</form>
</section>'''
pages.append(page("/matrimonio/", "Matrimonio · guestbook, segnaposto e menù | lumen", "La linea matrimonio di lumen: guestbook, segnaposto, menù e adesivi per bomboniere disegnati con artisti e personalizzati per voi.", matr, "matrimonio"))

# ---------------- COLLAB ----------------
collab = f'''<section class="bg-ink"><div class="wrap stack" style="gap:36px">
<div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:18px"><span class="wm" style="font-size:clamp(64px,9vw,104px)">lumen</span><span class="h" style="font-size:64px;font-weight:600">×</span><span class="hand" style="font-size:clamp(80px,11vw,120px);line-height:.7;color:var(--lime)">te</span></div>
<h1 class="sr">Collabora con lumen</h1>
<p class="lead" style="color:#D8D3CC;max-width:720px">Illustratrici, grafici, creativi: lumen esiste per le collaborazioni. Tu porti il tuo segno, noi pensiamo a produzione, vendita e contenuti. Il tuo nome va sul prodotto, accanto al nostro.</p>
<div class="grid">
<div class="step c-blu"><span class="h" style="font-size:44px">1</span><h3>Ci scrivi</h3><p>Portfolio o profilo Instagram, e l'oggetto che sogni di disegnare.</p></div>
<div class="step c-man" style="color:var(--ink)"><span class="h" style="font-size:44px">2</span><h3>Lo progettiamo insieme</h3><p>Formato, carta, tiratura e condizioni della collaborazione.</p></div>
<div class="step c-lime" style="color:var(--ink)"><span class="h" style="font-size:44px">3</span><h3>Lo lanciamo con la tua firma</h3><p>Un drop dedicato e contenuti per i social di entrambi.</p></div>
</div></div></section>
<section class="wrap" style="max-width:860px">
<h2 class="h h-m" style="margin-bottom:28px">proponi una collab</h2>
<form class="form" data-form="collab" data-ok="Grazie! Guardiamo il tuo lavoro e ti rispondiamo." novalidate>
<input type="hidden" name="tipo" value="collab"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Nome e cognome<input name="nome" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Portfolio o Instagram<input name="portfolio" required placeholder="https://"></label>
<label class="field">Cosa ti piacerebbe creare<select name="prodotto"><option>Agenda</option><option>Adesivi</option><option>Libro</option><option>Linea matrimonio</option><option>Altro</option></select></label>
<label class="field full">Raccontaci la tua idea<textarea name="idea"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="/privacy/">privacy policy</a>.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia</button><p class="form-msg" role="status"></p></div>
</form>
</section>'''
pages.append(page("/collab/", "Collabora con lumen · artisti e creativi", "Sei un'illustratrice, un grafico o un creativo? Crea con lumen agende, adesivi e libri firmati con il tuo nome.", collab, "collab"))

# ---------------- CHI SIAMO ----------------
chi = f'''<section class="wrap split">
<div class="stack">
<span class="lab" style="color:var(--cobalto)">Chi siamo</span>
<h1 class="h h-l">lumen vuol dire luce.</h1>
<p class="lead">Siamo un piccolo marchio indipendente italiano. Il primo prodotto è nato come regalo per un nonno appassionato di gialli; da lì è venuta voglia di fare altre cose di carta, con altre mani.</p>
<p class="lead">Ci piacciono gli oggetti che si usano davvero, le illustrazioni che fanno sorridere e le collaborazioni in cui tutti ci mettono il nome.</p>
</div>
<div style="display:flex;justify-content:center"><svg width="300" height="300" viewBox="0 0 200 200" role="img" aria-label="Adesivo lumen: cose di carta, fatte a più mani"><circle cx="100" cy="100" r="96" fill="#D6F27E"/><path id="g2" d="M100,100 m-72,0 a72,72 0 1,1 144,0 a72,72 0 1,1 -144,0" fill="none"/><text font-family="Figtree, sans-serif" font-weight="800" font-size="16" letter-spacing="3" fill="#141414"><textPath href="#g2">LUMEN · COSE DI CARTA · FATTE A PIÙ MANI · </textPath></text><path d="M100 60C102 86 112 96 140 100C112 104 102 114 100 140C98 114 88 104 60 100C88 96 98 86 100 60Z" fill="#2B4BF2"/></svg></div>
</section>''' + newsletter()
pages.append(page("/chi-siamo/", "Chi siamo · lumen", "lumen è un piccolo marchio indipendente italiano di cose di carta, fatte insieme ad artisti e creativi.", chi, "chi"))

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
