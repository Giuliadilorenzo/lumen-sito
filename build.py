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

# ---- Marchio (studio "marchio-lumen-v1", file in site/assets/brand/) ----
# Palette ufficiale: cobalto #2B4BF2, nero #141414, crema #FFF8F2, lime #D6F27E, rosa #F7A8C8
import re as _re
_WM = open(os.path.join(ROOT, "assets/brand/lumen-wordmark-positivo.svg")).read()
WORDMARK_D = _re.search(r'<path d="([^"]+)" fill="#141414"', _WM).group(1)
_SM = open(os.path.join(ROOT, "assets/brand/lumen-bollino-nero.svg")).read()
SMERLO = _re.search(r'<g fill="#141414">(.*?)</g>', _SM).group(1)

def wordmark(spark_color="#2B4BF2", cls="wordmark", label=True):
    """Logotipo vero dello studio: lettere in currentColor, stellina nel colore indicato.
    Abbinamenti dello studio: su crema stellina cobalto, su cobalto stellina rosa, su nero stellina cobalto."""
    aria = 'role="img" aria-label="lumen"' if label else 'aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="43 -721 2942 735" {aria}><path d="{WORDMARK_D}" fill="currentColor"/>'
            f'<g transform="translate(2685 -721) scale(3)"><path class="wm-spark" d="{SPARK}" fill="{spark_color}"/></g></svg>')

def bollino(fill="#2B4BF2", inner="", cls="bollino", size=None):
    """Bollino smerlato dello studio, con dentro testo o un'icona."""
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    return (f'<span class="{cls}"{st}><svg viewBox="0 0 1000 1000" aria-hidden="true"><g fill="{fill}">{SMERLO}</g></svg>'
            f'<span class="bollino-in">{inner}</span></span>')

# Foto ambientate: (larghezza, altezza) del file grande; la versione "-800" è quella leggera per mobile
FOTO = {**{f"vita-{n}": (900, 1200) for n in ("vasca", "divano-rosso", "gelato", "vestiti")}, "vita-martini": (1600, 2398), "vita-giornale-lumen": (1100, 1375),
        "soft-sera": (2400, 1200), "beige-dentro-kakebo": (1080, 1350), "beige-dentro-lato": (1080, 1350), "beige-dentro-corea": (1080, 1350),
        "foto-regalo-shop": (1600, 900), "foto-regalo": (1600, 900),
        "foto-caffe-travertino": (1600, 900), "foto-kakebo-bar": (1100, 1375), "foto-kakebo-aperto": (1100, 1375),
        "foto-caffe-scontrini": (1100, 1375), "foto-kakebo-tavolo-v": (940, 1175),
        **{n: (1100, 1375) for n in ("foto-corea-caffe", "foto-corea-giorno", "foto-corea-passaporto", "foto-lato-a-settimana", "foto-lato-a-croissant", "foto-lato-a-scrivania", "foto-lato-b-serate", "foto-lato-b-divano")}}
def foto(name, alt, cls="photo", sizes="(max-width: 800px) 100vw, 50vw", eager=False):
    w, h = FOTO[name]
    small = 800 if w > h else 600
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{cls}" src="/assets/img/{name}.jpg" srcset="/assets/img/{name}-800.jpg {small}w, /assets/img/{name}.jpg {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}>')

# Scene 3D delle copertine vere (stile lifestyle, gennaio 2027): schede, catalogo e home.
SCENE = {"kakebo-2027": "beige-kakebo", "caso-chiuso": "beige-caso", "visualizzato-2347": "beige-visualizzato", "venerdi-1759": "beige-venerdi",
         "vostro-onore": "beige-vostro", "lato-a-lato-b": "beige-lato", "uno-due-tre-corea": "beige-corea"}
# Una parola per prodotto: cosa ci fai. Sta in alto sulla scheda, in home e nello shop.
VERBI = {"kakebo-2027": "conta", "lato-a-lato-b": "vivi", "uno-due-tre-corea": "parti", "caso-chiuso": "indaga", "visualizzato-2347": "sospetta",
         "venerdi-1759": "stacca", "vostro-onore": "giudica", "kakebo-in-due": "dividi", "vita-vera": "attacca"}
def verbo(pid): return f'<span class="verbo" aria-hidden="true">{VERBI[pid]}</span>'
def scena(pid, alt, hero=False):
    n = SCENE[pid]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<img class="scena" src="/assets/img/{n}.jpg" srcset="/assets/img/{n}-640.jpg 640w, /assets/img/{n}.jpg 1350w" '
            f'sizes="(max-width: 860px) {"100vw" if hero else "50vw"}, {"50vw" if hero else "25vw"}" width="1350" height="1688" alt="{alt}" {load}>')
# Titoli di sezione in minuscolo: cambia solo la prima lettera, i nomi propri restano.
NOMI = ("Kakebo", "Lato", "Uno,", "Caso", "Vostro", "Venerdì", "Visualizzato", "Google", "Marta", "Luca", "Villa", "Gennaio,", "Corea", "Foglio", "Vita", "Creator", "Lumen")
def titoli_minuscoli(html):
    def f(m):
        t = m[2]
        t = _re.sub(r'(?<=[.?!] )(?!%s)[A-ZÈ]' % "|".join(NOMI), lambda x: x[0].lower(), t)
        return m[1] + (t if t.startswith(NOMI) else t[0].lower() + t[1:])
    return _re.sub(r'(<h[123] (?:id="[^"]*" )?class="(?:[^"]* )?h(?: [^"]*)?"[^>]*>[«“]?)([^<]+)', f, html)

PRODUCTS = {
    "kakebo-2027": {
        "name": "Kakebo 2027", "line": "agende", "price": 17.90,
        # "in_arrivo" mostra la lista d'attesa; "attivo" mostra il pulsante Acquista (link Stripe in config.js)
        "stato": "attivo",
        "subtitle": "Il quaderno dei conti di casa",
        "cover": "kakebo-copertina.jpg",
        "desc": ("Il metodo giapponese per risparmiare, una spesa alla volta. Due minuti la sera per scrivere cosa hai speso, "
                 "un piano a inizio mese, le somme la domenica e quattro domande a fine mese. Niente app e niente fogli di calcolo: "
                 "solo carta, penna e un anno intero per vedere dove vanno i tuoi soldi."),
        "specs": [("Formato", "15,2 × 22,9 cm, brossura"), ("Pagine", "196, interamente a colori"), ("Periodo", "dal 1° gennaio al 31 dicembre 2027"),
                  ("Struttura", "12 mesi · 4 categorie · 4 domande"), ("Per chi", "chi vuole risparmiare senza app, da solo o in coppia")],
    },
    "caso-chiuso": {
        "name": "Caso Chiuso", "line": "giochi", "price": 13.99,
        "subtitle": "200 enigmi gialli per allenare la mente",
        "cover": "caso-chiuso-copertina.jpg",
        "desc": ("Una villa avvolta nella nebbia, un commendatore trovato senza vita, cinque ospiti che non possono andarsene. "
                 "Per scoprire il colpevole servono 200 casi da risolvere, dal più semplice al più astuto: delitti in pianta, "
                 "casseforti, interrogatori, messaggi cifrati, crucipuzzle e labirinti. Alla fine, il caso di Villa Ferri."),
        "specs": [("Formato", "21,6 × 27,9 cm, brossura"), ("Pagine", "246"), ("Giochi", "200 più il caso finale"),
                  ("Difficoltà", "tre livelli, con tutte le soluzioni"), ("Per chi", "per adulti, da soli o in compagnia")],
    },
    "visualizzato-2347": {
        "name": "Visualizzato alle 23:47", "line": "giochi", "price": 12.99,
        "subtitle": "50 enigmi d’amore moderno da risolvere con la logica",
        "cover": "visualizzato/copertina.jpg",
        "desc": ("Un like a una foto del 2019 alle due di notte. Una febbre che viene solo il sabato sera. Una nonna morta già tre volte quest’anno. "
                 "Cinquanta piccoli casi d’amore moderno: leggi le chat, controlla gli scontrini, incrocia gli orari e scopri chi mente. "
                 "Le soluzioni arrivano tutte alle 23:47."),
        "specs": [("Formato", "15,2 × 22,9 cm, brossura"), ("Pagine", "128, in bianco e nero"), ("Enigmi", "50, ognuno su doppia pagina"),
                  ("Difficoltà", "17 facili, 21 medi, 12 difficili"), ("Soluzioni", "in fondo al libro, spiegate passo per passo")],
    },
    "venerdi-1759": {
        "name": "Venerdì, 17:59", "line": "giochi", "price": 12.99,
        "subtitle": "50 enigmi in ufficio da risolvere con la logica",
        "cover": "venerdi-1759/copertina.jpg",
        "desc": ("Una lasagna sparita dal frigo. Un termostato a 16 gradi. Una riunione per allinearsi prima di allinearsi. "
                 "Cinquanta piccoli misteri d’ufficio: leggi le mail, controlla gli orari, incrocia le note spese e scopri chi mente. "
                 "Le soluzioni arrivano tutte di venerdì, alle 17:59."),
        "specs": [("Formato", "15,2 × 22,9 cm, brossura"), ("Pagine", "128, in bianco e nero"), ("Enigmi", "50, ognuno su doppia pagina"),
                  ("Difficoltà", "17 facili, 22 medi, 11 difficili"), ("Soluzioni", "in fondo al libro, spiegate passo per passo")],
    },
    "vostro-onore": {
        "name": "Vostro Onore, è stata lei", "line": "giochi", "price": 12.99,
        "subtitle": "Il libro gioco per mettere sotto processo le amiche",
        "cover": "vostro-onore/copertina.jpg",
        "desc": ("Ha detto “sto arrivando” ed era in doccia. Non aveva fame, poi ha mangiato le tue patatine. La tua felpa la indossa dal 2022. "
                 "Scegliete l’imputata, nominate una giudice, tirate fuori le prove e ascoltate la difesa. "
                 "Poi si sommano i punti e arriva la sentenza, con la sua pena."),
        "specs": [("Formato", "15,2 × 22,9 cm, brossura"), ("Pagine", "128, in bianco e nero"), ("Processi", "40, ognuno su doppia pagina, più 7 da scrivere voi"),
                  ("Giocatrici", "da 3 in su, circa 15 minuti a processo"), ("Dentro anche", "40 pene, codice dell’amicizia, mandati da mandare sul gruppo, diplomi")],
    },
    "lato-a-lato-b": {
        "name": "Lato A / Lato B", "line": "agende", "price": 16.99,
        "subtitle": "Agenda non datata a due facciate · edizione Vinile",
        "cover": "drop/agenda-lato-vinile-a.jpg",
        "desc": ("Un’agenda con due copertine e due inizi. Da un lato le cose da fare, dall’altro le cose da vivere: "
                 "quando vuoi cambiare lato, giri l’agenda. Non è datata, quindi parte quando la apri."),
        "specs": [("Formato", "14 × 21,6 cm, brossura"), ("Pagine", "208, a colori"), ("Periodo", "non datata: 12 mesi e 52 settimane da quando inizi"),
                  ("Lato A", "mesi, settimane su doppia pagina, scadenze, liste"), ("Lato B", "posti da provare, serate, i sì, outfit, desideri")],
    },
    "uno-due-tre-corea": {
        "name": "Uno, due, tre, Corea!", "line": "agende", "price": 13.99,
        "subtitle": "Diario di viaggio per la Corea del Sud",
        "cover": "corea/corea-copertina.jpg",
        "desc": ("Il diario per chi parte per la Corea, o la sogna da anni. Si prepara il viaggio, poi ogni giornata ha la sua doppia pagina: "
                 "dove sei stata, cosa hai comprato, cosa hai provato sulla pelle, cosa hai mangiato, con lo spazio per la striscia "
                 "da quattro scatti e il cerchio per il timbro del posto."),
        "specs": [("Formato", "14 × 21,6 cm, brossura"), ("Pagine", "128, a colori"), ("Giorni", "30, ognuno su doppia pagina"),
                  ("Dentro", "prima di partire, mappa dei timbri, foto, beauty, shopping e tech, voti, biglietti"), ("Per chi", "chi viaggia in Corea o ama la K-culture")],
    },
}

# Struttura a riquadri (gennaio 2027): un foglio di stile a parte, che non tocca /gennaio/ né il sito Marketing.
STRUTTURA_CSS = f'<link rel="stylesheet" href="/assets/css/struttura.css?v={ver("assets/css/struttura.css")}">\n'

def head(title, desc, path, og=None, extra=""):
    site_schema = ""
    if path == "/":
        structured_data = {"@context": "https://schema.org", "@type": "WebSite", "name": "Lumen", "url": f"{DOMAIN}/", "inLanguage": "it"}
        org_data = {"@context": "https://schema.org", "@type": "Organization", "name": "Lumen", "alternateName": "Lumen Studio",
                    "url": f"{DOMAIN}/", "logo": f"{DOMAIN}/assets/brand/apple-touch-icon.png",
                    "sameAs": ["https://www.instagram.com/ehilumen/", "https://www.facebook.com/profile.php?id=61597402634166"],
                    "description": "Studio italiano indipendente: Kakebo 2027, agende, libri di giochi e adesivi. Cose di carta, da scrivere, giocare, regalare."}
        site_schema = ('<meta name="p:domain_verify" content="aab09c5abdcb3201f1fc8232d37fd305">\n'
                       f'<script type="application/ld+json">{json.dumps(structured_data, ensure_ascii=False)}</script>\n'
                       f'<script type="application/ld+json">{json.dumps(org_data, ensure_ascii=False)}</script>\n')
    if og is None:
        og = "og.jpg" if path == "/prodotti/caso-chiuso/" else "og-kakebo.jpg"
    og_image = f'<meta property="og:image" content="{DOMAIN}/assets/img/{og}">\n'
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
{og_image}<meta name="theme-color" content="#2B4BF2">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/Gabarito.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v={ver("assets/css/style.css")}">
{"" if path == "/gennaio/" else STRUTTURA_CSS}{site_schema}{extra}</head>'''

NAV = [("/shop/", "Shop"), ("/kakebo-2027/", "Kakebo 2027"), ("/linee/agende/", "Agende e planner"), ("/linee/giochi/", "Giochi"),
       ("/creator/", "Sei creator?"), ("/blog/", "Blog"), ("/risorse/", "Risorse gratis")]
# Pagine che nel menu accendono la voce "Sei creator?"
NAV_FIGLIE = {"/creator/": ("/ambassador/", "/illustratori/")}

CART_ICON = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 7h12l-1 13H7L6 7Z"/><path d="M9 7a3 3 0 0 1 6 0"/></svg>'

def header(path):
    items = "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith((h, *NAV_FIGLIE.get(h, ()))) else ""}>{t}</a>' for h, t in NAV)
    if path in ("/", "/risorse/"):
        bar = '<a class="bar" href="/gennaio/">Gennaio, facciamo i conti. 30 giorni gratis →</a>'
    elif path == "/gennaio/":
        bar = '<a class="bar" href="#giorni">Vai al calendario dei 30 giorni ↓</a>'
    elif path.startswith("/kakebo-2027/"):
        bar = '<a class="bar" href="https://www.amazon.it/dp/B0HWFBJ1S6" target="_blank" rel="noopener">Il Kakebo 2027 si acquista su Amazon · spedito da Amazon</a>'
    else:
        bar = '<a class="bar" href="/#drop">Appena usciti: Visualizzato alle 23:47 e Venerdì, 17:59</a>'
    return f'''{bar}
<header class="wrap top">
<button class="burger" type="button" data-menu aria-expanded="false" aria-controls="menu" aria-label="Apri il menu"><span></span><span></span><span></span></button>
<a class="logo" href="/" aria-label="lumen, home">{wordmark(label=False)}</a>
<nav class="nav" id="menu" aria-label="Menu principale">{items}</nav>
<div class="tools"><button class="cart-btn" type="button" data-cart-open aria-label="Apri il carrello">{CART_ICON}<span class="cart-count" data-cart-count hidden>0</span></button></div>
</header>'''

# Menu nuovo: due voci a sinistra, logo al centro, due a destra. Sotto "Shop" si apre un pannello con categorie e prodotti.
MENU_SX = [("/shop/", "Shop"), ("/chi-siamo/", "Chi siamo")]
MENU_DX = [("/creator/", "Creator"), ("/#quiz", "Quiz")]
MENU_SHOP = [("/shop/", "Tutto"), ("/shop/#per-i-soldi", "Per i soldi"), ("/linee/agende/", "Agende e planner"), ("/linee/giochi/", "Giochi"), ("/shop/#digitali", "Digitali"), ("/linee/adesivi/", "Adesivi")]
MENU_PROD = [("/kakebo-2027/", "kakebo-2027"), ("/prodotti/lato-a-lato-b/", "lato-a-lato-b"), ("/prodotti/uno-due-tre-corea/", "uno-due-tre-corea"), ("/prodotti/visualizzato-alle-23-47/", "visualizzato-2347"), ("/prodotti/venerdi-17-59/", "venerdi-1759")]
def header_r(path):
    def voci(l): return "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith((h, *NAV_FIGLIE.get(h, ()))) else ""}>{t}</a>' for h, t in l)
    bar = _re.search(r'<a class="bar".*?</a>', header(path))[0]
    prod = "".join(f'<a href="{u}"><img src="/assets/img/{SCENE[i]}-640.jpg" alt="" width="640" height="800" loading="lazy"><b>{PRODUCTS[i]["name"]}</b><span>{PRODUCTS[i]["subtitle"].split(" · ")[0]}</span></a>' for u, i in MENU_PROD)
    return f'''{bar}
<header class="top">
<button class="burger" type="button" data-menu aria-expanded="false" aria-controls="menu" aria-label="Apri il menu"><span></span><span></span><span></span></button>
<nav class="m-sx" aria-label="Menu principale">{voci(MENU_SX)}</nav>
<a class="logo" href="/" aria-label="lumen, home">{wordmark(label=False)}</a>
<div class="m-dx">{voci(MENU_DX)}<button class="carrello-btn" type="button" data-cart-open aria-label="Apri il carrello">Carrello<span class="cart-count" data-cart-count hidden>0</span></button></div>
<nav class="nav" id="menu" aria-label="Menu">{voci(NAV + [("/chi-siamo/", "Chi siamo")])}</nav>
<div class="m-shop"><div class="m-cat">{"".join(f'<a href="{h}">{t}</a>' for h, t in MENU_SHOP)}</div><div class="m-prod">{prod}</div></div>
</header>'''

DRAWER = '''<div class="drawer" hidden><aside class="drawer-panel" role="dialog" aria-modal="true" aria-label="Carrello">
<div class="drawer-head"><h2 class="h h-s">Il tuo carrello</h2><button class="drawer-close" type="button" aria-label="Chiudi il carrello">×</button></div>
<div class="free" hidden><span></span><div class="free-bar"><i></i></div></div>
<div class="drawer-items"></div>
<div class="drawer-foot"><div class="drawer-sub"><span>Subtotale</span><b data-subtotal>0,00 €</b></div>
<p class="fine">Spedizione e codici sconto si inseriscono al pagamento.</p>
<button class="btn btn-blu" type="button" data-checkout style="width:100%">Vai al pagamento</button>
<p class="drawer-msg" role="status"></p></div>
</aside></div>'''

WELCOME = '''<div class="welcome" hidden><div class="welcome-card" role="dialog" aria-modal="true" aria-labelledby="welcome-t">
<button class="welcome-x" type="button" data-welcome-close aria-label="Chiudi">×</button>
<div class="welcome-art" aria-hidden="true"><img src="/assets/img/sfondi/01-lato-a-lato-b.webp" alt="" width="360" height="640" loading="lazy"><img src="/assets/img/sfondi/02-sola-andata.webp" alt="" width="360" height="640" loading="lazy"><img src="/assets/img/sfondi/05-batteria-sociale.webp" alt="" width="360" height="640" loading="lazy"></div>
<p class="lab" style="color:var(--cobalto);margin:0">Benvenuta, benvenuto</p>
<h2 class="h h-m" id="welcome-t">6 sfondi per il telefono, gratis.</h2>
<p style="margin:0">Le frasi dei nostri adesivi, per la schermata di blocco. Lasci la tua email e li apri subito.</p>
<form class="inline-form waitlist" data-form="newsletter" data-unlock="sfondi" data-download="/risorse/#sfondi" data-download-label="Apri gli sfondi" data-no-autodownload data-ok="Sbloccati! Ti mandiamo anche il link via email."><input type="hidden" name="fonte" value="risorsa-sfondi-telefono"><input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="sr" for="w-email">La tua email</label><input id="w-email" name="email" type="email" required placeholder="la-tua@email.it" autocomplete="email">
<button class="btn btn-blu" type="submit">Voglio gli sfondi</button><p class="form-msg" role="status" style="width:100%"></p></form>
<p class="fine">Lasciando l’email ti iscrivi anche alla newsletter di Lumen (<a href="/privacy/">privacy</a>). Ti cancelli con un clic. <button type="button" class="linkbtn" data-welcome-close>No grazie</button></p>
</div></div>'''

FOOTER = f'''<footer class="foot">
<div class="wrap cols">
<div class="stack" style="gap:12px"><a class="logo logo-foot" href="/" aria-label="lumen, home">{wordmark("#2B4BF2", label=False)}</a><p style="margin:0">Piccole idee, su carta.<br>Agende, libri e quaderni da scrivere, giocare, regalare.</p></div>
<div><h4>Shop</h4><ul><li><a href="/kakebo-2027/">Kakebo 2027</a></li><li><a href="/shop/#per-i-soldi">Per i soldi</a></li><li><a href="/linee/agende/">Agende e planner</a></li><li><a href="/linee/diari/">Diari e scrapbook</a></li><li><a href="/linee/giochi/">Giochi</a></li><li><a href="/matrimonio/">Matrimonio</a></li><li><a href="/linee/adesivi/">Adesivi</a></li><li><a href="/shop/#digitali">Prodotti digitali</a></li></ul></div>
<div><h4>lumen</h4><ul><li><a href="/chi-siamo/">Chi siamo</a></li><li><a href="/blog/">Blog</a></li><li><a href="/risorse/">Risorse gratis</a></li><li><a href="/creator/">Per creator</a></li><li><a href="/ambassador/">Programma ambassador</a></li><li><a href="/illustratori/">Open call illustratori</a></li><li><a data-social="instagram" href="#">Instagram</a></li><li><a data-social="facebook" href="#">Facebook</a></li><li><a data-social="tiktok" href="#">TikTok</a></li><li><a data-email href="#">Email</a></li></ul></div>
<div><h4>Aiuto</h4><ul><li><a href="/spedizioni-e-resi/">Spedizioni e resi</a></li><li><a href="/termini-di-vendita/">Termini di vendita</a></li><li><a href="/privacy/">Privacy</a></li><li><a href="/cookie/">Cookie</a></li><li><a href="#" data-open-cookie>Preferenze cookie</a></li></ul></div>
</div>
<div class="wrap foot-giant" aria-hidden="true">{wordmark("#2B4BF2", label=False)}</div>
<div class="wrap legal"><span>© {datetime.date.today().year} lumen · <span data-piva>P.IVA 04611870983</span></span><span>Libri Lumen disponibili su Amazon</span></div>
</footer>
<div class="cookie" role="dialog" aria-label="Preferenze cookie">
<p style="margin:0">Usiamo cookie tecnici per far funzionare il sito e, solo con il tuo consenso, cookie di statistica (Google Analytics) e di marketing (Meta) per capire come usi il sito e misurare le nostre campagne. <a href="/cookie/">Dettagli</a></p>
<div class="acts"><button class="btn btn-lime" data-consent="si" type="button">Accetta</button><button class="btn btn-line" style="color:#FFF8F2;border-color:#FFF8F2" data-consent="no" type="button">Solo necessari</button></div>
</div>
<script src="/assets/js/config.js?v={ver("assets/js/config.js")}"></script>
{DRAWER}
{WELCOME}
<script src="/assets/js/main.js?v={ver("assets/js/main.js")}"></script>
<script src="/assets/js/v3.js?v={ver("assets/js/v3.js")}" defer></script>
<script src="/assets/js/struttura.js?v={ver("assets/js/struttura.js")}" defer></script>
<script src="/assets/js/carrello.js?v={ver("assets/js/carrello.js")}"></script>
<script src="/assets/js/shop-live.js?v={ver("assets/js/shop-live.js")}" defer></script>
</body>
</html>'''

# Piè di pagina nuovo: logo gigante, newsletter e link nello stesso riquadro.
_NL = _re.compile(r'<section class="bg-blu newsletter" id="novita">.*?</section>\s*$', _re.S)
def footer_r(news):
    giant = _re.search(r'<div class="wrap foot-giant".*?</svg></div>\n', FOOTER, _re.S)[0]
    return FOOTER.replace(giant, "").replace('<footer class="foot">\n', f'<footer class="foot">\n{giant}{news}\n', 1)

def page(path, title, desc, body, key="", og=None, extra=""):
    if key != "gennaio":
        m = _NL.search(body); news = m[0] if m else ""
        if m: body = body[:m.start()]
        html = head(title, desc, path, og, extra) + f'\n<body class="r" data-page="{key}">\n' + header_r(path) + '\n<main id="contenuto">\n' + body + '\n</main>\n' + footer_r(news)
    else: html = head(title, desc, path, og, extra) + f'\n<body data-page="{key}">\n' + header(path) + '\n<main id="contenuto">\n' + body + '\n</main>\n' + (_re.sub(r'<script src="/assets/js/struttura[^\n]*\n|<div class="welcome" hidden>.*?(?=<script src="/assets/js/main)', '', FOOTER, flags=_re.S) if key == 'gennaio' else FOOTER)
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if key == "gennaio":  # pagina delle inserzioni della challenge: resta com'era finché la campagna è attiva
        html = html.replace('fill="#F7A8C8"', 'fill="#F6BFD3"').replace('fill="#D6F27E"', 'fill="#E4F3AE"')
    else:
        html = titoli_minuscoli(html)
    open(out, "w", encoding="utf-8").write(html)
    return path

OPTIN = '<label class="optin"><input type="checkbox" name="marketing" value="si"> Voglio anche la newsletter di Lumen, con novità e offerte. È facoltativa.</label>'
def fonte_attesa(a): return f'<input type="hidden" name="fonte" value="{a}">' if a else ''

def newsletter(title="Il prossimo drop, prima di tutti.", text="Ti scriviamo solo quando esce qualcosa di nuovo, con anteprima e sconto per chi c'era dall'inizio.", button="Iscrivimi", ok="Fatto! Ti scriviamo al prossimo drop.", attesa=""):
    """Sezione newsletter. Con attesa="id" (vedi LISTE_ATTESA) il modulo iscrive solo a quella lista d'attesa."""
    return f'''<section class="bg-blu newsletter" id="novita">{bollino("#F7A8C8", "", "bollino nl-deco nl-d1")}{bollino("#D6F27E", "", "bollino nl-deco nl-d2")}<div class="wrap center" style="max-width:820px">
{bollino("#F7A8C8", spark("#2B4BF2", 34), "bollino bollino-nl", 84)}
<h2 class="h h-l">{title}</h2>
<p class="lead">{text}</p>
<form class="inline-form" data-form="newsletter" data-ok="{ok}">{fonte_attesa(attesa)}<input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="sr" for="nl-email">La tua email</label>
<input id="nl-email" name="email" type="email" required placeholder="la-tua@email.it" autocomplete="email">
<button class="btn btn-lime" type="submit">{button}</button>{OPTIN if attesa else ""}
<p class="form-msg" role="status" style="width:100%"></p>
</form>
<p style="margin:0;font-size:13px;opacity:.85">Iscrivendoti accetti la <a href="/privacy/" style="color:inherit">privacy policy</a>. Puoi cancellarti quando vuoi.</p>
</div></section>'''

_nid = [0]
def signup(button="Iscrivimi", ok="Fatto! Ti scriviamo al prossimo drop.", cls="btn-blu", attesa=""):
    """Modulo email compatto (lista d'attesa o newsletter): va a /api/newsletter e alla lista Brevo."""
    _nid[0] += 1; i = f"em-{_nid[0]}"
    return f'''<form class="inline-form waitlist" data-form="newsletter" data-ok="{ok}">{fonte_attesa(attesa)}<input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="sr" for="{i}">La tua email</label>
<input id="{i}" name="email" type="email" required placeholder="la-tua@email.it" autocomplete="email">
<button class="btn {cls}" type="submit">{button}</button>{OPTIN if attesa else ""}
<p class="form-msg" role="status" style="width:100%"></p>
</form>
<p class="fine">Iscrivendoti accetti la <a href="/privacy/">privacy policy</a>. Niente spam, ti cancelli con un clic.</p>'''

def eur(x): return f"{x:.2f}".replace(".", ",") + " €"

pages = []
P = PRODUCTS["caso-chiuso"]

PRODUCT_URL = "/prodotti/caso-chiuso/"

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pagine.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "visualizzato.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "venerdi_1759.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vostro_onore.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "contenuti.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "studio.py"), encoding="utf-8").read())

# ---------------- PRODOTTO ----------------
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "caso_chiuso.py"), encoding="utf-8").read())
specs = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in P["specs"])
pdp = f'''<section class="wrap product-intro">
<p class="crumb"><a href="/">Home</a> / <a href="/linee/giochi/">Giochi</a> / {P["name"]}</p>
<div class="pdp" data-view-content="caso-chiuso" data-price="{P["price"]}">
<div class="product-cover">{scena("caso-chiuso", "Copertina di Caso Chiuso: titolo nero e impronta digitale su fondo giallo", True)}</div>
<div class="buy">
<p class="lab">Lumen Giochi · Libro di enigmi</p>
<h1 class="h h-l">{P["name"]}</h1>
<p class="lead">{P["subtitle"]}. Da risolvere da soli o con qualcuno che vede gli indizi che ti sfuggono.</p>
<ul class="product-points"><li>200 enigmi e un caso finale ambientato a Villa Ferri</li><li>Tre livelli di difficoltà, con tutte le soluzioni</li><li>Griglie ampie e 246 pagine in brossura</li></ul>
<div class="price">{eur(P["price"])} <span>IVA inclusa</span></div>
<div class="purchase" id="acquista">
{add_btn("caso-chiuso", "btn btn-blu", "Aggiungi al carrello · " + eur(P["price"]), "#novita", "Avvisami quando posso acquistarlo")}
<a class="btn btn-line" href="#dentro">Guarda dentro il libro</a>
<a class="shipping-link" href="/spedizioni-e-resi/">Informazioni su spedizioni e resi</a>
</div>
</div>
</div>
</section>
{cc_dentro}<section class="wrap product-details">
<h2 class="h h-m">Il libro in breve.</h2>
<div class="details-grid">
<table class="specs"><tbody>{specs}</tbody></table>
<div>
<details><summary>Che giochi ci sono?</summary><p>Delitti in pianta, sudoku cassaforte, interrogatori a griglia logica, messaggi cifrati, crucipuzzle, labirinti, anagrammi e codici numerici.</p></details>
<details><summary>Da quale livello posso iniziare?</summary><p>Puoi partire dagli enigmi più semplici o scegliere subito una sfida. Le griglie sono ampie, i livelli sono tre e trovi tutte le soluzioni nel libro.</p></details>
<details><summary>Posso regalarlo?</summary><p>Se acquisti dal sito, al pagamento puoi indicare l’indirizzo della persona che riceverà il libro.</p></details>
</div>
</div>
</section>
<section class="wrap" style="padding-top:0"><a class="feature" href="/kakebo-2027/"><img src="/assets/img/kakebo-copertina.jpg" alt="Copertina del Kakebo 2027" loading="lazy"><div class="stack"><p class="lab" style="color:var(--cobalto);margin:0">La novità di Lumen</p><h2 class="h h-m">Kakebo 2027.</h2><p class="lead">Il quaderno giapponese dei conti di casa: due minuti al giorno per vedere dove vanno i tuoi soldi.</p><span class="go">Scopri il Kakebo →</span></div></a></section>
<a href="#acquista" class="mobile-buy btn btn-blu">Vai alla sezione acquisto</a>
''' + newsletter("Novità su Caso Chiuso.", "Lascia la tua email per ricevere notizie sul libro e sui prossimi giochi di Lumen.")
cc_ld = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": "Caso Chiuso", "brand": {"@type": "Brand", "name": "Lumen"},
    "image": f"{DOMAIN}/assets/img/{P['cover']}", "description": P["desc"],
    "offers": {"@type": "Offer", "price": f"{P['price']:.2f}", "priceCurrency": "EUR", "url": f"{DOMAIN}{PRODUCT_URL}", "availability": "https://schema.org/InStock"}}, ensure_ascii=False)
pages.append(page(PRODUCT_URL, "Caso Chiuso · 200 enigmi gialli | Lumen", "Caso Chiuso: 200 enigmi gialli per allenare la mente, con il caso finale di Villa Ferri. Libro di giochi di logica per adulti, con tre livelli e soluzioni.", pdp, "prodotto",
                  extra=f'<script type="application/ld+json">{cc_ld}</script>\n'))

# ---------------- LINEA GIOCHI ----------------
giochi = f'''<section class="wrap product-intro linea" aria-labelledby="titolo-giochi">
<p class="crumb"><a href="/">Home</a> / <a href="/shop/">Shop</a> / Giochi</p>
<div class="linea-testa"><h1 class="h h-l" id="titolo-giochi">Giochi.</h1><p class="lead">Libri da risolvere con una penna, oppure con le amiche intorno al tavolo. Scegli il tuo.</p></div>
{vetrina([
  (pcard("caso-chiuso"), [("Per te se", "ami i gialli e vuoi tanti giochi diversi"), ("Si gioca", "da soli o in compagnia"), ("Dentro", "200 enigmi in tre livelli, più il caso finale di Villa Ferri"), ("Formato", "246 pagine, 21,6 × 27,9 cm")]),
  (card_nuova("vostro-onore"), [("Per te se", "la tua amica ha detto “sto arrivando” ed era in doccia"), ("Si gioca", "da 3 in su, circa 15 minuti a processo"), ("Dentro", "40 processi e 40 pene, più 7 casi da scrivere voi"), ("Formato", "128 pagine, 15,2 × 22,9 cm")]),
  (card_nuova("visualizzato-2347"), [("Per te se", "leggi le chat come un detective"), ("Si gioca", "con la logica: 17 casi facili, 21 medi, 12 difficili"), ("Dentro", "50 casi tra chat, scontrini e orari"), ("Formato", "128 pagine, 15,2 × 22,9 cm")]),
  (card_nuova("venerdi-1759"), [("Per te se", "scrivi “cordiali saluti” a denti stretti"), ("Si gioca", "con la logica: 17 casi facili, 22 medi, 11 difficili"), ("Dentro", "50 casi tra mail, call e note spese, nessun delitto"), ("Formato", "128 pagine, 15,2 × 22,9 cm")]),
], "giochi")}
</section>
<section class="wrap aperti" aria-labelledby="t-aperti"><h2 class="h h-l" id="t-aperti">Provane uno adesso.</h2>
{dentro("Caso Chiuso", "Delitti in pianta, casseforti, interrogatori: otto giochi diversi, un caso per pagina. Il n. 5 lo risolvi qui.", [("caso-chiuso/delitto.webp", "Caso Chiuso: un delitto in pianta", 1000, 1294), ("caso-chiuso/cassaforte.webp", "Caso Chiuso: la cassaforte, una griglia di numeri", 1000, 1294), ("caso-chiuso/interrogatorio.webp", "Caso Chiuso: un interrogatorio con griglia logica", 1000, 1294)], PRODUCT_URL + "#prova", "Prova il caso n. 5", "#FBEBC0")}
{dentro("Vostro Onore, è&nbsp;stata&nbsp;lei", "C’è un’accusa, ci sono le prove, c’è una difesa poco credibile. Segna i punti e leggi la sentenza: la giudice sei tu.", [("vostro-onore/pagine-nonhofame.webp", "Vostro Onore: il processo “Non ho fame”, con prove e verbale", 1200, 900), ("vostro-onore/pagine-ex.webp", "Vostro Onore: il processo “Ha riscritto all’ex”", 1200, 900)], URLS["vostro-onore"] + "#prova", "Apri il primo processo", "#FBDDE8")}
{dentro("Visualizzato alle 23:47", "Una chat, qualche indizio, una domanda. Incroci gli orari e scopri chi mente.", [("visualizzato/pagine-tavolo.webp", "Visualizzato alle 23:47: il caso Tavolo nove", 1200, 900), ("visualizzato/pagine-nonna.webp", "Visualizzato alle 23:47: il caso È morta la nonna", 1200, 900)], URLS["visualizzato-2347"] + "#prova", "Risolvi il primo caso", "#E7E1FA")}
{dentro("Venerdì, 17:59", "Una mail a tutti, quattro colleghi innocentissimi. Leggi anche il Cc e scopri chi è stato.", [("venerdi-1759/pagine-termostato.webp", "Venerdì, 17:59: il caso Sedici gradi, con la piantina dell’open space", 1200, 900), ("venerdi-1759/pagine-riunioni.webp", "Venerdì, 17:59: il caso Poteva essere una mail", 1200, 900)], URLS["venerdi-1759"] + "#prova", "Scopri chi ha rotto la tazza", "#B9ECD2")}
</section>
<section class="wrap shop-faq" aria-labelledby="t-faq"><h2 class="h h-m" id="t-faq">Domande sui giochi.</h2><div class="faq"><details><summary>Ci sono le soluzioni?</summary><p>Sì, in Caso Chiuso, in Visualizzato alle 23:47 e in Venerdì, 17:59 le trovi tutte nel libro. In Vostro Onore, è stata lei decide la giudice, sommando i punti.</p></details><details><summary>Da quale comincio?</summary><p>Se vuoi giocare per conto tuo, Caso Chiuso parte da enigmi facili e sale di livello. Se siete almeno in tre, Vostro Onore, è stata lei è pensato per ridere in gruppo.</p></details><details><summary>Dove si comprano?</summary><p>Su Amazon. Caso Chiuso è già disponibile. Gli altri tre arrivano a breve: finché non ci sono, il pulsante dice “Su Amazon a breve” e intanto puoi provare un caso qui sul sito.</p></details></div></section>
''' + newsletter("Quale sarà il prossimo caso?", "Ti scriviamo solo quando esce un gioco nuovo.")
pages.append(page("/linee/giochi/", "Libri di enigmi e giochi di logica | Lumen Giochi", "I libri di enigmi di Lumen: Caso Chiuso, 200 giochi di logica con un mistero finale, Visualizzato alle 23:47, 50 enigmi d’amore moderno, Venerdì, 17:59, 50 enigmi in ufficio, e Vostro Onore, è stata lei, per processare le amiche.", giochi, "linea"))

# FOGLIO_PREZZO deve restare uguale a quello in pagine.py; prezzo e scorte veri stanno nel back office.
FG_PREZZO = 7.90
ad_text = "Vita vera, il foglio adesivi di Lumen: 13 adesivi per pc, agenda e borraccia, per le giornate da batteria sociale al 12%. Spedizione gratuita in Italia."
ad_specs = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in [("Formato", "foglio A5, 14,8 × 21 cm"), ("Adesivi", "13, già tagliati"), ("Materiale", "pellicola bianca, liscia e sottile"), ("Uso", "si attaccano una volta sola"), ("Spedizione", "gratuita, solo in Italia"), ("Arriva", "di solito in circa 5 giorni lavorativi, con Posta Ordinaria senza tracciamento")])
ad_faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in [
    ("Quando arriva?", "Lo spediamo entro 1 giorno lavorativo. Di solito arriva in circa 5 giorni lavorativi con Posta Ordinaria."),
    ("Posso seguire la spedizione?", "No, la Posta Ordinaria non ha un codice di tracciamento. Se dopo 15 giorni non è arrivato, scrivici a ciao@ehilumen.com."),
    ("Si possono staccare?", "Dal computer sì: nella nostra prova non è rimasta colla. Staccandolo però l’adesivo si rovina e non si può riutilizzare, quindi scegli bene il posto."),
    ("E sull’agenda?", "Sulla carta consideralo definitivo: staccandolo potresti rovinare la pagina."),
    ("Posso cambiare idea?", 'Sì, hai 14 giorni dalla consegna. Trovi come fare nelle <a href="/linee/adesivi/condizioni/">condizioni di vendita</a>.')])
ad_body = f'''<section class="wrap product-intro">
<p class="crumb"><a href="/">Home</a> / <a href="/shop/#adesivi">Adesivi</a> / Vita vera</p>
<div class="pdp" data-view-content="foglio-vita-vera" data-price="{FG_PREZZO:.2f}">
<div class="product-cover foglio-cover"><img src="/assets/img/adesivi/foglio-04-vita-vera.webp" alt="Il foglio adesivi Vita vera: batteria sociale 12%, 37 schede aperte, boh., ctrl Z, pausa pranzo sacra, bevi poi vedi, torno subito (forse), wi-fi emotivo, non rispondo sto vivendo, lavoro da casa, piano piano" width="900" height="1279" fetchpriority="high"></div>
<div class="buy">
<p class="lab">Lumen Adesivi · foglio A5</p>
<h1 class="h h-l">Vita vera.</h1>
<p class="lead">Tredici adesivi per le giornate normali: batteria sociale al 12%, 37 schede aperte, ctrl+Z sulla settimana e un “torno subito (forse)” da attaccare dove serve.</p>
<div class="price"><span class="fg-prezzo" data-foglio-prezzo>{eur(FG_PREZZO)}</span></div>
<p class="fg-scorte" data-foglio-scorte>Quasi esauriti · 1 disponibile</p>
<div class="purchase" id="acquista">
<form method="post" action="/api/foglio-vita-vera" data-checkout="foglio-vita-vera" data-price="{FG_PREZZO:.2f}" data-foglio-vendita>
<button class="btn btn-blu" type="submit">Acquista · <span data-foglio-prezzo>{eur(FG_PREZZO)}</span></button>
</form>
<ul class="fg-sped" data-foglio-vendita><li>Spedizione gratuita in Italia</li><li>Spediamo entro 1 giorno lavorativo</li></ul>
<p class="fg-avviso" role="status" data-foglio-avviso></p>
<p class="fine" style="margin:0" data-foglio-vendita>Pagamento sicuro con Stripe. Acquistando accetti le <a href="/linee/adesivi/condizioni/">condizioni di vendita</a>.</p>
<div data-foglio-finito hidden>{signup("Avvisami se torna", "Fatto! Ti scriviamo se il foglio torna disponibile.", attesa="linea-adesivi")}</div>
</div>
</div>
</div>
</section>
<section class="wrap product-details">
<h2 class="h h-m">Dettagli e domande.</h2>
<div class="details-grid"><table class="specs"><tbody>{ad_specs}</tbody></table><div>{ad_faq}</div></div>
</section>
<script src="/assets/js/foglio.js?v={ver("assets/js/foglio.js")}" defer></script>''' + newsletter()
ad_ld = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": "Foglio adesivi Vita vera", "brand": {"@type": "Brand", "name": "Lumen"},
    "image": f"{DOMAIN}/assets/img/adesivi/foglio-04-vita-vera.webp", "description": ad_text,
    "offers": {"@type": "Offer", "price": f"{FG_PREZZO:.2f}", "priceCurrency": "EUR", "url": f"{DOMAIN}/linee/adesivi/", "availability": "https://schema.org/LimitedAvailability"}}, ensure_ascii=False)
pages.append(page("/linee/adesivi/", "Vita vera · foglio adesivi | Lumen", ad_text, ad_body, "prodotto", extra=f'<script type="application/ld+json">{ad_ld}</script>\n'))
pages.append(page("/linee/adesivi/condizioni/", "Condizioni di vendita · foglio Vita vera | Lumen", "Condizioni di vendita, spedizione, diritto di recesso e dati del venditore del foglio adesivi Vita vera.",
'''<section class="wrap"><div class="prose"><p class="crumb"><a href="/linee/adesivi/">← Foglio Vita vera</a></p><h1 class="h h-l">condizioni di vendita</h1>
<h2>Cosa compri</h2><p>Un foglio A5 con 13 adesivi su pellicola bianca, liscia e sottile. Ogni adesivo si attacca una volta sola: se lo stacchi si rovina e non si può riutilizzare. Il prezzo è quello mostrato al momento dell’acquisto e la spedizione in Italia è gratuita. Si paga una volta sola, con Stripe.</p>
<h2>Disponibilità</h2><p>I pezzi sono limitati. Quando inizi il pagamento il foglio resta prenotato per te: se il pagamento non viene completato torna disponibile entro 45 minuti.</p>
<h2>Spedizione</h2><p>Spediamo solo in Italia, entro 1 giorno lavorativo dal pagamento, in busta con Posta Ordinaria e senza codice di tracciamento. Di solito arriva in circa 5 giorni lavorativi. Se dopo 15 giorni non hai ricevuto nulla, scrivi a ciao@ehilumen.com: ti rimborsiamo l’importo pagato.</p>
<h2>Recesso</h2><p>Se sei un consumatore hai 14 giorni dalla consegna per cambiare idea, senza dare spiegazioni. Scrivi a ciao@ehilumen.com con nome, data dell’ordine e la volontà di recedere, poi rispedisci il foglio entro 14 giorni all’indirizzo del venditore. Il costo della restituzione è a tuo carico. Ti rimborsiamo quanto hai pagato, spedizione standard compresa, entro 14 giorni dalla tua comunicazione; possiamo attendere di aver ricevuto il foglio o la prova che l’hai spedito. Se gli adesivi sono stati usati, il rimborso può essere ridotto in base al valore perso.</p>
<h2>Garanzia</h2><p>Resta ferma la garanzia legale di conformità. Se il foglio arriva rovinato o diverso da come descritto, scrivi a ciao@ehilumen.com con una foto.</p>
<h2>I tuoi dati</h2><p>Usiamo nome, email e indirizzo solo per spedire, assisterti e rispettare gli obblighi di legge. Pagamento ed email passano da Stripe e Brevo. L’acquisto non ti iscrive alla newsletter. Dettagli nell’<a href="/privacy/">informativa privacy</a>.</p>
<h2>Venditore</h2><p>Lumen di Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia, Italia. Tel. 3315949004, <a href="mailto:ciao@ehilumen.com">ciao@ehilumen.com</a>.</p></div></section>''', "legale"))

# ---------------- MATRIMONIO ----------------
matr = f'''<section class="wrap split">
<div class="stack">
<p class="lab" style="color:var(--cobalto);margin:0">Lumen Matrimonio · in arrivo</p>
<h1 class="h h-l">Agende e libri per il matrimonio.</h1>
<p class="lead">Ci sono mille cose da scegliere prima di dire sì. Ho pensato a un’agenda per rimetterle in ordine e a libri da sfogliare quando vi serve un’idea o un punto da cui partire.</p>
<p style="margin:0;font-size:17px">La linea è in preparazione. Se vi sposate presto, scrivetemi: vi avviso al lancio e, se la data è vicina, ci pensiamo insieme.</p>
<a class="btn btn-blu" href="#richiesta" style="align-self:flex-start">Avvisatemi al lancio</a>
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
<input type="hidden" name="tipo" value="matrimonio"><input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">I vostri nomi<input name="nomi" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Data del matrimonio, se la sapete<input name="data" type="date"></label>
<label class="field">Cosa vi interessa<select name="interesse"><option>Agenda per il matrimonio</option><option>Libro o manuale per il matrimonio</option><option>Vorremmo saperne di più</option></select></label>
<label class="field full">Cos’altro vi sarebbe utile?<textarea name="messaggio"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</label>
<label class="check full"><input type="checkbox" name="marketing" value="si"> Sì, voglio ricevere via email novità, uscite e offerte di Lumen. Il consenso è facoltativo e posso revocarlo quando voglio.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia la richiesta</button><p class="form-msg" role="status"></p></div>
</form>
</section>'''
pages.append(page("/matrimonio/", "Agende, libri e manuali per il matrimonio · in arrivo | Lumen", "La linea matrimonio di Lumen è in arrivo: agende per organizzare il matrimonio e libri e manuali da consultare durante i preparativi. Lascia i tuoi dati per essere avvisata al lancio.", matr, "matrimonio"))

# ---------------- CHI SIAMO ----------------
chi = f'''<section class="meta" aria-labelledby="t-c1"><img class="photo" src="/assets/img/beige-caso.jpg" alt="Il libro Caso Chiuso su fondo beige chiaro" width="1350" height="1688">
<div><h1 class="h" id="t-c1">Tutto è cominciato da una pagina.</h1>
<p>Era la pagina di un libro di enigmi, di quelle che restano in testa anche dopo aver spento la luce. Ci è venuta voglia di farne altre.</p>
<a class="btn" href="/shop/">Guarda cosa è uscito</a></div></section>

<section class="chi-cose" aria-labelledby="t-c2"><h2 class="h" id="t-c2">Da allora facciamo cose di carta per</h2>
<ul>
<li><a href="/kakebo-2027/">chi il 27 è ricco e il 30 no</a></li>
<li><a href="/prodotti/lato-a-lato-b/">chi compra un’agenda ogni gennaio</a></li>
<li><a href="/prodotti/uno-due-tre-corea/">chi sta già guardando i voli per Seoul</a></li>
<li><a href="/prodotti/venerdi-17-59/">chi il venerdì alle 17:59 riceve una mail</a></li>
<li><a href="/prodotti/visualizzato-alle-23-47/">chi ha visto che ha visto</a></li>
</ul></section>

<section class="meta inv" aria-labelledby="t-c3">{foto("beige-dentro-lato", "L’agenda Lato A / Lato B aperta sulla settimana, su fondo beige chiaro", sizes="(max-width: 800px) 100vw, 50vw")}
<div><h2 class="h" id="t-c3">Se salti tre giorni, va bene lo stesso.</h2>
<p>Le nostre pagine non danno voti. Si scrivono a penna, si macchiano di caffè, finiscono in fondo alla borsa. Poi un giorno le riapri, e dentro c’è un pezzo del tuo anno.</p></div></section>

<section class="larga" aria-labelledby="t-c4">{foto("foto-caffe-travertino", "Una tazza di caffè blu, scontrini con una molletta e due penne su un tavolo di travertino al sole", sizes="100vw")}
<div><h2 class="h" id="t-c4">La prossima la disegniamo insieme?</h2>
<p>Cerchiamo illustratrici e illustratori per le prossime agende e i prossimi diari.</p>
<a class="btn" href="/illustratori/">Open call illustratori</a></div></section>''' + newsletter()
pages.append(page("/chi-siamo/", "Chi siamo | Lumen, cose di carta", "Lumen fa cose di carta per la vita di tutti i giorni: agende, diari e libri da scrivere, giocare, regalare. Tutto è cominciato da una pagina.", chi, "chi"))

# ---------------- GRAZIE ----------------
grazie = '''<section class="wrap center" style="min-height:50vh;justify-content:center">
<span class="hand" style="font-size:40px;color:var(--cobalto)">grazie! ✿</span>
<h1 class="h h-l">ordine ricevuto.</h1>
<p class="lead">La conferma dell’ordine arriva via email. Quando il pacco arriva, se ti va, fotografalo e taggaci con <strong>#ehilumen</strong>.</p>
<a class="btn btn-ink" href="/">Torna alla home</a>
</section>'''
pages.append(page("/grazie/", "Grazie per il tuo ordine · lumen", "Conferma d'ordine lumen.", grazie, "grazie"))

# ---------------- PAGINE LEGALI (bozze da completare e far verificare) ----------------
NOTE_PRIVACY = '<p class="todo" style="padding:12px 14px;border-radius:12px">Per informazioni sul trattamento e sui dati identificativi del titolare, scrivi a ciao@ehilumen.com.</p>'
legal = {
 "termini-di-vendita": ("Termini di vendita", [
  ("Come si acquista", "Libri, agende e quaderni si comprano su Amazon.it: le nostre schede ti portano alla pagina giusta. I prodotti digitali, come Kakebo in due, si comprano invece direttamente su ehilumen.com, con pagamento tramite Stripe, e hanno le loro <a href=\"/prodotti/kakebo-in-due/condizioni/\">condizioni di vendita</a>. Anche il foglio adesivi Vita vera si compra qui e ha le sue <a href=\"/linee/adesivi/condizioni/\">condizioni di vendita</a>. Quello che segue vale per gli acquisti su Amazon."),
  ("Venditore e condizioni", "Prima di acquistare, verifica sulla scheda Amazon il venditore e le condizioni applicabili al tuo ordine. L'acquisto si conclude su Amazon."),
  ("Prodotti e prezzi", "Le schede Lumen descrivono i prodotti e indicano un prezzo di riferimento. Il prezzo definitivo, la disponibilità e le eventuali promozioni sono quelli mostrati su Amazon al momento dell'acquisto."),
  ("Ordine e pagamento", "Completa l'ordine su Amazon con i metodi di pagamento disponibili al checkout. La conferma dell'ordine e gli aggiornamenti sulla consegna sono forniti tramite Amazon."),
  ("Consegna, resi e assistenza", "Consulta le informazioni su spedizione, resi e rimborsi prima di confermare l'ordine su Amazon. Per un ordine già effettuato, apri la sezione I miei ordini del tuo account Amazon e segui le opzioni di assistenza disponibili."),
  ("Contatti Lumen", "Lumen — P. IVA 04611870983. Per informazioni sui prodotti, sulle collaborazioni e sul sito, scrivici a <a href=\"mailto:ciao@ehilumen.com\">ciao@ehilumen.com</a>.")]),
 "spedizioni-e-resi": ("Spedizioni e resi", [
  ("Dove acquistare", "I libri Lumen sono disponibili su Amazon.it. I prodotti digitali, come Kakebo in due, si comprano su ehilumen.com e arrivano via email subito dopo il pagamento: nessuna spedizione. Il foglio adesivi Vita vera lo spediamo noi: tempi, resi e recesso sono nelle sue <a href=\"/linee/adesivi/condizioni/\">condizioni di vendita</a>. Quello che segue vale per Amazon."),
  ("Tempi e costi di consegna", "Amazon mostra le date stimate di consegna, i costi e le opzioni disponibili per l'indirizzo selezionato. Controlla il riepilogo prima di confermare l'ordine: non è attiva alcuna soglia di spedizione gratuita offerta da Lumen."),
  ("Un regalo", "Puoi indicare su Amazon l'indirizzo della persona a cui vuoi regalare il libro, secondo le opzioni disponibili al momento dell'acquisto."),
  ("Resi, rimborsi e prodotti danneggiati", "Se hai ricevuto un articolo errato o danneggiato o vuoi richiedere un reso, accedi a I miei ordini su Amazon e consulta le opzioni e le condizioni riferite al tuo acquisto."),
  ("Domande sui prodotti", "Per informazioni sui libri e sulle novità Lumen, scrivici a <a href=\"mailto:ciao@ehilumen.com\">ciao@ehilumen.com</a>.")]),
 "privacy": ("Privacy policy", [
  ("Titolare del trattamento", "Lumen — P. IVA 04611870983. Contatto per la privacy: ciao@ehilumen.com."),
  ("Dati raccolti", "Dati che ci fornisci nei moduli (nome, email, messaggio), le preferenze che esprimi e, solo con il tuo consenso, dati di navigazione raccolti da Google Analytics e Meta Pixel. I libri si comprano su Amazon. Per i prodotti comprati su ehilumen.com riceviamo nome, email, indirizzo di fatturazione o di spedizione e dettagli dell'ordine; i dati della carta li gestisce Stripe e non passano da noi."),
  ("Finalità e basi giuridiche", "Rispondere alle richieste (misure precontrattuali o gestione della richiesta), consegnare e assistere gli acquisti fatti sul sito (esecuzione del contratto), inviare newsletter e comunicazioni commerciali solo con il consenso, misurare le visite al sito e le campagne pubblicitarie con il consenso, adempiere agli obblighi di legge."),
  ("Fornitori", "Brevo (gestione contatti e invio email), Stripe (pagamenti sul sito), Google Analytics e Meta Platforms (solo con consenso), Cloudflare (hosting e database), Google (copia di sicurezza dei contatti in Google Fogli). Acquistando su Amazon, i dati dell'ordine e del pagamento vengono gestiti secondo le informative di Amazon."),
  ("Conservazione", "I contatti della newsletter vengono conservati fino alla revoca del consenso, fatta salva la conservazione dei dati strettamente necessari per rispettare la revoca e gli obblighi applicabili. I dati delle richieste vengono conservati per il tempo necessario a gestirle e a rispettare gli obblighi applicabili."),
  ("I tuoi diritti", "Puoi chiedere accesso, rettifica, cancellazione, limitazione, portabilità e opporti al trattamento scrivendo a ciao@ehilumen.com. Puoi anche presentare reclamo al Garante per la protezione dei dati personali.")]),
 "cookie": ("Cookie policy", [
  ("Cookie tecnici", "Il sito usa solo la memoria del browser per ricordare la tua scelta sui cookie. Non servono consenso."),
  ("Cookie di statistica", "Solo se accetti, carichiamo Google Analytics 4 per sapere quante persone visitano il sito, da dove arrivano e quali pagine leggono. I dati pubblicitari restano disattivati (Consent Mode di Google)."),
  ("Cookie di marketing", "Solo se accetti, carichiamo il Meta Pixel per misurare l'efficacia delle nostre campagne su Facebook e Instagram."),
  ("Font e risorse", "I caratteri tipografici sono ospitati sul nostro sito: nessuna richiesta a servizi esterni per i font."),
  ("Cambiare idea", "Puoi modificare la tua scelta in qualsiasi momento dal link «Preferenze cookie» in fondo a ogni pagina.")])}
for slug, (title, secs) in legal.items():
    body = f'<section class="wrap"><div class="prose"><h1 class="h h-l">{title.lower()}</h1>{NOTE_PRIVACY if slug == "privacy" else ""}' + "".join(f"<h2>{h}</h2><p>{t}</p>" for h, t in secs) + "</div></section>"
    pages.append(page(f"/{slug}/", f"{title} · lumen", f"{title} di Lumen (ehilumen.com): come funzionano ordini, spedizioni, dati personali e cookie sul nostro sito.", body, "legale"))

# ---------------- 404 ----------------
page("/404", "Pagina non trovata · lumen", "Pagina non trovata.", '''<section class="wrap center" style="min-height:50vh;justify-content:center"><span class="hand" style="font-size:40px;color:var(--cobalto)">ops</span><h1 class="h h-l">questa pagina si è persa.</h1><a class="btn btn-ink" href="/">Torna alla home</a></section>''', "404")

# ---------------- file di servizio ----------------
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nDisallow: /grazie/\nDisallow: /risorse/file/\nDisallow: /admin/\nDisallow: /api/\nSitemap: {DOMAIN}/sitemap.xml\n")
# Il percorso usa la stessa intestazione e lo stesso footer, senza popup newsletter.
jan = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gennaio.html"),encoding="utf-8").read()
pages.append(page("/gennaio/", "Gennaio, facciamo i conti | 30 giorni di Kakebo | Lumen", "Prova il Kakebo gratis per 30 giorni. Scarica il PDF di 10 pagine, segui il calendario di gennaio 2027 e fai i conti con Lumen ogni domenica.", jan, "gennaio"))
urls = "".join(f"<url><loc>{DOMAIN}{p}</loc></url>" for p in pages if p != "/grazie/")
open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
open(os.path.join(ROOT, "_headers"), "w").write("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  X-Frame-Options: SAMEORIGIN
/assets/*
  Cache-Control: public, max-age=86400
/assets/fonts/*
  Access-Control-Allow-Origin: *
/assets/file/creator-desk-guida-all-uso.pdf
  X-Robots-Tag: noindex
""")
open(os.path.join(ROOT, "assets/img/favicon.svg"), "w").write(open(os.path.join(ROOT, "assets/brand/lumen-micro-cobalto.svg")).read())
print(len(pages), "pagine generate")
open(os.path.join(ROOT, "_headers"), "a").write("""/admin/*
  X-Robots-Tag: noindex, nofollow
  Cache-Control: no-store
/api/*
  X-Robots-Tag: noindex
""")
