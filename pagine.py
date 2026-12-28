# Pagine nuove del sito Lumen: home, Kakebo 2027, shop, agende e planner, diari, creator, illustratori, ambassador.
# Viene eseguito da build.py e usa le sue funzioni (page, spark, eur, signup, newsletter, PRODUCTS).
# Per cambiare un testo modifica qui e rilancia: python3 build.py

K = PRODUCTS["kakebo-2027"]
CC = PRODUCTS["caso-chiuso"]
K_LIVE = K["stato"] == "attivo"
K_URL = "/kakebo-2027/"

def kakebo_cta():
    """Acquista se il Kakebo è disponibile, altrimenti lista d'attesa."""
    if K_LIVE:
        return f'<div class="drop-actions">{add_btn("kakebo-2027", "btn btn-blu", "Aggiungi al carrello · " + eur(K["price"]))}</div>'
    return signup("Avvisami all’uscita", "Sei in lista! Ti scrivo appena il Kakebo 2027 è disponibile.")

DOTS = '<span class="dots" aria-hidden="true"><i style="--c:#2B4BF2">N</i><i style="--c:#F7A8C8">O</i><i style="--c:#D6F27E">C</i><i style="--c:#FF7A45">E</i></span>'

# ---------- schede prodotto (riutilizzate in home, shop e linee) ----------
URLS = {"kakebo-2027": K_URL, "caso-chiuso": "/prodotti/caso-chiuso/", "lato-a-lato-b": "/prodotti/lato-a-lato-b/", "uno-due-tre-corea": "/prodotti/uno-due-tre-corea/",
        "visualizzato-2347": "/prodotti/visualizzato-alle-23-47/", "vostro-onore": "/prodotti/vostro-onore-e-stata-lei/", "venerdi-1759": "/prodotti/venerdi-17-59/"}
NUOVE = ("lato-a-lato-b", "uno-due-tre-corea")   # appena uscite: finché il link Amazon è vuoto il pulsante dice "Su Amazon a breve"
CAT = {"agende": "Agende e planner", "giochi": "Giochi"}
EXTRA_CAT = {"kakebo-2027": "per-i-soldi"}   # categorie in più nello shop, oltre alla linea

def add_btn(pid, cls="btn btn-blu", label="Aggiungi al carrello", fallback=None, fallback_label="Scopri come acquistarlo"):
    """Pulsante carrello. Finché i pagamenti non sono attivi (config.js: checkout) porta all'alternativa."""
    p = PRODUCTS[pid]
    fb = fallback or f"{URLS[pid]}#acquista"
    return (f'<a class="{cls}" href="{fb}" data-add="{pid}" data-name="{p["name"]}" data-price="{p["price"]}" '
            f'data-img="/assets/img/{p["cover"]}" data-fallback="{fb}" data-fallback-label="{fallback_label}">{label}</a>')

def pcard(pid):
    p = PRODUCTS[pid]; live = p.get("stato", "attivo") == "attivo"
    badge = bollino("#F7A8C8", "novità", "bollino badge-b", 74) if pid in NUOVE else ""
    btn = (add_btn(pid, "btn btn-ink pbtn", "Aggiungi al carrello", URLS[pid], "Su Amazon a breve") if pid in NUOVE else add_btn(pid, "btn btn-ink pbtn", "Aggiungi al carrello")) if live else f'<a class="btn btn-line pbtn" href="{URLS[pid]}#acquista">Avvisami all’uscita</a>'
    return f'''<article class="pcard" data-pid="{pid}" data-cat="{" ".join(x for x in (p["line"], EXTRA_CAT.get(pid), "" if live else "arrivo") if x)}">
<a class="pimg pimg-b" href="{URLS[pid]}" tabindex="-1">{badge}<img src="/assets/img/{p["cover"]}" alt="Copertina di {p["name"]}" loading="lazy"></a>
<p class="lab">{CAT.get(p["line"], p["line"].capitalize())}{"" if live else " · in arrivo"}</p>
<h3 class="h h-s"><a href="{URLS[pid]}">{p["name"]}</a></h3>
<p>{p["subtitle"]}</p>
<div class="prow"><b class="pprice">{eur(p["price"])}</b>{btn}</div>
</article>'''

def tcard(href, title, text, art, cat="arrivo"):
    return f'''<article class="pcard" data-cat="{cat}">
<a class="pimg pimg-b" href="{href}" tabindex="-1">{art}</a>
<p class="lab">In arrivo</p>
<h3 class="h h-s"><a href="{href}">{title}</a></h3>
<p>{text}</p>
<div class="prow"><a class="btn btn-line pbtn" href="{href}">Avvisami al lancio</a></div>
</article>'''

def TEASER_DIARI(): return tcard("/linee/diari/", "Diari e scrapbook", "Per viaggi, ricordi e collezioni.", '<span class="cop" style="background:#F6BFD3"><span class="cop-foto"></span><span class="hand">ricordi</span></span>', "arrivo diari")
def TEASER_ADESIVI(): return tcard("/linee/adesivi/", "Adesivi · Vita vera", "13 adesivi per pc, agenda e borraccia.", '<img class="cop-adesivo" src="/assets/img/adesivi/boh.webp" alt="" loading="lazy">', "arrivo adesivi")
def TEASER_MATR(): return tcard("/matrimonio/", "Matrimonio", "Agende e libri per i preparativi.", '<span class="cop cop-si" style="background:#2B4BF2"><span class="hand">sì.</span></span>', "arrivo matrimonio")

# Scheda senza data-pid, come Kakebo in due: compare nello shop anche se il prodotto non è nel backoffice.
def card_nuova(pid):
    p = PRODUCTS[pid]
    return f'''<article class="pcard" data-cat="giochi">
<a class="pimg pimg-b" href="{URLS[pid]}" tabindex="-1">{bollino("#F7A8C8", "novità", "bollino badge-b", 74)}<img src="/assets/img/{p["cover"]}" alt="Copertina di {p["name"]}" width="1020" height="1530" loading="lazy"></a>
<p class="lab">Giochi</p>
<h3 class="h h-s"><a href="{URLS[pid]}">{p["name"].replace("è stata lei", "è&nbsp;stata&nbsp;lei")}</a></h3>
<p>{p["subtitle"]}</p>
<div class="prow"><b class="pprice">{eur(p["price"])}</b>{add_btn(pid, "btn btn-ink pbtn", "Acquista", URLS[pid], "Su Amazon a breve")}</div>
</article>'''
# Prezzo di lancio: DUE_DOPO è il prezzo pieno annunciato, senza barrarlo (non è un prezzo già praticato).
# Il lancio finisce il 15 gennaio 2027 (deciso da Giulia). Per chiuderlo il 16: DUE_PREZZO = DUE_DOPO qui, e cent/price in functions/_lib/kakebo-due.js.
DUE_URL, DUE_PREZZO, DUE_DOPO = "/prodotti/kakebo-in-due/", 6.70, 9.90
DUE_LANCIO = f"Prezzo di lancio fino al 15 gennaio, poi {eur(DUE_DOPO)}" if DUE_PREZZO < DUE_DOPO else ""
# Scheda senza data-pid: lo shop automatico nasconderebbe i prodotti che il backoffice non pubblica.
CARD_DUE = f'''<article class="pcard" data-cat="digitali per-i-soldi">
<a class="pimg pimg-b pimg-tel" href="{DUE_URL}" tabindex="-1"><img src="/assets/img/in-due/telefono.webp" alt="Kakebo in due aperto sul telefono" width="600" height="1130" loading="lazy"></a>
<p class="lab">Prodotti digitali</p>
<h3 class="h h-s"><a href="{DUE_URL}">Kakebo in due</a></h3>
<p>Le spese di coppia, scritte insieme</p>
<p class="due-lancio">{DUE_LANCIO}</p>
<div class="prow"><b class="pprice">{eur(DUE_PREZZO)}</b><a class="btn btn-ink pbtn" href="{DUE_URL}" data-due>Acquista</a></div>
</article>'''
# ---------- catalogo: unico elenco dei prodotti in vendita, usato da shop e home ----------
# Prima quello che si può già comprare, poi le uscite in arrivo su Amazon. Un prodotto nuovo si aggiunge qui.
CATALOGO = [pcard("kakebo-2027"), pcard("lato-a-lato-b"), pcard("uno-due-tre-corea"), pcard("caso-chiuso"), CARD_DUE, card_nuova("visualizzato-2347"), card_nuova("venerdi-1759"), card_nuova("vostro-onore")]
def card_quiz(href):
    return f'''<a class="pcard pquiz" data-cat="" href="{href}"><span class="lab">Tre domande</span><b class="h h-m">Non sai quale scegliere?</b><span>Fai il quiz e scopri che anno sarà il tuo 2027.</span><span class="btn btn-blu">Fai il quiz</span></a>'''
def vetrina(schede, linea):
    """Schede grandi delle pagine di linea: sotto ogni prodotto, tre righe per scegliere."""
    out = ""
    for scheda, righe in schede:
        dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in righe)
        out += scheda.replace('<div class="prow">', f'<dl class="perche">{dl}</dl>\n<div class="prow">', 1)
    return f'<div class="shop-grid vetrina" data-linea="{linea}">{out}</div>'
def dentro(nome, frase, imgs, href, cta, colore):
    """Un libro aperto: le pagine vere, tutte alla stessa altezza."""
    pag = "".join(f'<img src="/assets/img/{f}" alt="{a}" width="{w}" height="{h}" style="--r:{w / h:.3f}" loading="lazy">' for f, a, w, h in imgs)
    return f'''<article class="aperto" style="--bg:{colore}"><div class="stack"><h3 class="h h-m">{nome}</h3><p>{frase}</p><a class="btn btn-ink" href="{href}">{cta}</a></div><div class="aperto-pag" tabindex="0" role="group" aria-label="Pagine interne">{pag}</div></article>'''

# ---------- recensioni e foto dei clienti: le sezioni compaiono solo quando qui c'è qualcosa ----------
# Esempio: RECENSIONI = [{"nome": "Martina", "testo": "Finalmente so dove finiscono i miei soldi.", "prodotto": "Kakebo 2027", "stelle": 5}]
RECENSIONI = []
# Esempio: UGC = [{"foto": "voi-1.jpg", "utente": "@martina"}]   (foto in site/assets/img/)
UGC = []
HASHTAG = "#ehilumen"

def tape(items):
    """Nastro nero che scorre, con i bollini dello studio tra una voce e l'altra."""
    cols = [("#F7A8C8", "#141414"), ("#D6F27E", "#141414"), ("#2B4BF2", "#FFF8F2")]
    seq = "".join(f'<span>{t}</span>{bollino(cols[i % 3][0], spark(cols[i % 3][1], 14), "bollino tape-b", 34)}' for i, t in enumerate(items))
    return f'<div class="tape" aria-label="Lumen in breve"><div class="tape-in">{seq}<span class="tape-copy" aria-hidden="true">{seq}</span></div></div>'

def recensioni_section():
    if not RECENSIONI: return ""
    cards = "".join(f'''<figure class="review"><div class="stars" aria-label="{r.get("stelle", 5)} stelle su 5">{"★" * r.get("stelle", 5)}</div><blockquote>«{r["testo"]}»</blockquote><figcaption><b>{r["nome"]}</b> · {r.get("prodotto", "")}</figcaption></figure>''' for r in RECENSIONI)
    return f'''<section class="wrap"><div class="row-head"><h2 class="h h-l">Cosa dicono di Lumen.</h2></div><div class="reviews">{cards}</div></section>'''

def ugc_section():
    if not UGC: return ""
    tiles = "".join(f'''<figure class="ugc"><img src="/assets/img/{u["foto"]}" alt="Foto di {u.get("utente", "una cliente")} con un prodotto Lumen" loading="lazy"><figcaption>{u.get("utente", "")}</figcaption></figure>''' for u in UGC)
    return f'''<section class="bg-rosa"><div class="wrap"><div class="row-head"><div class="stack" style="gap:8px"><h2 class="h h-l">Lumen, a casa vostra.</h2><p style="margin:0;font-size:19px">Fotografa il tuo quaderno e taggaci con {HASHTAG}.</p></div></div><div class="ugc-grid">{tiles}</div></div></section>'''

# ================= HOME =================
# ---------- appena uscite (home) ----------
LAB = PRODUCTS["lato-a-lato-b"]; COR = PRODUCTS["uno-due-tre-corea"]
VIS = PRODUCTS["visualizzato-2347"]; VEN = PRODUCTS["venerdi-1759"]
def avvisami(pid, fonte, ok):
    """Lista d'attesa che sparisce da sola quando in config.js c'è il link Amazon del prodotto."""
    return f'<div data-finche-amazon="{pid}">' + signup("Avvisami all’uscita", ok, attesa=fonte) + '</div>'
def compra(pid, cls="btn btn-blu"):
    return add_btn(pid, cls, "Acquista · " + eur(PRODUCTS[pid]["price"]), URLS[pid], "Su Amazon a breve")
def drop_card(href, img, alt, w, h, bg, lab, titolo, testo, facts, cta, link, img_b=None):
    flip = f'<img class="nd-b" src="{img_b}" alt="" width="{w}" height="{h}" loading="lazy">' if img_b else ""
    chips = "".join(f"<span>{f}</span>" for f in facts)
    return f'''<article class="nd-card">
<a class="nd-art{" nd-flip" if img_b else ""}" href="{href}" style="--bg:{bg}" tabindex="-1"><img class="nd-a" src="{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy">{flip}</a>
<div class="nd-body"><p class="lab">{lab}</p><h3 class="h"><a href="{href}">{titolo}</a></h3><p class="nd-txt">{testo}</p>
<div class="facts">{chips}</div>
<div class="nd-act">{cta}{link}</div></div>
</article>'''
def drops_section():
    return f'''<section class="drops nd" id="drop" aria-labelledby="titolo-drop"><div class="wrap">
<div class="row-head"><div class="stack" style="gap:8px"><p class="lab" style="margin:0;color:var(--cobalto)">Novità</p><h2 class="h h-l" id="titolo-drop">Appena uscite.</h2></div><a class="jump-link" href="/shop/">Tutto lo shop</a></div>
<div class="nd-grid">
{drop_card(URLS["visualizzato-2347"], "/assets/img/" + VIS["cover"], "Copertina di Visualizzato alle 23:47, libro di enigmi di Lumen", 1020, 1530, "#E9E4FA", "Libro di enigmi", "Visualizzato alle 23:47", "Cinquanta piccoli casi d’amore moderno: leggi le chat, incroci gli orari, scopri chi mente.", [eur(VIS["price"]), "50 enigmi"], compra("visualizzato-2347"), f'<a class="jump-link" href="{URLS["visualizzato-2347"]}">Guarda dentro</a>')}
{drop_card(URLS["venerdi-1759"], "/assets/img/" + VEN["cover"], "Copertina di Venerdì, 17:59, libro di enigmi in ufficio di Lumen", 1020, 1530, "#DDF1E6", "Libro di enigmi", "Venerdì, 17:59", "Una lasagna sparita, un termostato a 16 gradi: cinquanta misteri d’ufficio da risolvere con la logica.", [eur(VEN["price"]), "50 enigmi"], compra("venerdi-1759"), f'<a class="jump-link" href="{URLS["venerdi-1759"]}">Guarda dentro</a>')}
{drop_card(URLS["lato-a-lato-b"], "/assets/img/drop/agenda-lato-vinile-a.jpg", "Copertina di Lato A / Lato B, edizione Vinile", 700, 1113, "#FCE6EE", "Agenda non datata", "Lato A / Lato B", "Da un lato le cose da fare, dall’altro quelle da vivere. Quando vuoi cambiare lato, giri l’agenda.", [eur(LAB["price"]), "208 pagine"], compra("lato-a-lato-b"), f'<a class="jump-link" href="{URLS["lato-a-lato-b"]}">Guarda dentro</a>', img_b="/assets/img/drop/agenda-lato-vinile-b.jpg")}
{drop_card(URLS["uno-due-tre-corea"], "/assets/img/" + COR["cover"], "Copertina di Uno, due, tre, Corea!, diario di viaggio di Lumen", 700, 1081, "#E6EBFC", "Diario di viaggio", "Uno, due, tre, Corea!", "Trenta giorni su doppia pagina, i quattro scatti della cabina foto e un timbro per ogni posto.", [eur(COR["price"]), "128 pagine"], compra("uno-due-tre-corea"), f'<a class="jump-link" href="{URLS["uno-due-tre-corea"]}">Guarda dentro</a>')}
</div></div></section>'''

# ---------- home: quiz "scegli il tuo anno" ----------
QUIZ = [("Il 2027, per te, è l’anno in cui…", [("k", "metto in ordine i conti"), ("ab", "mi organizzo, ma senza rinunciare a niente"), ("kr", "finalmente parto")]),
        ("Sabato mattina ti trovo…", [("k", "al mercato, con la lista"), ("ab", "al brunch con le amiche"), ("kr", "a confrontare voli e ostelli")]),
        ("L’app che apri di più è…", [("k", "quella della banca"), ("ab", "calendario e note"), ("kr", "mappe, con mille posti salvati")])]
QUIZ_RIS = {"k": ("kakebo-2027", "Sei da Kakebo.", "Due minuti la sera e a fine mese sai dove sono finiti i soldi. Il resto viene da sé.", "/assets/img/" + K["cover"]),
            "ab": ("lato-a-lato-b", "Sei da Lato A / Lato B.", "Da un lato le cose da fare, dall’altro quelle da vivere. Le giri entrambe, ogni settimana.", "/assets/img/drop/agenda-lato-vinile-a.jpg"),
            "kr": ("uno-due-tre-corea", "Sei da Uno, due, tre, Corea!", "Trenta giorni da riempire di timbri, quattro scatti e posti da non dimenticare.", "/assets/img/" + COR["cover"])}
def quiz_section():
    qs = "".join(f'''<fieldset class="qz-q" data-q="{i}"><legend><span class="qz-n">{i+1}/3</span>{q}</legend><div class="qz-opts">'''
                 + "".join(f'<button type="button" class="qz-o" data-v="{v}">{t}</button>' for v, t in opts) + '</div></fieldset>'
                 for i, (q, opts) in enumerate(QUIZ))
    ris = "".join(f'''<div class="qz-res" data-res="{k}" hidden><img src="{img}" alt="Copertina di {PRODUCTS[pid]["name"]}" width="200" height="310" loading="lazy">
<div class="stack" style="gap:12px"><p class="hand" style="margin:0;font-size:28px;color:var(--cobalto)">il tuo 2027:</p><h3 class="h h-m" style="margin:0">{tit}</h3><p style="margin:0">{txt}</p>
<div class="drop-actions"><a class="btn btn-blu" href="{URLS[pid]}">Scoprilo</a><button type="button" class="jump-link qz-again" data-qz-reset>Rifai il quiz</button></div></div></div>'''
                  for k, (pid, tit, txt, img) in QUIZ_RIS.items())
    return f'''<section class="qz-sec" id="quiz" aria-labelledby="titolo-quiz"><div class="wrap"><div class="qz-box" data-quiz>
<div class="qz-head stack" style="gap:8px"><p class="lab" style="margin:0">Tre domande, dieci secondi</p><h2 class="h h-l" id="titolo-quiz">Che anno sarà<br>il tuo 2027?</h2></div>
<div class="qz-body">{qs}{ris}</div>
<span class="qz-deco" aria-hidden="true">{bollino("#D6F27E", spark("#141414", 22), "bollino", 86)}</span>
</div></div></section>'''

# ---------- home: una settimana con Lumen ----------
SETT = [("lunedì", "i conti", "foto-kakebo-aperto", "Due mani compilano la pagina di gennaio del Kakebo 2027, con un caffè e un evidenziatore lime", "spesa al mercato 23,40 €… ok, ci sta", K_URL, "Kakebo 2027"),
        ("venerdì", "le serate", "foto-lato-a-settimana", "La settimana di Lato A / Lato B compilata a mano, con una tazza di caffè sul tavolo", "aperitivo con Marta: detto sì ✓", URLS["lato-a-lato-b"], "Lato A / Lato B"),
        ("giorno 1", "il viaggio", "foto-corea-giorno", "Il primo giorno del diario Uno, due, tre, Corea! compilato, con le foto della cabina e il timbro di Bukchon", "Hongdae, cabina foto ×4, timbro preso!", URLS["uno-due-tre-corea"], "Uno, due, tre, Corea!")]
def settimana_section():
    cards = "".join(f'''<figure class="wk-card wk-{i}"><a href="{u}" class="wk-page">{foto(f, alt, sizes="(max-width: 800px) 100vw, 33vw")}</a>
<span class="wk-note hand" aria-hidden="true">{nota}</span>
<figcaption><span class="lab">{g}</span><b>{tema}</b><a class="jump-link" href="{u}">{nome}</a></figcaption></figure>'''
                    for i, (g, tema, f, alt, nota, u, nome) in enumerate(SETT))
    return f'''<section class="wk-sec" aria-labelledby="titolo-sett"><div class="wrap">
<div class="row-head"><div class="stack" style="gap:8px"><p class="lab" style="margin:0;color:var(--cobalto)">Dentro i quaderni</p><h2 class="h h-l" id="titolo-sett">Una settimana con Lumen.</h2></div><span class="hand" style="font-size:28px;color:var(--cobalto)">pagine vere, penna vera</span></div>
<div class="wk-grid">{cards}</div></div></section>'''
# Apertura della home: un prodotto, una domanda, un pulsante. Il Kakebo resta qui fino a metà gennaio,
# poi si cambiano titolo, frase, link e copertina con il prodotto da spingere.
home = f'''<section class="hero6" aria-labelledby="titolo-home"><div class="wrap h6-grid">
<div class="h6-copy">
<h1 class="h" id="titolo-home">Dove sono finiti <em>i soldi?</em></h1>
<p class="lead">Con il Kakebo 2027 lo sai. Bastano una penna e due minuti la sera.</p>
<div class="h6-act"><a class="btn btn-blu" href="{K_URL}">Scopri il Kakebo</a><a class="jump-link" href="/shop/">Tutto lo shop</a></div>
</div>
<a class="h6-book" href="{K_URL}" tabindex="-1"><img src="/assets/img/{K["cover"]}" srcset="/assets/img/kakebo-copertina-640.jpg 640w, /assets/img/{K["cover"]} 919w" sizes="(max-width: 800px) 62vw, 400px" width="919" height="1388" alt="Copertina del Kakebo 2027 di Lumen, blu cobalto con uno scontrino" fetchpriority="high"></a>
</div></section>
<div class="tapes tapes-1">{tape(["Agende e planner", "Diari e scrapbook", "Libri e giochi", "Open call illustratori", "Carta, non app", "#ehilumen"]).replace('class="tape"', 'class="tape tape-2"', 1)}</div>
{drops_section()}
{quiz_section()}

<section class="wrap" aria-labelledby="titolo-shop">
<div class="row-head"><h2 class="h h-l" id="titolo-shop">Lo shop di Lumen.</h2><a class="jump-link" href="/shop/">Vedi tutto lo shop</a></div>
<div class="shop-grid">{"".join(CATALOGO)}{card_quiz("#quiz")}</div>
</section>

{settimana_section()}

<section class="wrap" aria-labelledby="titolo-mondo" style="padding-top:0">
<div class="row-head"><h2 class="h h-l" id="titolo-mondo">Carta, caffè e conti in ordine.</h2><span class="hand" style="font-size:28px;color:var(--cobalto)">il mondo di Lumen</span></div>
<div class="mosaic">
{foto("foto-lato-b-divano", "Il Lato B di Lato A / Lato B, blu con il disco rosa, su una coperta di lino accanto a un evidenziatore", sizes="(max-width: 800px) 50vw, 50vw")}
{foto("foto-caffe-scontrini", "Scontrini, monete, un croissant e una macchina fotografica rosa su un tavolino al sole", sizes="(max-width: 800px) 50vw, 50vw")}
</div>
</section>



<section class="wrap" id="linee" aria-labelledby="titolo-cat">
<div class="row-head"><h2 class="h h-l" id="titolo-cat">Esplora per categoria.</h2></div>
<div class="cats-nav">
<a href="/linee/agende/" class="c-blu" style="--deco:#F7A8C8"><span class="lab" style="color:var(--lime)">Novità</span><b>Agende e planner</b></a>
<a href="/linee/giochi/" style="background:var(--lilla);--deco:#2B4BF2"><span class="lab">Disponibile</span><b>Giochi</b></a>
<a href="/linee/diari/" style="background:var(--lime);--deco:#2B4BF2"><span class="lab">In arrivo</span><b>Diari e scrapbook</b></a>
<a href="/matrimonio/" style="background:var(--gomma);--deco:#FFF8F2"><span class="lab">In arrivo</span><b>Matrimonio</b></a>
<a href="/linee/adesivi/" class="c-bianco" style="--deco:#D6F27E"><span class="lab">In arrivo</span><b>Adesivi</b></a>
<a href="/illustratori/" class="c-ink" style="--deco:#2B4BF2"><span class="lab" style="color:var(--lime)">Open call</span><b>Illustra con Lumen</b></a>
<a href="https://studio.ehilumen.com/" class="c-blu" style="--deco:#D6F27E"><span class="lab" style="color:var(--lime)">Marketing</span><b>Lumen Studio</b></a>
</div>
</section>

<section class="bg-white metodo-corto" aria-labelledby="titolo-metodo"><div class="wrap split">
<div class="pages-fan">
<img src="/assets/img/kakebo-pag-mese.jpg" alt="Pagina di apertura di gennaio: calendario del mese e spazio per le entrate" loading="lazy">
<img src="/assets/img/kakebo-pag-settimana.jpg" alt="Pagina settimanale: un riquadro per ogni giorno con le quattro categorie a colori" loading="lazy">
<img src="/assets/img/kakebo-pag-esempio.jpg" alt="Esempio di giornata compilata nel kakebo" loading="lazy">
</div>
<div class="stack">
<p class="lab" style="color:var(--cobalto);margin:0">Il Kakebo in breve</p>
<h2 class="h h-l" id="titolo-metodo">Prima, durante, dopo.</h2>
<ol class="rhythm">
<li><b>Prima.</b> A inizio mese fai il piano.</li>
<li><b>Durante.</b> Ogni sera scrivi le spese e colori la categoria. {DOTS}</li>
<li><b>Dopo.</b> A fine mese tiri le somme e rispondi a quattro domande.</li>
</ol>
<a class="btn btn-blu" href="{K_URL}" style="align-self:flex-start">Come funziona il Kakebo</a>
</div>
</div></section>

<section class="bg-ink" aria-labelledby="titolo-opencall"><div class="wrap split">
<div class="stack" style="gap:24px">
<img class="ed-sticker" src="/assets/brand/lumen-bollino-cobalto.svg" alt="" width="150" height="150" loading="lazy">
<p class="lab" style="color:var(--lime);margin:0">Open call illustratori</p>
<h2 class="h h-l" id="titolo-opencall">Disegni? La prossima agenda può avere il tuo segno.</h2>
<p class="lead" style="color:#D8D3CC">Cerchiamo illustratrici e illustratori per un’agenda, un diario, uno scrapbook o un planner. Puoi illustrare un prodotto Lumen o creare il tuo insieme a noi.</p>
<a class="btn btn-lime" href="/illustratori/" style="align-self:flex-start">Vai alla open call</a>
</div>
<ol class="steps-mini">
<li><b>01</b><span>Ci mandi il tuo portfolio</span></li>
<li><b>02</b><span>Scegliamo insieme il formato</span></li>
<li><b>03</b><span>Mettiamo tutto per iscritto</span></li>
<li><b>04</b><span>Tu disegni, noi impaginiamo e prepariamo la stampa</span></li>
</ol>
</div></section>

<section class="wrap" aria-labelledby="titolo-regalo">
<a class="photo-banner" href="/shop/">
{foto("foto-regalo", "Il Kakebo 2027 e Caso Chiuso legati da un nastro rosa, tra luci e rametti di abete, con un caffè", cls="photo", sizes="100vw")}
<div class="over stack"><p class="lab" style="color:var(--cobalto);margin:0">Da regalare</p><h2 class="h h-m" id="titolo-regalo">Un regalo che si usa tutto l’anno.</h2><span class="go">Scegli dallo shop →</span></div>
</a>
</section>

{recensioni_section()}{ugc_section()}<section class="sheet-sec" aria-labelledby="titolo-adesivi"><div class="wrap">
<div class="row-head"><div class="stack" style="gap:8px"><p class="lab" style="margin:0;color:var(--cobalto)">Il foglio adesivi</p><h2 class="h h-l" id="titolo-adesivi">Staccali. Spostali.<br>Fai un po’ di casino.</h2></div><button class="btn btn-ink" type="button" data-sheet-reset>Rimetti a posto</button></div>
<div class="sheet" data-sheet>
<img data-drag class="st st-img" style="--x:2%;--y:4%;--xm:2%;--ym:2%;--r:-6deg;width:clamp(121px,16.56vw,212px)" src="/assets/img/adesivi/pausa-pranzo-sacra.webp" alt="pausa pranzo sacra" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:22%;--y:6%;--xm:44%;--ym:3%;--r:3deg;width:clamp(156px,21.25vw,272px)" src="/assets/img/adesivi/batteria-sociale.webp" alt="batteria sociale 12%" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:47%;--y:6%;--xm:40%;--ym:17%;--r:-2deg;width:clamp(170px,23.12vw,296px)" src="/assets/img/adesivi/37-schede-aperte.webp" alt="37 schede aperte, tutte importanti" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:75%;--y:4%;--xm:4%;--ym:24%;--r:5deg;width:clamp(120px,16.41vw,210px)" src="/assets/img/adesivi/boh.webp" alt="boh." draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:25%;--y:40%;--xm:50%;--ym:30%;--r:-4deg;width:clamp(120px,16.41vw,210px)" src="/assets/img/adesivi/ctrl-z.webp" alt="ctrl Z sulla settimana, grazie" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:45%;--y:34%;--xm:52%;--ym:44%;--r:6deg;width:clamp(97px,13.2vw,169px)" src="/assets/img/adesivi/torno-subito.webp" alt="cartello torno subito (forse)" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:62%;--y:62%;--xm:6%;--ym:40%;--r:-5deg;width:clamp(66px,9.06vw,116px)" src="/assets/img/adesivi/bevi-poi-vedi.webp" alt="bevi. poi vedi" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:3%;--y:54%;--xm:4%;--ym:62%;--r:-3deg;width:clamp(145px,19.77vw,253px)" src="/assets/img/adesivi/wifi-emotivo.webp" alt="wi-fi emotivo: una tacca" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:5%;--y:84%;--xm:8%;--ym:72%;--r:2deg;width:clamp(146px,19.84vw,254px)" src="/assets/img/adesivi/non-rispondo.webp" alt="non rispondo, sto vivendo." draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:32%;--y:78%;--xm:34%;--ym:82%;--r:-2deg;width:clamp(152px,20.7vw,265px)" src="/assets/img/adesivi/lavoro-da-casa.webp" alt="lavoro da casa (e dal divano)" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:76%;--y:74%;--xm:40%;--ym:92%;--r:-4deg;width:clamp(110px,14.92vw,191px)" src="/assets/img/adesivi/piano-piano.webp" alt="piano piano" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:85%;--y:48%;--xm:86%;--ym:36%;--r:0deg;width:clamp(22px,3.05vw,39px)" src="/assets/img/adesivi/stella-mandarino.webp" alt="" draggable="false" loading="lazy">
<img data-drag class="st st-img" style="--x:93%;--y:8%;--xm:90%;--ym:64%;--r:0deg;width:clamp(19px,2.66vw,34px)" src="/assets/img/adesivi/stella-cobalto.webp" alt="" draggable="false" loading="lazy">
</div>
<p class="fine" style="margin-top:12px">Qui li sposti con il dito. Sul foglio vero fai lo stesso, ma su pc, agenda e borraccia.</p>
</div></section>
<section class="bg-white" aria-labelledby="titolo-storia"><div class="wrap split">
<div class="stack">
<h2 class="h h-l" id="titolo-storia">Da una pagina a Lumen.</h2>
<p class="lead">Tutto è iniziato con il desiderio di fare un libro. Da quelle prime pagine sono nate altre idee da sfogliare, usare e regalare. È così che ha preso forma Lumen.</p>
<a class="jump-link" href="/chi-siamo/" style="align-self:flex-start">Leggi la storia di Lumen</a>
</div>
<div class="promise">
<div>{bollino("#2B4BF2", spark("#FFF8F2", 22), "bollino", 58)}<h3>Carta, non app</h3><p>Oggetti che si usano con una penna e restano sullo scaffale.</p></div>
<div>{bollino("#F7A8C8", spark("#2B4BF2", 22), "bollino", 58)}<h3>Pochi pezzi, fatti bene</h3><p>Ogni quaderno è progettato pagina per pagina.</p></div>
<div>{bollino("#D6F27E", spark("#141414", 22), "bollino", 58)}<h3>Fatte a più mani</h3><p>Con artisti e creator, e il loro nome sul prodotto.</p></div>
<div>{bollino("#141414", spark("#D6F27E", 22), "bollino", 58)}<h3>Da regalare</h3><p>Puoi indicare il destinatario direttamente su Amazon.</p></div>
</div>
</div></section>
''' + newsletter("Il prossimo drop, prima di tutti.", "Una mail quando esce qualcosa di nuovo, con le anteprime di Lumen e qualche pagina da stampare in regalo.")
pages.append(page("/", "Lumen | Kakebo 2027, agende, planner e libri di carta",
                  "Lumen è uno studio italiano indipendente che crea agende, planner, diari e libri di giochi. Il primo quaderno: il Kakebo 2027, il metodo giapponese per risparmiare.",
                  home, "home"))

# ================= KAKEBO 2027 =================
inside = [("Un piano per ogni mese", "entrate, spese fisse e obiettivo di risparmio, prima di cominciare"),
          ("Pagine settimanali", "un giorno per riquadro, con le 4 categorie a colori e le somme della domenica"),
          ("Bilancio mensile", "il mese in numeri e le quattro domande per fare meglio il mese dopo"),
          ("Calendario 2027 e scadenze", "bollo, assicurazione, rinnovi, compleanni: tutto in un posto"),
          ("Obiettivi di risparmio", "fino a tre obiettivi, con il conto di quanto manca"),
          ("Abbonamenti e spese ricorrenti", "le piccole spese che pesano, finalmente visibili"),
          ("Riepilogo dell’anno", "dodici mesi uno accanto all’altro e il totale per categoria"),
          ("Lista dei desideri", "la regola dei 30 giorni per gli acquisti d’impulso, più prestiti e note")]
inside_html = "".join(f'<li>{spark("#2B4BF2", 14)}<div><b>{t}</b><span>{d}</span></div></li>' for t, d in inside)
kspecs = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in K["specs"])
faq = [("Cos’è il kakebo e come si legge?", "Si legge kakèibo e vuol dire più o meno «libro dei conti di casa». È un metodo giapponese del 1904 ideato da Hani Motoko, considerata la prima giornalista donna del Giappone: si scrive a mano ogni spesa, la si divide in quattro categorie e a fine mese ci si fanno quattro domande."),
       ("Serve essere bravi con i numeri?", "No. Bastano somme e sottrazioni, e all’inizio del quaderno trovi le istruzioni e una giornata d’esempio già compilata. Servono due minuti la sera e una penna."),
       ("Le pagine sono datate?", "Sì: il quaderno copre tutto il 2027, dal 1° gennaio al 31 dicembre, con una pagina settimanale per ogni settimana dell’anno. Se cominci più avanti, parti dal mese in cui sei."),
       ("Va bene per una coppia o una famiglia?", "Sì, il kakebo nasce proprio per il bilancio di casa. Potete usarne uno in due, tenendo insieme entrate e spese comuni."),
       ("Quali sono le quattro categorie?", "Necessità (spesa, farmacia, trasporti), Optional (ristoranti, shopping, sfizi), Cultura (libri, corsi, mostre) ed Extra (imprevisti, regali, riparazioni). Ogni spesa ha il suo pallino colorato."),
       ("Posso regalarlo?", "Certo, è un regalo utile per l’inizio dell’anno. Su Amazon puoi farlo spedire direttamente all’indirizzo della persona che lo riceverà."),
       ("Dove lo compro?", "Su Amazon: premi Acquista e si apre la pagina del Kakebo 2027. La stampa e la spedizione sono gestite da Amazon.")]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)
prod_ld = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": "Kakebo 2027", "brand": {"@type": "Brand", "name": "Lumen"},
    "image": f"{DOMAIN}/assets/img/{K['cover']}", "description": K["desc"],
    "offers": {"@type": "Offer", "price": f"{K['price']:.2f}", "priceCurrency": "EUR", "url": f"{DOMAIN}{K_URL}",
               "availability": "https://schema.org/InStock" if K_LIVE else "https://schema.org/PreOrder"}}, ensure_ascii=False)
k_status = "Lumen Agende · disponibile" if K_LIVE else "Lumen Agende · in arrivo"

kakebo = f'''<section class="wrap product-intro">
<p class="crumb"><a href="/">Home</a> / <a href="/linee/agende/">Agende e planner</a> / Kakebo 2027</p>
<div class="pdp" data-view-content="kakebo-2027" data-price="{K["price"]}">
<div class="product-cover k-cover"><img src="/assets/img/{K["cover"]}" alt="Copertina del Kakebo 2027: titolo bianco e lime su fondo blu e uno scontrino con le spese colorate" width="919" height="1388" fetchpriority="high"></div>
<div class="buy">
<p class="lab">{k_status}</p>
<h1 class="h h-l">Kakebo 2027.</h1>
<p class="lead">Il quaderno dei conti di casa. Il metodo giapponese per risparmiare, una spesa alla volta.</p>
<ul class="product-points"><li>Due minuti la sera, una penna e gli scontrini della giornata</li><li>Tutto il 2027, settimana per settimana, con 4 categorie a colori</li><li>196 pagine interamente a colori, formato 15,2 × 22,9 cm</li></ul>
<div class="price">{eur(K["price"])} <span>IVA inclusa</span></div>
<div class="purchase" id="acquista">
{"" if K_LIVE else '<p style="margin:0;font-weight:700">Esce a breve. Lascia la tua email: ti avviso appena è disponibile.</p>'}
{kakebo_cta()}
<a class="shipping-link" href="/spedizioni-e-resi/">Informazioni su spedizioni e resi</a>
</div>
</div>
</div>
</section>

<section class="wrap" style="padding-top:0" aria-label="Il Kakebo 2027 in foto">
<div class="photo-row">
{foto("foto-kakebo-bar", "Il Kakebo 2027 su un tavolino da bar in pietra, con una mano che tiene una penna blu", sizes="(max-width: 800px) 100vw, 33vw")}
{foto("foto-kakebo-aperto", "Il kakebo aperto sulla pagina di gennaio, compilato a mano con le spese della settimana", sizes="(max-width: 800px) 100vw, 33vw")}
{foto("foto-kakebo-tavolo-v", "Il Kakebo 2027 chiuso su un tavolo chiaro, con una penna blu", sizes="(max-width: 800px) 100vw, 33vw")}
</div>
</section>

<section class="wrap split proof">
<div class="stack">
<p class="lab">Perché funziona</p>
<h2 class="h h-l">I soldi non spariscono. Smettono di essere invisibili.</h2>
<p class="lead">Un caffè al bar è niente. Quando diventa una riga sulla pagina, e poi una colonna a fine mese, cambia tutto. Il kakebo non ti chiede di rinunciare a tutto: ti chiede di <strong>decidere</strong>. Prima di spendere, mentre spendi, dopo.</p>
<p class="lead">E se una settimana salti, va bene: si riprende dalla pagina dopo. <span class="hand" style="font-size:30px;color:var(--cobalto)">il kakebo non giudica, conta.</span></p>
</div>
<img class="page-shot" src="/assets/img/kakebo-pag-esempio.jpg" alt="Una giornata compilata nel kakebo, con il piano del mese in breve" loading="lazy">
</section>

<section class="bg-white"><div class="wrap">
<h2 class="h h-l" style="margin-bottom:32px">Il ritmo del kakebo.</h2>
<div class="grid">
<div class="step c-blu"><span class="h" style="font-size:40px">1 · Prima.</span><h3>Il piano del mese</h3><p>Entrate, spese fisse e quanto vuoi risparmiare. Ne esce il budget giornaliero.</p></div>
<div class="step c-rosa"><span class="h" style="font-size:40px">2 · Durante.</span><h3>Le spese di ogni giorno</h3><p>Due minuti la sera: una riga per spesa, il pallino della categoria, il totale.</p></div>
<div class="step c-lime"><span class="h" style="font-size:40px">3 · Dopo.</span><h3>Il bilancio del mese</h3><p>Le somme per categoria e le quattro domande per fare meglio il mese dopo.</p></div>
</div>
</div></section>

<section class="bg-blu"><div class="wrap split">
<div class="stack">
<p class="lab" style="color:var(--lime);margin:0">Il cuore del metodo</p>
<h2 class="h h-l">Quattro domande, ogni mese.</h2>
<ol class="q4">
<li><b>Quanti soldi hai a disposizione?</b><span>Entrate meno spese fisse: la cifra con cui giochi davvero.</span></li>
<li><b>Quanto vorresti risparmiare?</b><span>Decidilo prima, non dopo. Mettilo da parte come fosse una bolletta.</span></li>
<li><b>Quanto stai spendendo?</b><span>Lo scopri giorno per giorno, scrivendo.</span></li>
<li><b>Come puoi migliorare?</b><span>Basta un’abitudine piccola, scelta con cura, per il mese dopo.</span></li>
</ol>
</div>
<div class="stack" style="gap:18px">
<h3 class="h h-m">E quattro colori.</h3>
<div class="cats">
<div style="--c:#2B4BF2"><i>N</i><b>Necessità</b><span>spesa, farmacia, trasporti, casa</span></div>
<div style="--c:#F7A8C8"><i>O</i><b>Optional</b><span>ristoranti, aperitivi, shopping, sfizi</span></div>
<div style="--c:#D6F27E"><i>C</i><b>Cultura</b><span>libri, corsi, cinema, mostre</span></div>
<div style="--c:#FF7A45"><i>E</i><b>Extra</b><span>imprevisti, regali, riparazioni</span></div>
</div>
</div>
</div></section>

<section class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Cosa c’è dentro.</h2>
<div class="split" style="align-items:flex-start">
<ul class="inside">{inside_html}</ul>
<div class="stack" style="gap:8px;flex:1 1 480px;min-width:0">
<div class="strip" tabindex="0" aria-label="Pagine interne del Kakebo 2027, scorri per vederle tutte">
<img src="/assets/img/kakebo-pag-mese.jpg" alt="Apertura del mese di gennaio" loading="lazy">
<img src="/assets/img/kakebo-pag-settimana.jpg" alt="Pagina settimanale" loading="lazy">
<img src="/assets/img/kakebo-pag-bilancio.jpg" alt="Gennaio in numeri: bilancio del mese" loading="lazy">
<img src="/assets/img/kakebo-pag-domande.jpg" alt="Le quattro domande di fine mese" loading="lazy">
<img src="/assets/img/kakebo-pag-categorie.jpg" alt="Le quattro categorie di spesa" loading="lazy">
<img src="/assets/img/kakebo-pag-desideri.jpg" alt="Lista dei desideri e regola dei 30 giorni" loading="lazy">
</div>
<span class="hand" style="font-size:26px;color:var(--cobalto)">scorri per sfogliarlo →</span>
</div>
</div>
</section>

<section class="wrap product-details">
<h2 class="h h-m">Dettagli e domande.</h2>
<div class="details-grid">
<table class="specs"><tbody>{kspecs}</tbody></table>
<div>{faq_html}</div>
</div>
</section>
<section class="wrap" style="padding-top:0" aria-label="Kakebo in due"><a class="due-band" href="/prodotti/kakebo-in-due/"><span class="stack" style="gap:8px"><b class="h h-m">Le spese le fate in due?</b><span>Kakebo in due è lo stesso metodo in versione digitale: scrivete tutti e due, anche dal telefono, e vedete subito se siete pari. 6,70 € fino al 15 gennaio.</span></span><span class="btn btn-ink">Scopri Kakebo in due</span></a></section>
{add_btn("kakebo-2027", "mobile-buy btn btn-blu", "Acquista") if K_LIVE else '<a href="#acquista" class="mobile-buy btn btn-blu">Avvisami all’uscita</a>'}
''' + newsletter("Il 2027 comincia su carta.", "Il Kakebo 2027 è in arrivo. Iscriviti: ti scrivo appena esce, prima dei social." if not K_LIVE else "Iscriviti per ricevere le novità di Lumen.", "Avvisami", "Sei in lista! Ti scrivo appena esce.")
pages.append(page(K_URL, "Kakebo 2027 · il quaderno dei conti di casa | Lumen",
                  "Kakebo 2027 di Lumen: il metodo giapponese per risparmiare. 196 pagine a colori, un piano per ogni mese, 4 categorie e 4 domande. 16,90 €.",
                  kakebo, "prodotto", "og-kakebo.jpg",
                  f'<script type="application/ld+json">{prod_ld}</script>\n<script type="application/ld+json">{faq_ld}</script>\n'))

# ================= SHOP =================
# Il catalogo con le categorie apre la pagina, poi garanzie, scelta tra Kakebo di carta e digitale, ispirazioni, quiz, regalo, domande (deciso da Giulia, 23/12/2026).
# Categorie del catalogo: un prodotto può stare in più categorie (data-cat). Ognuna ha il suo link diretto: /shop/#per-i-soldi, /shop/#digitali…
VIS = PRODUCTS["visualizzato-2347"]
VO = PRODUCTS["vostro-onore"]
UM = PRODUCTS["venerdi-1759"]
VO_NOME = VO["name"].replace("è stata lei", "è&nbsp;stata&nbsp;lei")   # nei titoli si va a capo solo dopo la virgola
CATEGORIE = [("", "Tutto"), ("per-i-soldi", "Per i soldi"), ("agende", "Agende e planner"), ("giochi", "Giochi"), ("digitali", "Prodotti digitali"), ("arrivo", "In arrivo")]
filtri_html = "".join(f'<button type="button" data-filter="{k}" aria-pressed="{"false" if k else "true"}">{t}<small></small></button>' for k, t in CATEGORIE)
ISPIRA = [(K_URL, "un anno senza sorprese sul conto", "Kakebo 2027", "foto-kakebo-aperto", None),
          (URLS["lato-a-lato-b"], "girala: dall’altra parte ci sono le serate da ricordare", "Lato A / Lato B", "foto-lato-b-serate", None),
          (URLS["uno-due-tre-corea"], "trenta giorni, trenta timbri", "Uno, due, tre, Corea!", "foto-corea-caffe", None),
          (URLS["caso-chiuso"], "200 enigmi, una penna, nessun indizio gratis", "Caso Chiuso", None, "/assets/img/" + CC["cover"])]
def ispira_tile(u, frase, nome, ft, img):
    pic = foto(ft, "", sizes="(max-width: 800px) 70vw, 25vw") if ft else f'<img src="{img}" alt="" loading="lazy">'
    return f'<a class="isp" href="{u}"><span class="isp-img">{pic}</span><span class="isp-txt"><i class="hand">{frase}</i><b>{nome} →</b></span></a>'
# Carrello laterale di Kakebo in due: lo aprono i link con data-due (site/assets/js/due.js).
DUE_CARRELLO = f'''<dialog class="due-carrello" id="due-carrello" aria-labelledby="due-titolo" data-passo="1">
<div class="drawer-head"><h2 class="h h-s" id="due-titolo">Il tuo carrello</h2><button class="drawer-close" type="button" aria-label="Chiudi il carrello">×</button></div>
<div class="due-p1">
<div class="due-riga"><img src="/assets/img/in-due/copertina.jpg" alt="" width="1000" height="1120" loading="lazy"><div><b class="h h-s">Kakebo in due</b><span>Le spese di coppia, scritte insieme</span><b class="due-tot">{eur(DUE_PREZZO)}</b><span class="due-lancio">{DUE_LANCIO}</span></div></div>
<ul class="due-inclusi"><li>Una copia per tutti e due</li><li>Computer e telefono, con Google Fogli</li><li>Arriva subito, niente abbonamento</li></ul>
<form class="due-form" method="post" action="/api/kakebo-in-due" data-checkout="kakebo-in-due" data-price="{DUE_PREZZO:.2f}">
<label><input type="checkbox" required name="accept" value="yes"><span>Accetto le <a href="/prodotti/kakebo-in-due/condizioni/" target="_blank" rel="noopener">condizioni di vendita</a> e ho letto l’<a href="/privacy/" target="_blank" rel="noopener">informativa privacy</a>. Chiedo di ricevere subito il file e so che, con l’inizio della fornitura, perdo il diritto di recesso.</span></label>
<button class="btn btn-blu" type="submit">Acquista ora · {eur(DUE_PREZZO)}</button>
<p class="due-msg" role="alert"></p>
<p class="fine" style="margin:0">Pagamento sicuro con Stripe.</p>
</form>
</div>
<div class="due-p2"><button class="linkbtn" type="button" data-indietro>← Torna al carrello</button><div class="due-paga"></div></div>
<div class="due-p3"><p class="lead">Apri il foglio con il tuo account Google e premi “Crea una copia”. Poi invita l’altra persona: ne basta una per tutti e due.</p><p data-attesa>Preparo il tuo link…</p><a class="btn btn-blu" data-copia hidden target="_blank" rel="noopener">Crea la mia copia</a><p class="fine">Ti mandiamo lo stesso link anche via email.</p></div>
</dialog>
<script src="/assets/js/due.js?v={ver("assets/js/due.js")}" defer></script>'''
SHOP_FAQ = [("Dove si comprano i prodotti Lumen?", "I libri e le agende si comprano su Amazon: il pulsante Acquista di ogni scheda ti porta direttamente alla pagina giusta. Le novità arrivano su Amazon nei giorni dopo l’uscita: finché il link non c’è, il pulsante dice “Su Amazon a breve”. Kakebo in due è un file digitale: si compra qui sul sito e arriva subito via email."),
            ("Posso mandarlo in regalo a un’altra persona?", "Sì. Su Amazon, al momento dell’ordine, puoi inserire l’indirizzo di chi lo riceve e scegliere l’opzione regalo."),
            ("Come sono stampati?", "I quaderni sono stampati su richiesta, uno per ordine: niente magazzini pieni e niente copie buttate."),
            ("Le agende sono datate?", "Il Kakebo 2027 segue l’anno 2027. Lato A / Lato B è non datata: puoi iniziarla in qualsiasi mese."),
            ("Come faccio a sapere quando esce qualcosa di nuovo?", "Iscriviti alla newsletter in fondo alla pagina: scriviamo solo quando esce un prodotto nuovo.")]
shop_faq_html = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in SHOP_FAQ)
shop = f'''<section class="wrap product-intro" id="tutto" aria-labelledby="t-tutto">
<div class="row-head"><h1 class="h h-m" id="t-tutto">Tutto il catalogo.</h1></div>
<div class="filters" role="group" aria-label="Categorie">{filtri_html}</div>
<div class="shop-grid">{"".join(CATALOGO)}{card_quiz("/#quiz")}</div>
<div class="arrivi"><h2 class="h h-s">In arrivo.</h2><div class="shop-grid arrivi-grid" data-linea="arrivo">{TEASER_ADESIVI()}{TEASER_DIARI()}{TEASER_MATR()}</div></div>
</section>
<section class="wrap sec-trust" aria-label="Perché comprare da Lumen"><ul class="trust">
<li>{bollino("#2B4BF2", spark("#FFF8F2", 18), "bollino", 46)}<b>Progettato in Italia</b><span>ogni pagina disegnata da Lumen</span></li>
<li>{bollino("#F7A8C8", spark("#141414", 18), "bollino", 46)}<b>Acquisto sicuro</b><span>la carta su Amazon, i digitali con Stripe</span></li>
<li>{bollino("#D6F27E", spark("#141414", 18), "bollino", 46)}<b>Da regalare</b><span>spedisci a chi vuoi, con l’opzione regalo</span></li>
<li>{bollino("#141414", spark("#D6F27E", 18), "bollino", 46)}<b>Stampato su richiesta</b><span>niente copie buttate</span></li>
</ul></section>
<section class="wrap shelf" aria-labelledby="t-soldi"><div class="row-head"><div class="stack" style="gap:6px"><p class="lab" style="margin:0;color:var(--cobalto)">Per i soldi</p><h2 class="h h-m" id="t-soldi">Kakebo di carta o digitale?</h2></div></div>
<div class="scelta">
<article class="sc-carta"><a class="sc-img" href="{K_URL}" tabindex="-1">{foto("foto-kakebo-bar", "Il Kakebo 2027 su un tavolino da bar", sizes="(max-width: 800px) 100vw, 50vw")}</a>
<div class="stack"><p class="lab">Di carta</p><h3 class="h h-m"><a href="{K_URL}">Kakebo 2027</a></h3><p>Per chi vuole scrivere a mano: due minuti la sera, un quaderno per tutto l’anno.</p>
<div class="prow"><b class="pprice">{eur(K["price"])}</b>{add_btn("kakebo-2027", "btn btn-lime", "Acquista")}</div></div></article>
<article class="sc-due"><a class="sc-img" href="{DUE_URL}" tabindex="-1"><img src="/assets/img/in-due/copertina.jpg" alt="Kakebo in due: un foglio di spese compilato da Marta e Luca insieme" width="1000" height="1120" loading="lazy"></a>
<div class="stack"><p class="lab">Digitale</p><h3 class="h h-m"><a href="{DUE_URL}">Kakebo in due</a></h3><p>Per le coppie: scrivete tutti e due, anche dal telefono, e sapete subito se siete pari.</p>
<div class="prow"><b class="pprice">{eur(DUE_PREZZO)}<small class="due-lancio">{DUE_LANCIO}</small></b><a class="btn btn-blu" href="{DUE_URL}" data-due>Acquista</a></div></div></article>
</div></section>
<section class="wrap shelf" aria-labelledby="t-ispira"><div class="row-head"><div class="stack" style="gap:6px"><p class="lab" style="margin:0;color:var(--cobalto)">Lasciati ispirare</p><h2 class="h h-m" id="t-ispira">Una pagina alla volta.</h2></div></div>
<div class="rail rail-isp">{"".join(ispira_tile(*x) for x in ISPIRA)}</div></section>
<section class="wrap shelf" id="regalo" aria-labelledby="t-regalo"><a class="photo-banner" href="#tutto">{foto("foto-regalo-shop", "Il Kakebo 2027 e Caso Chiuso incartati con un nastro rosa", cls="photo", sizes="100vw")}<div class="over stack"><p class="lab" style="color:var(--cobalto);margin:0">Da regalare</p><h2 class="h h-m" id="t-regalo">Un regalo che si usa tutto l’anno.</h2><span class="go">Arriva direttamente a chi vuoi tu →</span></div></a></section>
<section class="wrap shop-faq" aria-labelledby="t-faq"><h2 class="h h-m" id="t-faq">Domande sullo shop.</h2><div class="faq">{shop_faq_html}</div></section>
{recensioni_section()}{DUE_CARRELLO}''' + newsletter()
pages.append(page("/shop/", "Shop · agende, planner e libri | Lumen", "Tutti i prodotti Lumen: il Kakebo 2027, agende e planner, diari e scrapbook, giochi e la linea matrimonio.", shop, "shop"))
# Cornice per le schede dei prodotti creati dal backoffice (functions/p/[id].js ci inserisce il prodotto). Non va nella sitemap.
page("/prodotto/", "Prodotto | Lumen", "Cose di carta, da scrivere, giocare, regalare.", '<!--PRODOTTO-->' + newsletter(), "prodotto", extra='<meta name="robots" content="noindex">\n')

# ================= PAGINE PRODOTTO DELLE NUOVE USCITE =================
SU_AMAZON = {"lato-a-lato-b", "uno-due-tre-corea"}   # già in vendita su Amazon (link in config.js)
def nuova_pdp(pid, crumb, lab, lead, points, alt_cover, cw, ch, pages_imgs, faq, title, desc_meta, dal_vivo=()):
    p = PRODUCTS[pid]; url = URLS[pid]
    specs = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in p["specs"])
    pts = "".join(f"<li>{x}</li>" for x in points)
    shots = "".join(f'<img src="/assets/img/{f}" alt="{a}" loading="lazy">' for f, a in pages_imgs)
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    vivo = ('<section class="wrap shelf dal-vivo" aria-labelledby="t-vivo"><div class="row-head"><h2 class="h h-m" id="t-vivo">Dal vivo.</h2><span class="hand" style="font-size:26px;color:var(--cobalto)">scorri →</span></div><div class="rail rail-isp">'
            + "".join(f'<figure class="isp-img vivo">{foto(f, a, sizes="(max-width: 800px) 70vw, 25vw")}</figure>' for f, a in dal_vivo) + '</div></section>') if dal_vivo else ""
    body = f'''<section class="wrap product-intro">
<p class="crumb"><a href="/">Home</a> / <a href="/linee/agende/">Agende e planner</a> / {p["name"]}</p>
<div class="pdp" data-view-content="{pid}" data-price="{p["price"]}">
<div class="product-cover"><img src="/assets/img/{p["cover"]}" alt="{alt_cover}" width="{cw}" height="{ch}" fetchpriority="high"></div>
<div class="buy">
<p class="lab">{lab}</p>
<h1 class="h h-l">{p["name"]}</h1>
<p class="lead">{lead}</p>
<ul class="product-points">{pts}</ul>
<div class="price">{eur(p["price"])} <span>IVA inclusa</span></div>
<div class="purchase" id="acquista">
{add_btn(pid, "btn btn-blu", "Acquista · " + eur(p["price"]), "#avvisami", "Su Amazon a breve")}
<div id="avvisami">{avvisami(pid, "pdp-" + pid, "Fatto! Ti scrivo appena è su Amazon.")}</div>
<p class="fine" style="margin:0">Stampato su richiesta e spedito da Amazon.</p>
</div>
</div>
</div>
</section>
{vivo}
<section class="wrap product-details">
<h2 class="h h-m">Dentro.</h2>
<div class="page-shots">{shots}</div>
<div class="details-grid">
<table class="specs"><tbody>{specs}</tbody></table>
<div><p class="lead" style="margin-top:0">{p["desc"]}</p>{faqs}</div>
</div>
</section>''' + newsletter()
    ld = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": p["name"], "brand": {"@type": "Brand", "name": "Lumen"},
        "image": f"{DOMAIN}/assets/img/{p['cover']}", "description": p["desc"],
        "offers": {"@type": "Offer", "price": f"{p['price']:.2f}", "priceCurrency": "EUR", "url": f"{DOMAIN}{url}", "availability": "https://schema.org/InStock" if pid in SU_AMAZON else "https://schema.org/PreOrder"}}, ensure_ascii=False)
    pages.append(page(url, title, desc_meta, body, "prodotto", og=p["cover"], extra=f'<script type="application/ld+json">{ld}</script>\n'))

nuova_pdp("lato-a-lato-b", "Agende e planner", "Lumen Agende · edizione Vinile",
    "Un’agenda con due copertine e due inizi. Da un lato le cose da fare, dall’altro le cose da vivere: quando vuoi cambiare lato, giri l’agenda.",
    ["Lato A: 12 mesi e 52 settimane, ognuna su doppia pagina, più scadenze, liste e appunti",
     "Lato B: posti da provare con il voto in ciliegie, serate da ricordare, i sì che hai detto, outfit e desideri",
     "Non datata: inizi quando vuoi"],
    "Copertina di Lato A / Lato B, edizione Vinile: un disco nero con etichetta lime su fondo rosa", 700, 1113,
    [("drop/lato-ab-pag-mese.jpg", "Lato A: la doppia pagina del mese, con l’intenzione e i giorni da 1 a 31"),
     ("drop/lato-ab-pag-settimana.jpg", "Lato A: la settimana su doppia pagina, con energia del giorno e tracker di acqua, sport e nanna"),
     ("drop/lato-ab-pag-lato-b.jpg", "Lato B: le pagine Outfit e occasioni e Desideri senza scadenza")],
    [("Come funziona il lato B?", "Il lato B parte dal retro: giri l’agenda e trovi la sua copertina e il suo inizio. Le pagine dei due lati si incontrano a metà."),
     ("È datata?", "No. Scrivi tu le date: le 52 settimane seguono il ritmo 4, 4 e 5 settimane al mese, quindi puoi iniziare in qualunque momento."),
     ("Posso regalarla?", "Sì: su Amazon puoi spedirla direttamente all’indirizzo di chi la riceve.")],
    "Lato A / Lato B · agenda non datata a due facciate | Lumen",
    "Lato A / Lato B, agenda non datata a due facciate di Lumen: da un lato le cose da fare, dall’altro le cose da vivere. 208 pagine, 14 × 21,6 cm, edizione Vinile.",
    [("foto-lato-a-scrivania", "Lato A / Lato B tenuta in mano su una scrivania di legno, con caffè ed evidenziatore"),
     ("foto-lato-a-settimana", "La settimana del Lato A compilata a mano"),
     ("foto-lato-b-divano", "Il Lato B, blu con il disco rosa, su una coperta di lino"),
     ("foto-lato-b-serate", "Le pagine Serate da ricordare del Lato B, compilate con foto e scontrini"),
     ("foto-lato-a-croissant", "Lato A / Lato B su un tavolino di marmo, con croissant e caffè")])

nuova_pdp("uno-due-tre-corea", "Agende e planner", "Lumen Diari · diario di viaggio",
    "Il diario per chi parte per la Corea, o la sogna da anni. Da compilare giorno per giorno, con washi tape, sticker, scontrini e biglietti.",
    ["Prima di partire: date, valigia, kit tech, budget, posti da non perdere e le prime parole in coreano",
     "30 giorni su doppia pagina, con lo spazio per la striscia dei quattro scatti e il timbro del giorno",
     "Pagine per foto, beauty, shopping e tech, il viaggio in 10 voti e i biglietti da incollare"],
    "Copertina di Uno, due, tre, Corea!, diario di viaggio di Lumen", 700, 1081,
    [("corea/corea-pag-giorno.jpg", "La doppia pagina di un giorno: il momento più bello, shopping, beauty, cibo, i quattro scatti e il timbro"),
     ("corea/corea-pag-timbri.jpg", "La mappa dei timbri: dodici cerchi da timbrare per palazzo, hanok, tempio, mercato e altri posti")],
    [("Serve sapere il coreano?", "No: il diario è tutto in italiano. Il coreano compare nei titoli delle sezioni e nelle prime parole da imparare."),
     ("Cos’è la mappa dei timbri?", "Quattro pagine con 48 cerchi, uno per ogni posto da visitare: palazzi, hanok, mercati, mostre. Molti luoghi in Corea hanno un timbro per i visitatori, e il cerchio è lì per quello."),
     ("Posso regalarlo?", "Sì: su Amazon puoi spedirlo direttamente all’indirizzo di chi parte.")],
    "Uno, due, tre, Corea! · diario di viaggio per la Corea | Lumen",
    "Uno, due, tre, Corea!, il diario di viaggio di Lumen per la Corea del Sud: prima di partire, 30 giorni su doppia pagina, quattro scatti e timbri. 128 pagine a colori.",
    [("foto-corea-caffe", "Uno, due, tre, Corea! tenuto in mano su un tavolo di legno, con un caffè freddo"),
     ("foto-corea-giorno", "Il primo giorno del diario compilato, con le foto della cabina e il timbro di Bukchon"),
     ("foto-corea-passaporto", "Il diario accanto a un passaporto e al nastro washi")])

# ================= KAKEBO IN DUE (prodotto digitale) =================
DUE_FAQ = [("Serve un account Google?", "Sì, gratuito, per tutti e due. Il foglio si apre con Google Fogli, dal computer o dall’app sul telefono."),
           ("Dobbiamo comprarlo due volte?", "No. Una persona lo compra e crea la copia, poi la condivide con l’altra. Lavorate sullo stesso foglio."),
           ("Voi vedete le nostre spese?", "No. La copia sta nel vostro Google Drive: la vedete voi e chi decidete di invitare."),
           ("Dobbiamo scrivere proprio tutto?", "No, solo le spese che volete mettere in comune. Se una spesa è di uno solo, lo indicate e non entra nel conto tra voi due."),
           ("È da usare solo nel 2027?", "No. L’anno lo scegliete voi all’inizio. L’anno dopo aprite di nuovo il link e fate una copia pulita."),
           ("Si collega alla banca?", "No. Le spese si scrivono a mano, una riga alla volta: è così che ci si accorge di dove vanno i soldi."),
           ("E se preferiamo la carta?", f'C’è il <a href="{K_URL}">Kakebo 2027</a>, il quaderno: stesso metodo, con la penna.')]
DUE_SPECS = [("Cos’è", "un foglio Google, non un libro"), ("Come arriva", "link via email e sulla pagina di conferma"), ("Serve", "un account Google gratuito a testa"),
             ("Dove si usa", "computer, tablet e telefono con Google Fogli"), ("Dentro", "9 pagine, dalle spese al riepilogo dell’anno"), ("Costo", f"{eur(DUE_PREZZO)} una volta sola, niente abbonamento. {DUE_LANCIO}")]
due_faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in DUE_FAQ)
due_specs = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in DUE_SPECS)
due = f'''<section class="wrap product-intro">
<p class="crumb"><a href="/">Home</a> / <a href="/shop/#digitali">Prodotti digitali</a> / Kakebo in due</p>
<div class="pdp" data-view-content="kakebo-in-due" data-price="{DUE_PREZZO:.2f}">
<div class="due-cover"><img src="/assets/img/in-due/copertina.jpg" alt="Kakebo in due: Marta e Luca scrivono le spese nello stesso foglio, che dice Luca deve 85,17 € a Marta" width="1000" height="1120" fetchpriority="high"></div>
<div class="buy">
<p class="lab">Digitale · per computer e telefono</p>
<h1 class="h h-l">Kakebo in due.</h1>
<p class="lead">Smettete di chiedervi chi ha pagato cosa. Ognuno segna le sue spese, anche dal telefono, e Kakebo in due tiene il conto per tutti e due.</p>
<ul class="product-points"><li>Dividete a metà, in base alle entrate o come volete voi</li><li>Vedete quanto vi resta, settimana per settimana</li><li>Mettete da parte per tre obiettivi vostri</li></ul>
<div class="price">{eur(DUE_PREZZO)} <span>{DUE_LANCIO or "una volta sola, per tutti e due"}</span></div>
<a class="btn btn-blu" id="acquista" href="#acquista" data-due>Acquista · {eur(DUE_PREZZO)}</a>
<p class="fine" style="margin:0">È un file digitale, non un libro: arriva subito via email e si apre con Google Fogli, gratis.</p>
</div>
</div>
</section>

<section class="bg-white"><div class="wrap split due-split">
<div class="stack">
<h2 class="h h-l">«Ma questa chi l’ha pagata?»</h2>
<p class="lead">Lo scrivete una volta, quando succede. A fine mese non c’è niente da ricostruire: aprite la pagina del mese e c’è già scritto se siete pari.</p>
<p class="lead">Le spese personali restano personali: basta indicare per chi erano. Nessuno deve giustificare una giacca.</p>
</div>
<img class="page-shot" src="/assets/img/in-due/il-mese.jpg" alt="La pagina Il mese: entrate, spese fisse, quanto resta al giorno e la scritta Luca deve 85,17 € a Marta" width="1400" height="1448" loading="lazy">
</div></section>

<section class="wrap">
<h2 class="h h-l" style="margin-bottom:32px">Metà e metà non va bene a tutti.</h2>
<div class="grid">
<div class="step c-blu"><h3>Metà e metà</h3><p>Le spese comuni si dividono in due parti uguali.</p></div>
<div class="step c-rosa"><h3>In base alle entrate</h3><p>Chi guadagna di più mette di più. La percentuale si calcola da sola, mese per mese.</p></div>
<div class="step c-lime"><h3>Quota vostra</h3><p>60 e 40, 70 e 30: decidete voi e lo scrivete una volta.</p></div>
</div>
</section>

<section class="wrap" style="padding-top:0">
<h2 class="h h-l" style="margin-bottom:28px">Guardatelo da vicino.</h2>
<div class="due-shots">
<figure><img src="/assets/img/in-due/spese.jpg" alt="La pagina Spese: data, cosa, quanto, categoria a colori, chi ha pagato e per chi" width="1436" height="887" loading="lazy"><figcaption><b>Le spese.</b> Una riga per volta, con le quattro categorie del kakebo.</figcaption></figure>
<figure><img src="/assets/img/in-due/obiettivi.jpg" alt="La pagina degli obiettivi: una settimana in Puglia, il divano nuovo, il fondo imprevisti" width="1200" height="1317" loading="lazy"><figcaption><b>Gli obiettivi.</b> Quanto manca al viaggio, e quanto mettere via ogni mese.</figcaption></figure>
<figure class="largo"><img src="/assets/img/in-due/domande.jpg" alt="La pagina delle quattro domande di fine mese, con le risposte di Marta e di Luca" width="1600" height="510" loading="lazy"><figcaption><b>Le quattro domande.</b> Le prime tre si compilano da sole. Alla quarta rispondete voi, uno per volta.</figcaption></figure>
</div>
</section>

<section class="bg-blu"><div class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Pronto in tre passaggi.</h2>
<ol class="due-passi"><li><b>Apri il link e crea la copia</b><span>Ti arriva via email appena paghi. Il foglio finisce nel tuo Google Drive.</span></li><li><b>Scrivi i vostri nomi</b><span>E scegli l’anno, il primo mese e come dividete.</span></li><li><b>Condividilo</b><span>Aggiungi l’altra persona come Editor. Da lì in poi scrivete tutti e due.</span></li></ol>
</div></section>

<section class="wrap product-details due-dett">
<h2 class="h h-m">Dettagli e domande.</h2>
<div class="details-grid"><table class="specs"><tbody>{due_specs}</tbody></table><div>{due_faq}</div></div>
<p class="fine">Marta e Luca sono un esempio: il foglio che ricevi è vuoto. <a href="/prodotti/kakebo-in-due/condizioni/">Condizioni di vendita</a></p>
</section>
<a href="#acquista" class="mobile-buy btn btn-blu" data-due>Acquista · {eur(DUE_PREZZO)}</a>
{DUE_CARRELLO}
''' + newsletter()
due_ld = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": "Kakebo in due", "brand": {"@type": "Brand", "name": "Lumen"},
    "image": f"{DOMAIN}/assets/img/in-due/copertina.jpg", "description": "Foglio Google condiviso per le spese di coppia, con il metodo kakebo. Prodotto digitale.",
    "offers": {"@type": "Offer", "price": f"{DUE_PREZZO:.2f}", "priceCurrency": "EUR", "url": f"{DOMAIN}{DUE_URL}", "availability": "https://schema.org/InStock"}}, ensure_ascii=False)
pages.append(page(DUE_URL, "Kakebo in due · le spese di coppia, scritte insieme | Lumen",
    "Le spese di coppia, scritte insieme: segnate in due, anche dal telefono, dividete a metà o in base alle entrate e sapete sempre chi deve quanto a chi. " + f"{eur(DUE_PREZZO)} una volta sola.",
    due, "prodotto", og="in-due/copertina.jpg", extra=f'<script type="application/ld+json">{due_ld}</script>\n'))
pages.append(page(DUE_URL + "condizioni/", "Condizioni di vendita · Kakebo in due | Lumen", "Condizioni di vendita, diritto di recesso e dati del venditore di Kakebo in due.",
f'''<section class="wrap"><div class="prose"><p class="crumb"><a href="{DUE_URL}">← Kakebo in due</a></p><h1 class="h h-l">condizioni di vendita</h1>
<h2>Cosa compri</h2><p>Kakebo in due è un contenuto digitale: un modello per Google Fogli da copiare nel tuo Google Drive. Non è un libro e non viene spedito nulla. Prezzo totale {eur(DUE_PREZZO)}, una volta sola, senza abbonamento. {DUE_LANCIO}: vale il prezzo mostrato al momento dell’acquisto.</p>
<h2>Come lo ricevi</h2><p>Dopo il pagamento trovi il link personale nella pagina di conferma e nell’email che ti mandiamo. Servono un account Google, una connessione a internet e un browser aggiornato o l’app Google Fogli. Google Fogli è un servizio di Google, con le sue condizioni.</p>
<h2>Come puoi usarlo</h2><p>Un acquisto vale per te e per la persona con cui dividi le spese, anche negli anni successivi. Non puoi rivendere il modello, né distribuire il link o copie vuote ad altri.</p>
<h2>I vostri dati</h2><p>Quello che scrivete resta nel vostro Google Drive e noi non lo vediamo. Conserviamo solo i dati dell’ordine, necessari per consegna, assistenza e obblighi di legge. Pagamento ed email passano da Stripe e Brevo. L’acquisto non ti iscrive alla newsletter.</p>
<h2>Recesso</h2><p>Per i consumatori il termine è di 14 giorni dalla conclusione del contratto. Chiedendo la fornitura immediata e accettando la perdita del diritto, il recesso viene meno all’inizio della fornitura digitale. Fino a quel momento puoi scrivere a ciao@ehilumen.com indicando nome, ordine, data e volontà di recedere.</p>
<h2>Garanzia e assistenza</h2><p>Resta ferma la garanzia legale di conformità, con i rimedi previsti dalla legge. Se qualcosa non funziona scrivi a <a href="mailto:ciao@ehilumen.com">ciao@ehilumen.com</a> dall’indirizzo usato per il pagamento. Non inviare dati della carta. Il foglio aiuta a tenere i conti di casa e non è una consulenza finanziaria.</p>
<h2>Venditore</h2><p>Lumen di Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia, Italia. Tel. 3315949004, ciao@ehilumen.com.</p>
</div></section>''', "legale"))

# ================= AGENDE E PLANNER =================
agende = f'''<section class="wrap product-intro linea" aria-labelledby="titolo-agende">
<p class="crumb"><a href="/">Home</a> / <a href="/shop/">Shop</a> / Agende e planner</p>
<div class="linea-testa"><h1 class="h h-l" id="titolo-agende">Agende e planner.</h1><p class="lead">Una per i soldi, una per le giornate, una per il viaggio. Tutte da scrivere a mano.</p></div>
{vetrina([
  (pcard("kakebo-2027"), [("Per te se", "vuoi vedere dove vanno i tuoi soldi"), ("Dentro", "12 mesi, 4 categorie di spesa, 4 domande a fine mese"), ("Quando", "da gennaio a dicembre 2027"), ("Formato", "196 pagine a colori, 15,2 × 22,9 cm")]),
  (pcard("lato-a-lato-b"), [("Per te se", "vuoi impegni e vita vera nella stessa agenda"), ("Dentro", "da un lato mesi e settimane, dall’altro serate, posti e desideri"), ("Quando", "non datata, inizi quando vuoi"), ("Formato", "208 pagine a colori, 14 × 21,6 cm")]),
  (pcard("uno-due-tre-corea"), [("Per te se", "parti per la Corea, o la sogni da anni"), ("Dentro", "30 giorni su doppia pagina, foto, timbri, voti"), ("Quando", "non datata, per tutto il viaggio"), ("Formato", "128 pagine a colori, 14 × 21,6 cm")]),
], "agende")}
</section>
<section class="wrap aperti" aria-labelledby="t-aperti"><h2 class="h h-l" id="t-aperti">Guardale dentro.</h2>
{dentro("Kakebo 2027", "Il mese si pianifica in una pagina, le spese si scrivono in due minuti la sera, il bilancio si fa a fine mese.", [("kakebo-pag-mese.jpg", "Kakebo 2027: la pagina di gennaio con calendario ed entrate", 674, 1018), ("kakebo-pag-settimana.jpg", "Kakebo 2027: la settimana con le spese divise in quattro categorie", 674, 1018), ("kakebo-pag-bilancio.jpg", "Kakebo 2027: gennaio in numeri, il bilancio del mese", 674, 1018)], K_URL, "Sfoglia il Kakebo", "#DCE3FD")}
{dentro("Lato A / Lato B", "La settimana ha una doppia pagina tutta sua. Poi giri l’agenda e trovi outfit, serate e desideri senza scadenza.", [("drop/lato-ab-pag-settimana.jpg", "Lato A: la settimana su doppia pagina", 1400, 1082), ("drop/lato-ab-pag-lato-b.jpg", "Lato B: outfit, occasioni e desideri senza scadenza", 1400, 1061)], URLS["lato-a-lato-b"], "Sfoglia l’agenda", "#FBDDE8")}
{dentro("Uno, due, tre, Corea!", "Ogni giorno ha lo spazio per quello che hai visto, comprato e mangiato, con la striscia da quattro scatti e il timbro del posto.", [("corea/corea-pag-giorno.jpg", "Il giorno 1 su doppia pagina, con lo spazio per quattro scatti", 1400, 1082), ("corea/corea-pag-timbri.jpg", "La mappa dei timbri, con dodici posti da vedere", 700, 1082)], URLS["uno-due-tre-corea"], "Sfoglia il diario", "#E7E1FA")}
</section>
<section class="wrap" style="padding-top:0" aria-label="Kakebo in due"><a class="due-band" href="{DUE_URL}"><span class="stack" style="gap:8px"><b class="h h-m">I conti li fate in due?</b><span>Kakebo in due è la versione digitale per le coppie: scrivete tutti e due, anche dal telefono, e vedete subito se siete pari.</span></span><span class="btn btn-ink">Scopri Kakebo in due</span></a></section>
<section class="wrap shop-faq" aria-labelledby="t-faq"><h2 class="h h-m" id="t-faq">Domande sulle agende.</h2><div class="faq"><details><summary>Posso iniziare a metà anno?</summary><p>Sì, con Lato A / Lato B: non ha date, quindi parte dalla settimana in cui la apri. Il Kakebo 2027 invece segue l’anno, da gennaio a dicembre.</p></details><details><summary>Che differenza c’è tra il Kakebo 2027 e Kakebo in due?</summary><p>Il metodo è lo stesso. Il Kakebo 2027 è un quaderno di carta, Kakebo in due è un foglio digitale da compilare in coppia, dal computer o dal telefono.</p></details><details><summary>Dove si comprano?</summary><p>Su Amazon: il pulsante Acquista ti porta alla pagina giusta. Al momento dell’ordine puoi anche spedirla direttamente a chi vuoi.</p></details></div></section>
''' + newsletter("Vuoi vedere le prossime in anteprima?", "Ti scriviamo solo quando esce un’agenda nuova, con qualche pagina da sfogliare.")
pages.append(page("/linee/agende/", "Agende e planner · Kakebo 2027 | Lumen", "Le agende di Lumen a confronto: Kakebo 2027 per i conti di casa, Lato A / Lato B non datata, Uno, due, tre, Corea! per il viaggio. Guarda le pagine interne.", agende, "linea"))

# ================= DIARI E SCRAPBOOK =================
diari = f'''<section class="wrap center" style="padding-bottom:40px">
<span class="lab">In arrivo</span>
<h1 style="margin:0;display:flex;flex-wrap:wrap;align-items:baseline;justify-content:center;gap:0 12px"><span class="wm-h" style="font-size:clamp(50px,9vw,72px)">{wordmark(label=True)}</span><span class="hand" style="font-size:clamp(44px,8vw,62px);color:var(--cobalto);transform:rotate(-4deg)">diari</span></h1>
<p class="lead">Diari di viaggio, scrapbook e album da riempire di biglietti, foto, mappe e ricordi. Pagine con spazio per incollare, scrivere e disegnare. Sto scegliendo carte e artisti: lascia la tua email e sarai tra i primi a vederli.</p>
<div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center"><span class="chip">Diari di viaggio</span><span class="chip">Scrapbook</span><span class="chip">Album dei ricordi</span><span class="chip">Quaderni da collage</span></div>
</section>
<section class="wrap" style="padding-top:0;max-width:760px">{foto("foto-caffe-scontrini", "Scontrini, monete, un croissant e una macchina fotografica rosa su un tavolino al sole", sizes="(max-width: 800px) 100vw, 760px")}</section>''' + newsletter("Avvisami quando escono.", "Una sola email al lancio, con l’anteprima e un vantaggio per i primi iscritti.", "Avvisami", "Sei in lista! Ti scrivo al lancio.", attesa="linea-diari")
pages.append(page("/linee/diari/", "Diari di viaggio e scrapbook · in arrivo | Lumen", "Diari di viaggio, scrapbook e album dei ricordi Lumen: in arrivo. Iscriviti per vederli per primo.", diari, "linea"))

# ================= SEZIONE CREATOR (scelta) =================
# Dicembre 2026: sostituisce /per-autori/ (301 in _redirects).
cr_timbri = "".join(f'<span class="on">{bollino("#F7A8C8", spark("#2B4BF2", 18), "bollino", 46)}</span>' if i < 3 else "<span></span>" for i in range(5))
creator = f'''<section class="amb-hero cr-hero"><div class="wrap center">
<p class="lab" style="color:var(--cobalto);margin:0">Lumen per creator</p>
<h1 class="h h-l">Tu cosa sai fare? <span class="hand amb-hand">scegli da dove cominciare</span></h1>
<p class="lead" style="margin:0 auto">Racconti o disegni: ci sono due modi per fare qualcosa insieme a Lumen.</p>
</div></section>

<section class="wrap cr-wrap" aria-label="I due modi per collaborare">
<div class="cr-grid">
<a class="cr-card cr-lilla" href="/ambassador/">
<div class="cr-art" aria-hidden="true"><div class="cr-tessera"><b class="wm">lumen</b><div>{cr_timbri}</div></div></div>
<p class="lab">Racconti</p>
<h2>Diventa ambassador</h2>
<p>Usi un prodotto Lumen e lo mostri nei tuoi contenuti. Ogni contenuto approvato vale un timbro e i timbri sbloccano regali e anteprime.</p>
<span class="btn btn-blu">Scopri il programma</span>
</a>
<a class="cr-card cr-lime" href="/illustratori/">
<div class="cr-art" aria-hidden="true"><div class="cr-foglio"><svg viewBox="0 0 150 190" fill="none" stroke="#2B4BF2" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M75 172c-3-28-2-48 1-70"/><path d="M75 140c-16-3-27-13-30-28 16 0 27 9 30 28ZM76 126c13-3 22-11 25-24-14 0-23 8-25 24Z"/><path d="M76 74c-9-22-1-38 9-38 11 0 13 17-2 34 17-13 33-9 33 2 0 12-18 14-35 8 14 11 15 27 4 30-11 3-17-12-13-29-9 15-25 19-30 9-5-11 11-20 29-17-19-7-27-22-17-29 9-6 21 9 22 30Z"/></svg></div></div>
<p class="lab">Disegni</p>
<h2>Illustra un prodotto Lumen</h2>
<p>Open call per illustratrici e illustratori: un’agenda, un diario, uno scrapbook o un planner, con i tuoi disegni e il tuo nome.</p>
<span class="btn btn-blu">Vai alla open call</span>
</a>
</div>
</section>'''
pages.append(page("/creator/", "Sei creator? Ambassador e illustratori | Lumen",
                  "Due modi per collaborare con Lumen: diventa ambassador con la tessera a timbri o illustra uno dei prossimi prodotti di carta.",
                  creator, "creator"))

# ================= OPEN CALL ILLUSTRATORI =================
# Dicembre 2026. Compensi, diritti e scadenze NON sono decisi: la pagina dice solo che si definiscono insieme prima di iniziare.
# Le candidature arrivano in admin → Richieste con tipo "illustratori".
ILL_FORMATI = [("Agenda", "Dodici mesi, settimane, giorni. Tu dai un mondo a tutto l’anno.", "c-rosa",
                '<path d="M14 26h72M14 44h72M14 62h72M14 80h72M14 98h72M38 26v90M62 26v90"/>'),
               ("Diario", "Pagine libere e pagine guidate, da riempire una sera alla volta.", "c-lilla",
                '<path d="M16 34h68M16 50h68M16 66h68M16 82h68M16 98h40"/>'),
               ("Scrapbook", "Cornici, angoli e spazi vuoti per foto, biglietti e ricordi.", "c-lime",
                '<path d="M16 26h36v30H16zM60 34h26v36H60zM22 70h30v40H22zM62 84h24v24H62z"/>'),
               ("Planner settimanale", "Una settimana per pagina, da staccare o da girare.", "c-bianco",
                '<path d="M14 26h34v20H14zM54 26h32v20H54zM14 52h34v20H14zM54 52h32v20H54zM14 78h34v20H14zM54 78h32v20H54zM14 106h72"/>')]
ill_formati_html = "".join(f'<div class="ill-f {c}"><svg viewBox="0 0 100 130" aria-hidden="true"><rect x="3" y="3" width="94" height="124" rx="5" fill="#fff"/><g fill="none" stroke="#2B4BF2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</g></svg><div><h3>{n}</h3><p>{t}</p></div></div>' for n, t, c, d in ILL_FORMATI)
ill_faq = [("Devo avere già pubblicato qualcosa?", "No. Ci interessa il tuo segno: bastano un portfolio, un profilo o una cartella con i tuoi lavori."),
           ("Devo preparare dei disegni apposta per candidarmi?", "No. Mandaci lavori che hai già fatto e due righe su cosa ti piacerebbe creare."),
           ("Che tecnica devo usare?", "Quella che ti viene meglio: digitale, acquerello, collage, penna. L’importante è che possa diventare un file per la stampa, e su questo ti aiutiamo noi."),
           ("Come vengo pagata o pagato?", "Con una percentuale su quanto Lumen incassa da ogni copia venduta. Non sono previsti anticipi né compensi fissi: il guadagno dipende dalle vendite. La pubblicità la paghiamo noi e ricevi rendiconti regolari. La percentuale te la diciamo quando scegliamo insieme il progetto, prima di firmare e di iniziare a disegnare."),
           ("I disegni restano miei?", "Sì. Ci dai l’esclusiva solo per quel prodotto e per promuoverlo, per un periodo definito nel contratto. Puoi mostrarli nel tuo portfolio e vendere gli originali e le stampe d’arte."),
           ("Devo pagare qualcosa?", "No. Impaginazione, pubblicazione e promozione sono a carico di Lumen, e non devi comprare copie."),
           ("Pubblicate anche libri scritti da altri?", "No, al momento non riceviamo manoscritti. Con questa open call cerchiamo chi disegna, per creare insieme agende, diari, scrapbook e planner.")]
ill_faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in ill_faq)
ill_colori = "".join(f'<button type="button" data-colore="{c}" aria-label="Penna {n}" aria-pressed="{"true" if i == 0 else "false"}" style="--c:{c}"></button>' for i, (c, n) in enumerate([("#2B4BF2", "blu"), ("#F28DB5", "rosa"), ("#A9CC3C", "verde"), ("#1E2140", "scura")]))
illustratori = f'''<section class="amb-hero"><div class="wrap split">
<div class="stack" style="gap:22px">
<p class="crumb" style="margin:0"><a href="/" style="color:inherit">Home</a> / <a href="/creator/" style="color:inherit">Creator</a> / Open call illustratori</p>
<p class="lab" style="color:var(--cobalto);margin:0">Open call per illustratrici e illustratori</p>
<h1 class="h h-l">Questa copertina è bianca apposta. <span class="hand amb-hand">la prossima la disegni tu?</span></h1>
<p class="lead">Cerchiamo chi ha voglia di illustrare un’agenda, un diario, uno scrapbook o un planner, oppure di creare il proprio, in collaborazione con Lumen.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-blu" href="#candidati">Candidati</a><a class="btn btn-line" href="#come">Come funziona</a></div>
</div>
<div class="ill-banco" data-disegna>
<div class="ill-cover"><span class="ill-dorso" aria-hidden="true"></span>
<svg class="ill-traccia" viewBox="0 0 300 400" aria-hidden="true" fill="none" stroke="#2B4BF2" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 9"><path d="M150 330c-6-50-4-88 2-130M150 268c-30-6-50-24-56-52 30 0 50 17 56 52ZM152 240c24-6 40-20 46-45-26 0-42 15-46 45Z"/><path d="M152 146c-17-41-2-71 17-71 20 0 24 32-4 63 32-24 61-17 61 4 0 22-33 26-65 15 26 20 28 50 7 56-20 5-31-23-24-54-17 28-46 35-56 17-9-20 19-37 54-32-35-13-50-41-31-54 17-11 39 17 41 56Z"/></svg>
<canvas width="600" height="800" aria-label="Copertina bianca su cui disegnare con il dito o con il mouse"></canvas>
<span class="ill-firma"><b class="wm">lumen</b><span class="hand">× il tuo nome</span></span></div>
<div class="ill-penne">{ill_colori}<button type="button" class="ill-via" data-pulisci>Foglio nuovo</button></div>
<p class="hand ill-prova">prova, si disegna davvero</p>
</div>
</div></section>

<section class="wrap" id="formati">
<div class="row-head"><div class="stack" style="gap:6px"><p class="lab" style="margin:0;color:var(--cobalto)">I formati</p><h2 class="h h-l">Su cosa vuoi disegnare?</h2></div><p class="muted" style="margin:0;max-width:360px">Hai in mente un altro oggetto di carta? Scrivicelo, partiamo anche da lì.</p></div>
<div class="ill-formati">{ill_formati_html}</div>
</section>

<section class="bg-white"><div class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Due modi per farlo insieme.</h2>
<div class="ill-modi">
<div><span class="hand">uno</span><h3>Illustri un prodotto Lumen</h3><p>La struttura la progettiamo noi: pagine, calendario, testi. Tu la vesti, dalla copertina ai dettagli interni.</p></div>
<div><span class="hand">due</span><h3>Crei la tua agenda</h3><p>L’idea parte da te: un tema, un personaggio, un modo di organizzare le giornate. Noi ti aiutiamo a farla diventare un prodotto vero.</p></div>
</div>
</div></section>

<section class="wrap" id="come">
<h2 class="h h-l" style="margin-bottom:28px">Come funziona.</h2>
<div class="timeline">
<div><b>01</b><h3>Ti candidi</h3><p>Portfolio e due righe su cosa vorresti creare. Niente disegni fatti apposta.</p></div>
<div><b>02</b><h3>Ci conosciamo</h3><p>Se il tuo stile è adatto a una prossima uscita, ti scriviamo e scegliamo insieme il formato.</p></div>
<div><b>03</b><h3>Mettiamo tutto per iscritto</h3><p>Percentuale, tempi e uso delle illustrazioni, prima di iniziare a disegnare. I disegni restano tuoi.</p></div>
<div><b>04</b><h3>Nasce il prodotto</h3><p>Tu disegni, noi impaginiamo e prepariamo la stampa. In copertina c’è anche il tuo nome.</p></div>
</div>
</section>

<section class="mini-wrap" id="candidati"><div class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:10px">Facci vedere cosa disegni.</h2>
<p class="muted" style="margin:0 0 26px">Bastano un link ai tuoi lavori e poche righe.</p>
<form class="form" data-form="illustratori" data-ok="Grazie! Abbiamo ricevuto la tua candidatura: guardiamo i tuoi lavori e ti scriviamo." novalidate>
<input type="hidden" name="tipo" value="illustratori"><input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Nome e cognome (o nome d’arte)<input name="nome" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Portfolio, sito o cartella con i lavori<input name="portfolio" required placeholder="https:// oppure @tuonome"></label>
<label class="field">Instagram o altro profilo (facoltativo)<input name="profilo" placeholder="@tuonome"></label>
<label class="field">Cosa ti piacerebbe creare<select name="prodotto"><option>Agenda</option><option>Diario</option><option>Scrapbook</option><option>Planner settimanale</option><option>Altro</option><option>Non lo so ancora</option></select></label>
<label class="field">Da dove partiamo<select name="modo"><option>Vorrei illustrare un prodotto Lumen</option><option>Ho un’idea per una mia agenda</option><option>Mi vanno bene entrambi</option></select></label>
<label class="field full">Raccontaci il tuo stile o la tua idea<textarea name="idea" required placeholder="Cosa ti piace disegnare, con che tecnica, che mondo vorresti portare su carta"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</label>
<label class="check full"><input type="checkbox" name="marketing" value="si"> Sì, voglio ricevere via email novità, uscite e offerte di Lumen. Il consenso è facoltativo e posso revocarlo quando voglio.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia la candidatura</button><p class="form-msg" role="status"></p></div>
</form>
</div></section>

<section class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:20px">Domande frequenti.</h2>
{ill_faq_html}
</section>'''
pages.append(page("/illustratori/", "Open call illustratori · disegna un’agenda con Lumen",
                  "Open call per illustratrici e illustratori: illustra un’agenda, un diario, uno scrapbook o un planner, oppure crea il tuo in collaborazione con Lumen.",
                  illustratori, "illustratori", "og-illustratori.jpg"))

# ================= PROGRAMMA AMBASSADOR · LA TESSERA LUMEN =================
# Dicembre 2026: programma evergreen, niente compensi in denaro. Ogni contenuto approvato vale un timbro; i timbri sbloccano premi fissi.
# Le richieste arrivano in admin → Richieste con tipo "ambassador". I timbri si contano a mano e si comunicano via email.
AMB_TAPPE = [(1, "Benvenuta nel club", "Ricondividiamo il tuo contenuto sui profili Lumen e ti disegniamo uno sfondo per il telefono con il tuo nome.", "c-bianco"),
             (2, "Un regalo", "Un prodotto Lumen a scelta, spedito a casa tua. Gratis.", "c-rosa"),
             (4, "In anteprima", "Le nuove uscite ti arrivano a casa prima del lancio, prima che chiunque altro le veda.", "c-lime"),
             (6, "Le voci di Lumen", "Il tuo nome e il tuo profilo su questa pagina e un post in collaborazione che esce su tutti e due i profili.", "c-blu"),
             (10, "La tua pagina", "Una pagina firmata da te dentro una prossima uscita Lumen.", "c-rosa")]
amb_tappe_html = "".join(f'<div class="step {c} amb-tappa"><span class="amb-n" aria-hidden="true">{n}</span><p class="lab" style="margin:0">{n} {"timbro" if n == 1 else "timbri"}</p><h3>{t}</h3><p>{d}</p></div>' for n, t, d, c in AMB_TAPPE)
amb_slots = "".join(f'<span class="amb-slot{" on" if i <= 3 else ""}{" premio" if i in (2, 4, 6, 10) else ""}">{bollino("#F7A8C8", spark("#2B4BF2", 18), "bollino", 46) if i <= 3 else (f"<i>{i}</i>")}</span>' for i in range(1, 11))
amb_faq = [("Devo avere tanti follower?", "No. Non c’è un minimo: conta come racconti le cose. Serve solo un profilo pubblico."),
           ("Come entro nel club?", "Compri un prodotto Lumen, su Amazon o sul sito, e pubblichi il tuo primo contenuto. Nel modulo ci mandi il link e il numero d’ordine: è il tuo biglietto d’ingresso."),
           ("Cosa vale un timbro?", "Un reel, un carosello, un video su TikTok o almeno tre storie dello stesso giorno, con un prodotto Lumen che usi davvero. Ogni contenuto approvato vale un timbro, al massimo due al mese."),
           ("Come so quanti timbri ho?", "A ogni contenuto approvato ti scriviamo via email con il conto aggiornato e, quando arrivi a un traguardo, con il premio che hai sbloccato."),
           ("I timbri scadono?", "Ogni timbro vale 12 mesi dal giorno in cui lo ricevi. Il programma invece non ha date: puoi entrare quando vuoi."),
           ("E dopo i 10 timbri?", "Si continua: ogni 3 timbri in più ricevi un altro prodotto Lumen in regalo."),
           ("Devo segnalare il contenuto come pubblicità?", "Sì. Visto che ricevi premi da Lumen, scrivi all’inizio della didascalia «ADV» e «@ehilumen», e mettilo in sovraimpressione nelle storie e nei reel. Le indicazioni di AGCOM chiedono una dicitura chiara: «in collaborazione con» o il solo tag non bastano."),
           ("Devo lasciare una recensione su Amazon?", "No, e non te la chiederemo mai in cambio di un timbro o di un premio. I timbri si guadagnano solo con i contenuti sui tuoi profili.")]
amb_faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in amb_faq)
amb_prod = '<option>Kakebo 2027</option><option>Lato A / Lato B</option><option>Uno, due, tre, Corea!</option><option>Caso Chiuso</option><option>Altro</option>'
ambassador = f'''<section class="amb-hero"><div class="wrap split">
<div class="stack" style="gap:22px">
<p class="crumb" style="margin:0"><a href="/" style="color:inherit">Home</a> / <a href="/creator/" style="color:inherit">Creator</a> / Programma ambassador</p>
<p class="lab" style="color:var(--cobalto);margin:0">Programma ambassador · la tessera Lumen</p>
<h1 class="h h-l">Racconta Lumen, colleziona timbri. <span class="hand amb-hand">ogni contenuto vale un timbro ✿</span></h1>
<p class="lead">Come la tessera del tuo bar preferito, ma per chi crea contenuti. Compri un prodotto Lumen, lo racconti mentre lo usi e ogni contenuto approvato aggiunge un timbro. I timbri sbloccano regali, anteprime e una pagina tutta tua.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-blu" href="#partecipa">Entra nel club</a><a class="btn btn-line" href="#traguardi">Guarda i premi</a></div>
</div>
<div class="amb-card" aria-label="Esempio di tessera Lumen con 3 timbri su 10">
<div class="amb-card-top"><span class="wm amb-wm">lumen</span><span class="lab">tessera n. 001</span></div>
<div class="amb-slots">{amb_slots}</div>
<div class="amb-card-foot"><span class="hand">il tuo nome qui</span><span class="lab">2 · 4 · 6 · 10 = premio</span></div>
</div>
</div></section>

<section class="bg-white"><div class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Come funziona.</h2>
<div class="timeline">
<div><b>01</b><h3>Compra un prodotto Lumen</h3><p>Su Amazon o sul sito. È il tuo biglietto d’ingresso, una volta sola.</p></div>
<div><b>02</b><h3>Raccontalo mentre lo usi</h3><p>Un reel, un carosello, un TikTok o tre storie, con @ehilumen e la dicitura ADV.</p></div>
<div><b>03</b><h3>Mandaci il link</h3><p>Dal modulo qui sotto. Ogni contenuto approvato vale un timbro.</p></div>
<div><b>04</b><h3>Sblocca i premi</h3><p>A 2, 4, 6 e 10 timbri. Poi un regalo ogni 3 timbri, per sempre.</p></div>
</div>
</div></section>

<section class="wrap" id="traguardi">
<div class="row-head"><div class="stack" style="gap:6px"><p class="lab" style="margin:0;color:var(--cobalto)">I traguardi</p><h2 class="h h-l">Cosa sblocchi.</h2></div><p class="muted" style="margin:0;max-width:360px">Dopo i 10 timbri si continua: ogni 3 timbri in più, un altro prodotto in regalo.</p></div>
<div class="grid amb-tappe">{amb_tappe_html}</div>
</section>

<section class="wrap split" style="padding-top:0">
<div class="stack">
<p class="lab" style="color:var(--cobalto);margin:0">Le regole, in breve</p>
<h2 class="h h-l">Poche, chiare.</h2>
<ul class="ticks big">
<li>{spark("#2B4BF2", 14)} Profilo pubblico, in italiano, nessun minimo di follower</li>
<li>{spark("#2B4BF2", 14)} Il contenuto mostra il prodotto mentre lo usi, non solo la copertina</li>
<li>{spark("#2B4BF2", 14)} Tag @ehilumen e dicitura ADV all’inizio della didascalia</li>
<li>{spark("#2B4BF2", 14)} Il contenuto resta online almeno 30 giorni</li>
<li>{spark("#2B4BF2", 14)} Al massimo 2 timbri al mese, ognuno vale 12 mesi</li>
<li>{spark("#2B4BF2", 14)} Nessuna recensione richiesta, mai</li>
</ul>
</div>
<a class="feature" href="/shop/" style="flex:1 1 380px">
<img src="/assets/img/{K["cover"]}" alt="Copertina del Kakebo 2027" loading="lazy">
<div class="stack"><p class="lab" style="color:var(--cobalto);margin:0">Da dove partire</p><h3 class="h h-m">Lo shop Lumen</h3><p>Agende, libri e quaderni: ogni pagina compilata è già un contenuto.</p><span class="go">Scegli il tuo →</span></div>
</a>
</section>

<section class="mini-wrap" id="partecipa"><div class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:10px">Manda il tuo contenuto.</h2>
<p class="muted" style="margin:0 0 26px">Vale sia per il primo contenuto sia per i successivi. Ti rispondiamo entro 7 giorni con il conto dei tuoi timbri.</p>
<form class="form" data-form="ambassador" data-ok="Grazie! Abbiamo ricevuto il tuo contenuto: ti scriviamo entro 7 giorni con il conto dei timbri." novalidate>
<input type="hidden" name="tipo" value="ambassador"><input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Nome e cognome<input name="nome" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Il tuo profilo<input name="profilo" required placeholder="@tuonome"></label>
<label class="field">È il tuo primo contenuto?<select name="primo"><option>Sì, voglio entrare nel club</option><option>No, ho già la tessera</option></select></label>
<label class="field">Quale prodotto racconti<select name="prodotto">{amb_prod}</select></label>
<label class="field">Numero d’ordine (solo per il primo contenuto)<input name="ordine" placeholder="Lo trovi nella email di conferma"></label>
<label class="field full">Link al contenuto<input name="contenuto" type="url" required placeholder="https://www.instagram.com/…"></label>
<label class="field full">Vuoi aggiungere qualcosa?<textarea name="note" placeholder="Facoltativo"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</label>
<label class="check full"><input type="checkbox" name="uso_contenuto" value="si"> Facoltativo: autorizzo Lumen a ripubblicare il mio contenuto sui suoi profili e a usarlo nelle sue inserzioni per 12 mesi, citando il mio profilo.</label>
<label class="check full"><input type="checkbox" name="marketing" value="si"> Sì, voglio ricevere via email novità, uscite e offerte di Lumen. Il consenso è facoltativo e posso revocarlo quando voglio.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia</button><p class="form-msg" role="status"></p></div>
</form>
</div></section>

<section class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:20px">Domande frequenti.</h2>
{amb_faq_html}
</section>'''
pages.append(page("/ambassador/", "Programma ambassador · la tessera Lumen a timbri | Lumen",
                  "Compra un prodotto Lumen, raccontalo nei tuoi contenuti e colleziona timbri: sbloccano regali, anteprime e una pagina firmata da te.",
                  ambassador, "ambassador"))

# ================= LANDING ADS META · KAKEBO 2027 =================
# Pagina solo per il traffico delle ads (noindex, fuori dalla sitemap e dal menu).
# Il pulsante porta al tag Amazon Attribution in config.js → amazonAds["kakebo-2027"]
# (se è vuoto, al link Amazon normale). Il clic manda al pixel l'evento InitiateCheckout.
LP_URL = "/kakebo-2027/inizia/"
def lp_cta(label="Acquista su Amazon", cls="btn btn-blu lp-btn"):
    return (f'<a class="{cls}" href="https://www.amazon.it/dp/B0HWFBJ1S6" data-amz-go="kakebo-2027" data-price="{K["price"]}" '
            f'target="_blank" rel="noopener" aria-label="{label} (si apre in una nuova scheda)">{label}</a>')

lp_faq = [("Come arriva?", "Lo compri su Amazon: stampa e spedizione sono gestite da Amazon, con i tempi e i resi di Amazon."),
          ("Se comincio a febbraio?", "Nessun problema: ogni mese riparte da capo con il suo piano. Cominci dal mese in cui sei."),
          ("Serve essere bravi con i numeri?", "No. Servono una penna e due minuti la sera. Le somme sono guidate, pagina per pagina."),
          ("Posso regalarlo?", "Sì. Su Amazon puoi farlo spedire direttamente a chi lo riceve.")]
lp_faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in lp_faq)

landing = f'''<section class="wrap lp-hero" data-view-content="kakebo-2027" data-price="{K["price"]}">
<div class="lp-cover">{bollino("#F7A8C8", "", "bollino lp-shape")}<img src="/assets/img/{K["cover"]}" alt="Copertina del Kakebo 2027" width="919" height="1388" fetchpriority="high"></div>
<div class="stack lp-copy">
<p class="lab" style="color:var(--cobalto);margin:0">Kakebo 2027 · il metodo giapponese</p>
<h1 class="h h-l">Nel 2027 sai dove vanno i tuoi soldi.</h1>
<p class="lead">Due minuti la sera, una penna e gli scontrini della giornata. Niente app, niente fogli di calcolo: un quaderno che ti accompagna mese per mese.</p>
<ul class="product-points"><li>Un piano a inizio mese, le spese ogni giorno, il bilancio alla fine</li><li>4 categorie a colori e 4 domande per risparmiare davvero</li><li>196 pagine a colori, tutto il 2027</li></ul>
<div class="price">{eur(K["price"])} <span>IVA inclusa · spedito da Amazon</span></div>
{lp_cta()}
<span class="hand" style="font-size:24px;color:var(--cobalto)">si apre la pagina Amazon del Kakebo ✦</span>
</div>
</section>

<section class="wrap" style="padding-top:0" aria-label="Il Kakebo 2027 in foto">
<div class="photo-row">
{foto("foto-kakebo-aperto", "Il kakebo aperto sulla pagina di gennaio, compilato a mano", sizes="(max-width: 800px) 100vw, 33vw")}
{foto("foto-kakebo-bar", "Il Kakebo 2027 su un tavolino da bar, con una penna blu", sizes="(max-width: 800px) 100vw, 33vw")}
{foto("foto-kakebo-tavolo-v", "Il Kakebo 2027 chiuso su un tavolo chiaro", sizes="(max-width: 800px) 100vw, 33vw")}
</div>
</section>

<section class="bg-white"><div class="wrap">
<h2 class="h h-l" style="margin-bottom:32px">Come funziona.</h2>
<div class="grid">
<div class="step c-blu"><span class="h" style="font-size:40px">1 · Prima.</span><h3>Il piano del mese</h3><p>Entrate, spese fisse e quanto vuoi mettere da parte. Ne esce il budget di ogni giorno.</p></div>
<div class="step c-rosa"><span class="h" style="font-size:40px">2 · Durante.</span><h3>Due minuti la sera</h3><p>Una riga per spesa, il pallino della categoria, il totale.</p></div>
<div class="step c-lime"><span class="h" style="font-size:40px">3 · Dopo.</span><h3>Il bilancio</h3><p>Le somme per categoria e quattro domande per fare meglio il mese dopo.</p></div>
</div>
<div class="lp-mid">{lp_cta("Lo voglio per il 2027")}</div>
</div></section>

<section class="wrap">
<h2 class="h h-m" style="margin-bottom:20px">Sfoglialo.</h2>
<div class="strip" tabindex="0" aria-label="Pagine interne del Kakebo 2027, scorri per vederle tutte">
<img src="/assets/img/kakebo-pag-mese.jpg" alt="Apertura del mese di gennaio" loading="lazy">
<img src="/assets/img/kakebo-pag-settimana.jpg" alt="Pagina settimanale" loading="lazy">
<img src="/assets/img/kakebo-pag-bilancio.jpg" alt="Bilancio del mese" loading="lazy">
<img src="/assets/img/kakebo-pag-domande.jpg" alt="Le quattro domande di fine mese" loading="lazy">
<img src="/assets/img/kakebo-pag-categorie.jpg" alt="Le quattro categorie di spesa" loading="lazy">
<img src="/assets/img/kakebo-pag-desideri.jpg" alt="Lista dei desideri e regola dei 30 giorni" loading="lazy">
</div>
<span class="hand" style="font-size:26px;color:var(--cobalto)">scorri →</span>
</section>

<section class="wrap product-details">
<h2 class="h h-m">Domande.</h2>
<div>{lp_faq_html}</div>
<div class="lp-mid">{lp_cta()}</div>
</section>
{lp_cta("Acquista su Amazon · " + eur(K["price"]), "mobile-buy btn btn-blu")}
'''
# non va in "pages": resta fuori dalla sitemap
page(LP_URL, "Kakebo 2027 · il quaderno dei conti di casa | Lumen",
     "Il metodo giapponese per risparmiare: due minuti la sera e un quaderno per tutto il 2027. Disponibile su Amazon.",
     landing, "landing", "og-kakebo.jpg", '<meta name="robots" content="noindex, follow">\n')
