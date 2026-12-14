#!/usr/bin/env python3
"""Genera le pagine statiche del sito lumen in ./site.
Uso: python3 build.py   (nessuna dipendenza esterna)
Per cambiare testi o prodotti modifica questo file e rilancialo;
per pagamenti, moduli e pixel modifica site/assets/js/config.js."""
import os, json, datetime, hashlib

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
DOMAIN = "https://lumen-sito.pages.dev"   # sostituisci con il dominio vero (serve a sitemap e anteprime social)

def ver(rel):
    """Versione del file per forzare il browser a scaricare quella nuova dopo una modifica."""
    return hashlib.md5(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:8]

SPARK = 'M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z'
def spark(color="#2B4BF2", size=16, extra=""):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" {extra}><path d="{SPARK}" fill="{color}"/></svg>'

def ph(label, cls="sq", img=None, bg="#F2ECE4", r=None, alt=""):
    """Segnaposto foto: se esiste /assets/img/<img> la mostra, altrimenti resta l'etichetta."""
    style = f"--bg:{bg}" + (f";--r:{r}" if r else "")
    im = f'<img src="/assets/img/{img}" alt="{alt}" loading="lazy" onerror="this.remove()">' if img else ""
    return f'<figure class="ph {cls}" style="{style}"><span>{label}</span>{im}</figure>'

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
<meta property="og:image" content="{DOMAIN}/assets/img/og.jpg">
<meta name="theme-color" content="#FFF8F2">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/Gabarito.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v={ver("assets/css/style.css")}">
</head>'''

NAV = [("/linee/giochi/", "Giochi"), ("/matrimonio/", "Matrimonio"), ("/collab/", "Collab"), ("/chi-siamo/", "Chi siamo")]

def header(path):
    items = "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    return f'''<a class="bar" href="/prodotti/caso-chiuso/">Drop 01 · Caso Chiuso è qui ✦ scoprilo</a>
<header class="wrap top">
<a class="logo" href="/" aria-label="lumen, home"><span class="wm">lumen</span>{spark()}</a>
<nav class="nav" aria-label="Menu principale">{items}<a class="btn btn-ink" href="/prodotti/caso-chiuso/">Compra ora</a></nav>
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
    return f'''<section class="bg-blu"><div class="wrap center" style="max-width:820px">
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

# ---------------- HOME ----------------
home = f'''<section class="wrap center hero">
<span class="hand" style="font-size:34px;color:var(--cobalto);transform:rotate(-3deg)">ciao, siamo lumen ✿</span>
<h1 class="h h-xl" style="max-width:1100px">cose di carta, fatte a più mani.</h1>
<p class="lead">Agende, libri, adesivi e piccole cose belle, disegnate insieme ad artisti e creativi. Da usare, regalare e far vedere a tutti.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center">
<a class="btn btn-blu" href="/prodotti/caso-chiuso/">Vai allo shop</a>
<a class="btn btn-rosa" href="/collab/">Sei un'artista? Scrivici</a>
</div>
<p class="trust">Tirature limitate · Firmate dagli artisti · Pensate per essere regalate</p>
</section>
<div class="reels" aria-label="Foto della community">
<div class="reel">{ph("Video cliente","p916","ugc-1.jpg","#FFD6E8","0")}<span class="cap">“[frase del cliente]”</span></div>
<div class="reel">{ph("Unboxing","p916","ugc-2.jpg","#D9E0FF","0")}<span class="note hand">aprimi!</span></div>
<div class="reel"><img src="/assets/img/{P["cover"]}" alt="Copertina di Caso Chiuso" style="width:100%;height:100%;object-fit:cover"><span class="tag">drop 01 · giochi</span></div>
<div class="reel">{ph("Artista al lavoro","p916","ugc-3.jpg","#EEFBC9","0")}<span class="tag">lumen × @[artista]</span></div>
<div class="reel">{ph("Agenda sulla scrivania","p916","ugc-4.jpg","#FFE0D2","0")}</div>
</div>
<div class="marquee" aria-hidden="true"><span>agende ✦ libri ✦ adesivi ✦ matrimonio ✦ cartoline ✦ collab ✦ agende ✦ libri ✦ adesivi ✦ matrimonio ✦ cartoline ✦ collab ✦</span><span>agende ✦ libri ✦ adesivi ✦ matrimonio ✦ cartoline ✦ collab ✦ agende ✦ libri ✦ adesivi ✦ matrimonio ✦ cartoline ✦ collab ✦</span></div>

<section class="wrap">
<div class="row-head"><h2 class="h h-l">le linee</h2><span class="hand" style="font-size:30px;color:var(--cobalto)">pochi pezzi, fatti bene ✿</span></div>
<div class="grid">
<a class="card c-blu" href="/prodotti/caso-chiuso/"><img src="/assets/img/{P["cover"]}" alt="Copertina di Caso Chiuso" style="width:100%;aspect-ratio:1;object-fit:cover;border-radius:18px"><div class="body"><span class="lab" style="color:var(--lime)">Giochi · disponibile</span><h3 class="h h-s">Caso Chiuso</h3><p>200 enigmi gialli per allenare la mente.</p><span class="go">{eur(P["price"])} · Scopri →</span></div></a>
<a class="card c-ink" href="/matrimonio/">{ph("Foto guestbook","sq","linea-matrimonio.jpg","#3A3734")}<div class="body"><span class="lab" style="color:var(--gomma)">Nuova linea</span><h3 class="h h-s">Matrimonio</h3><p>Guestbook, segnaposto, menù e adesivi per bomboniere.</p><span class="go">Scopri la linea →</span></div></a>
<a class="card c-rosa" href="/linee/agende/">{ph("Foto agenda","sq","linea-agende.jpg","#FFD6E8")}<div class="body"><span class="lab">In arrivo</span><h3 class="h h-s">Agende</h3><p>Copertine d'artista, interni pensati per tutti i giorni.</p><span class="go">Avvisami →</span></div></a>
<a class="card c-lime" href="/linee/adesivi/">{ph("Foto adesivi","sq","linea-adesivi.jpg","#EEFBC9")}<div class="body"><span class="lab">In arrivo</span><h3 class="h h-s">Adesivi</h3><p>Fogli e sticker singoli, per agende, laptop e borracce.</p><span class="go">Avvisami →</span></div></a>
</div>
</section>

<section class="bg-rosa"><div class="wrap">
<div class="row-head"><div class="stack" style="gap:8px"><h2 class="h h-l">visti da voi</h2><p style="margin:0;font-size:19px">Le vostre foto sono la parte più bella di lumen.</p></div><span class="btn btn-ink" style="pointer-events:none">Taggaci con #lumenamano</span></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:14px">
{"".join(f'<div class="stack" style="gap:8px">{ph(l,"p45",f"voi-{i+1}.jpg",b)}<span style="font-size:14px;font-weight:700">@[utente]</span></div>' for i,(l,b) in enumerate([("Foto cliente","#FFD6E8"),("Flat lay","#D9E0FF"),("Regalo scartato","#EEFBC9"),("Gioco in famiglia","#FFE0D2"),("Adesivi sul laptop","#FFF8F2")]))}
</div></div></section>

<section class="wrap split">
<div class="stack">
<div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px"><span class="wm" style="font-size:clamp(46px,8vw,64px)">lumen</span><span class="hand" style="font-size:clamp(40px,7vw,56px);color:var(--cobalto);transform:rotate(-4deg)">matrimonio</span></div>
<h2 class="h h-l">il vostro sì, su carta.</h2>
<p class="lead">Guestbook da sfogliare negli anni, segnaposto e menù coordinati, adesivi per le bomboniere. Disegnati con artisti e personalizzati con i vostri nomi.</p>
<a class="btn btn-ink" href="/matrimonio/" style="align-self:flex-start">Scopri la linea sposi</a>
</div>
<div class="gallery">{ph("Tavolo degli sposi","p45","matrimonio-1.jpg","#FBE3EC")}{ph("Guestbook aperto","p45","matrimonio-2.jpg","#E3E8FF")}</div>
</section>

<section class="bg-ink"><div class="wrap stack" style="gap:36px">
<div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:18px"><span class="wm" style="font-size:clamp(64px,9vw,104px)">lumen</span><span class="h" style="font-size:64px;font-weight:600">×</span><span class="hand" style="font-size:clamp(80px,11vw,120px);line-height:.7;color:var(--lime)">te</span></div>
<p class="lead" style="color:#D8D3CC;max-width:720px">Illustratrici, grafici, creativi: lumen esiste per le collaborazioni. Tu porti il tuo segno, noi pensiamo a produzione, vendita e contenuti. Il tuo nome va sul prodotto, accanto al nostro.</p>
<a class="btn btn-rosa" href="/collab/" style="align-self:flex-start">Proponi una collab</a>
</div></section>
''' + newsletter()
pages.append(page("/", "lumen · cose di carta, fatte a più mani", "Agende, libri, adesivi e oggetti di carta disegnati insieme ad artisti e creativi. Tirature limitate, pensate per essere regalate.", home, "home"))

# ---------------- PRODOTTO ----------------
specs = "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in P["specs"])
pdp = f'''<section class="wrap" style="padding-top:32px">
<p style="margin:0 0 24px;font-size:14px"><a href="/">Home</a> / <a href="/linee/giochi/">Giochi</a> / {P["name"]}</p>
<div class="pdp" data-view-content="caso-chiuso" data-price="{P["price"]}">
<div class="gallery">
<div class="main"><img src="/assets/img/{P["cover"]}" alt="Copertina di Caso Chiuso: titolo nero su fondo giallo con una grande impronta digitale" width="935" height="1210"></div>
{ph("Pagina interna: Delitto in pianta","sq","caso-chiuso-interno-1.jpg","#E3E8FF")}
{ph("Il libro in mano","sq","caso-chiuso-mano.jpg","#FFE0D2")}
</div>
<div class="buy">
<span class="lab" style="color:var(--cobalto)">lumen giochi · drop 01</span>
<h1 class="h h-l">{P["name"]}</h1>
<p style="margin:0;font-size:20px;font-style:italic">{P["subtitle"]}</p>
<div class="price">{eur(P["price"])} <span style="font-family:Figtree;font-size:15px;font-weight:500;color:var(--muted);letter-spacing:0">IVA inclusa</span></div>
<p style="margin:0">{P["desc"]}</p>
<a class="btn btn-blu" data-buy="caso-chiuso" data-price="{P["price"]}" href="#" style="width:100%">Acquista</a>
<a class="btn btn-line" data-amazon="caso-chiuso" href="#" hidden style="width:100%">Preferisci Amazon? Compralo lì</a>
<div class="ship"><strong>Spedizione</strong><span>Stampato su richiesta e spedito tramite Amazon all'indirizzo che inserisci al pagamento. Consegna in <span class="todo">[X-Y]</span> giorni lavorativi in Italia.</span><span>Reso entro 14 giorni: <a href="/spedizioni-e-resi/">come funziona</a>.</span></div>
<table class="specs"><tbody>{specs}</tbody></table>
<div>
<details><summary>Che giochi ci sono dentro?</summary><p>60 Delitti in pianta (sistemi i sospettati sulla piantina e scopri chi era solo con la vittima), 40 sudoku "cassaforte", 25 interrogatori a griglia logica, 20 messaggi cifrati, 25 crucipuzzle, 15 labirinti, anagrammi e codici numerici.</p></details>
<details><summary>È adatto ai nonni?</summary><p>Sì: caratteri chiari, griglie ampie e tre livelli di difficoltà. È pensato anche per giocare insieme, nonni e nipoti.</p></details>
<details><summary>Posso regalarlo a qualcuno?</summary><p>Certo: al pagamento inserisci direttamente l'indirizzo della persona a cui vuoi farlo arrivare.</p></details>
</div>
</div>
</div>
</section>
''' + newsletter("vuoi il prossimo libro per primo?", "Iscriviti: anteprime dei prossimi drop e qualche enigma in regalo.")
pages.append(page("/prodotti/caso-chiuso/", "Caso Chiuso · 200 enigmi gialli | lumen", "Caso Chiuso: 200 enigmi gialli per allenare la mente, con il caso finale di Villa Ferri. Libro di giochi di logica per adulti e nonni.", pdp, "prodotto"))

# ---------------- LINEA GIOCHI ----------------
giochi = f'''<section class="wrap">
<div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px;margin-bottom:12px"><span class="wm" style="font-size:clamp(50px,9vw,72px)">lumen</span><span class="hand" style="font-size:clamp(44px,8vw,62px);color:var(--cobalto);transform:rotate(-4deg)">giochi</span></div>
<p class="lead" style="margin-bottom:40px">Libri di enigmi e giochi di logica per tutte le età, curati come romanzi: ognuno ha una storia che lo tiene insieme.</p>
<div class="grid">
<a class="card c-blu" href="/prodotti/caso-chiuso/"><img src="/assets/img/{P["cover"]}" alt="Copertina di Caso Chiuso" style="width:100%;aspect-ratio:1;object-fit:cover;border-radius:18px"><div class="body"><span class="lab" style="color:var(--lime)">Disponibile</span><h2 class="h h-s">Caso Chiuso</h2><p>{P["subtitle"]}.</p><span class="go">{eur(P["price"])} · Scopri →</span></div></a>
<div class="card c-lime">{ph("Prossimo libro","sq",None,"#EEFBC9")}<div class="body"><span class="lab">In preparazione</span><h2 class="h h-s">Il prossimo fascicolo</h2><p>Iscriviti alla newsletter per saperlo per primo.</p></div></div>
</div>
</section>''' + newsletter()
pages.append(page("/linee/giochi/", "Giochi · lumen", "Libri di enigmi e giochi di logica per tutte le età, firmati lumen.", giochi, "linea"))

for slug, name, color, text in [("agende", "agende", "var(--gomma)", "Agende e quaderni con copertine d'artista e interni pensati per l'uso di tutti i giorni."),
                                ("adesivi", "adesivi", "var(--lime)", "Fogli di adesivi e sticker singoli firmati dai nostri creativi, per agende, laptop e borracce.")]:
    body = f'''<section class="wrap center" style="padding-bottom:40px">
<span class="lab">In arrivo</span>
<div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px"><span class="wm" style="font-size:clamp(50px,9vw,72px)">lumen</span><span class="hand" style="font-size:clamp(44px,8vw,62px);color:var(--cobalto);transform:rotate(-4deg)">{name}</span></div>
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
<div class="gallery">{ph("Tavolo degli sposi","p45","matrimonio-1.jpg","#FBE3EC")}{ph("Segnaposto","p45","matrimonio-3.jpg","#F2ECE4")}{ph("Guestbook aperto","sq","matrimonio-2.jpg","#E3E8FF")}{ph("Adesivi bomboniere","sq","matrimonio-4.jpg","#EEFBC9")}</div>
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
<p class="muted" style="margin:0 0 28px">Rispondiamo entro <span class="todo">[X]</span> giorni lavorativi.</p>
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
<p class="lead">Ti abbiamo mandato la conferma via email. Quando arriva, se ti va, fai una foto e taggaci con <strong>#lumenamano</strong>: potresti finire sul sito.</p>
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
