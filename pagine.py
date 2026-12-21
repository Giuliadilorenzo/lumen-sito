# Pagine nuove del sito Lumen: home, Kakebo 2027, shop, agende e planner, diari, Pubblica con Lumen.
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
URLS = {"kakebo-2027": K_URL, "caso-chiuso": "/prodotti/caso-chiuso/", "lato-a-lato-b": "/prodotti/lato-a-lato-b/", "uno-due-tre-corea": "/prodotti/uno-due-tre-corea/"}
BG = {"kakebo-2027": "#F7A8C8", "caso-chiuso": "#141414", "lato-a-lato-b": "#D6F27E", "uno-due-tre-corea": "#2B4BF2"}
NUOVE = ("lato-a-lato-b", "uno-due-tre-corea")   # appena uscite: finché il link Amazon è vuoto il pulsante dice "Su Amazon a breve"
CAT = {"agende": "Agende e planner", "giochi": "Giochi"}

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
    return f'''<article class="pcard" data-pid="{pid}" data-cat="{p["line"]}{"" if live else " arrivo"}">
<a class="pimg pimg-b" href="{URLS[pid]}" tabindex="-1">{bollino(BG[pid], "", "bollino pimg-shape")}{badge}<img src="/assets/img/{p["cover"]}" alt="Copertina di {p["name"]}" loading="lazy"></a>
<p class="lab">{CAT.get(p["line"], p["line"].capitalize())}{"" if live else " · in arrivo"}</p>
<h3 class="h h-s"><a href="{URLS[pid]}">{p["name"]}</a></h3>
<p>{p["subtitle"]}</p>
<div class="prow"><b class="pprice">{eur(p["price"])}</b>{btn}</div>
</article>'''

def tcard(href, title, text, bg, art, cat="arrivo"):
    return f'''<article class="pcard" data-cat="{cat}">
<a class="pimg pimg-b" href="{href}" tabindex="-1">{bollino(bg, art, "bollino pimg-shape")}</a>
<p class="lab">In arrivo</p>
<h3 class="h h-s"><a href="{href}">{title}</a></h3>
<p>{text}</p>
<div class="prow"><a class="btn btn-line pbtn" href="{href}">Avvisami al lancio</a></div>
</article>'''

def TEASER_DIARI(): return tcard("/linee/diari/", "Diari e scrapbook", "Per viaggi, ricordi e collezioni.", "#F7A8C8", spark("#141414", 56), "arrivo diari")
def TEASER_ADESIVI(): return tcard("/linee/adesivi/", "Adesivi · Vita vera", "13 adesivi per pc, agenda e borraccia.", "#D6F27E", '<img src="/assets/img/adesivi/boh.webp" alt="" style="width:62%;rotate:-6deg">', "arrivo adesivi")
def TEASER_MATR(): return tcard("/matrimonio/", "Matrimonio", "Agende e libri per i preparativi.", "#2B4BF2", '<span class="hand" style="font-size:64px;color:#F7A8C8">sì.</span>', "arrivo matrimonio")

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
def avvisami(pid, fonte, ok):
    """Lista d'attesa che sparisce da sola quando in config.js c'è il link Amazon del prodotto."""
    return f'<div data-finche-amazon="{pid}">' + signup("Avvisami all’uscita", ok).replace('<input type="text" name="website"', f'<input type="hidden" name="fonte" value="{fonte}"><input type="text" name="website"', 1) + '</div>'
def compra(pid, cls="btn btn-blu"):
    return add_btn(pid, cls, "Acquista · " + eur(PRODUCTS[pid]["price"]), URLS[pid], "Su Amazon a breve")
def drops_section():
    return f'''<section class="drops" id="drop" aria-labelledby="titolo-drop"><div class="wrap">
<div class="row-head"><div class="stack" style="gap:8px"><p class="lab" style="margin:0;color:var(--cobalto)">Novità</p><h2 class="h h-l" id="titolo-drop">Appena uscite.</h2></div>
</div>
<div class="drop-grid">
<article class="drop-card drop-ab">
<div class="flip-wrap">
{bollino("#F7A8C8", "", "bollino flip-shape")}
<button type="button" class="flip" data-flip aria-label="Gira l’agenda: lato A e lato B">
<img class="flip-a" src="/assets/img/drop/agenda-lato-vinile-a.jpg" alt="Agenda Lato A, edizione Vinile: le cose da fare" width="700" height="1113">
<img class="flip-b" src="/assets/img/drop/agenda-lato-vinile-b.jpg" alt="Agenda Lato B, edizione Vinile: le cose da vivere" width="700" height="1113">
</button>
<p class="hand drop-hint">psst: toccala per girarla ↻</p>
</div>
<div class="stack" style="gap:14px">
<p class="lab" style="margin:0;color:var(--cobalto)">Agenda non datata · edizione Vinile</p>
<h3 class="h h-m" style="margin:0"><a href="{URLS["lato-a-lato-b"]}">Lato A / Lato B</a></h3>
<p style="margin:0">Un’agenda a due facciate. Da un lato <b>le cose da fare</b>: mesi, 52 settimane, scadenze e liste. Girala e dall’altro ci sono <b>le cose da vivere</b>: posti da provare, i sì che hai detto, outfit e occasioni, desideri senza scadenza.</p>
<div class="facts"><span>{eur(LAB["price"])}</span><span>208 pagine</span><span>14 × 21,6 cm</span></div>
<div class="drop-actions">{compra("lato-a-lato-b")}<button type="button" class="btn btn-line flip-btn" data-flip-btn>Gira l’agenda ↻</button></div>
<a class="jump-link" href="{URLS["lato-a-lato-b"]}">Guarda dentro</a>
{avvisami("lato-a-lato-b", "drop-lato-ab", "Fatto! Ti scrivo appena Lato A / Lato B è su Amazon.")}
</div>
</article>
<article class="drop-card drop-korea">
<a class="korea-cover" href="{URLS["uno-due-tre-corea"]}"><img src="/assets/img/{COR["cover"]}" alt="Copertina di Uno, due, tre, Corea!: diario di viaggio di Lumen" width="700" height="1081" loading="lazy"></a>
<div class="stack" style="gap:14px">
<p class="lab" style="margin:0;color:var(--cobalto)">Diario di viaggio</p>
<h3 class="h h-m" style="margin:0"><a href="{URLS["uno-due-tre-corea"]}">Uno, due, tre, Corea!</a></h3>
<p style="margin:0">Per chi parte per la Corea, o la sogna da anni. Trenta giorni su doppia pagina, con lo spazio per i quattro scatti della cabina foto e il cerchio per il timbro di ogni posto.</p>
<div class="facts"><span>{eur(COR["price"])}</span><span>128 pagine</span></div>
<div class="drop-actions">{compra("uno-due-tre-corea")}</div>
{avvisami("uno-due-tre-corea", "drop-planner-korea", "Fatto! Ti scrivo appena il diario è su Amazon.")}
</div>
</article>
<article class="drop-card drop-adesivi">
<a class="ades-art" href="/linee/adesivi/"><img src="/assets/img/adesivi/foglio-04-vita-vera.webp" alt="Il foglio adesivi Vita vera: batteria sociale 12%, boh., ctrl Z, torno subito (forse) e altri" width="900" height="1279" loading="lazy"></a>
<div class="stack" style="gap:14px">
<p class="lab" style="margin:0;color:var(--cobalto)">In arrivo · foglio adesivi</p>
<h3 class="h h-m" style="margin:0">Vita vera</h3>
<p style="margin:0">Tredici adesivi per pc, agenda e borraccia: batteria sociale al 12%, 37 schede aperte, ctrl+Z sulla settimana, “torno subito (forse)”. Su pellicola rimovibile, per staccarli senza rovinare niente.</p>
<a class="jump-link" href="/linee/adesivi/">Guarda il foglio</a>
{signup("Avvisami all’uscita", "Fatto! Ti scrivo appena esce il foglio Vita vera.").replace('<input type="text" name="website"', '<input type="hidden" name="fonte" value="drop-adesivi-vita-vera"><input type="text" name="website"', 1)}
</div>
</article>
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
home = f'''<section class="hero4" aria-labelledby="titolo-home"><div class="wrap h4-grid">
<div class="h4-copy stack">
<p class="lab">Lumen · cose di carta</p>
<h1 class="h" id="titolo-home">Il tuo anno,<br><em>su carta.</em></h1>
<p class="lead">Agende, diari e quaderni <strong>da scrivere, giocare, regalare.</strong> Per i conti di casa, le cose da fare e quelle da vivere, il viaggio che sogni da anni.</p>
<ul class="h4-pick" aria-label="Scegli da dove iniziare">
<li><a href="{K_URL}"><img src="/assets/img/{K["cover"]}" alt="" width="46" height="69"><span><i class="hand">per i soldi</i><b>Kakebo 2027</b></span><em>{eur(K["price"])}</em></a></li>
<li><a href="{URLS["lato-a-lato-b"]}"><img src="/assets/img/drop/agenda-lato-vinile-a.jpg" alt="" width="46" height="73"><span><i class="hand">per le giornate</i><b>Lato A / Lato B</b></span><em class="nuovo">novità</em></a></li>
<li><a href="{URLS["uno-due-tre-corea"]}"><img src="/assets/img/{COR["cover"]}" alt="" width="46" height="71"><span><i class="hand">per i viaggi</i><b>Uno, due, tre, Corea!</b></span><em class="nuovo">novità</em></a></li>
</ul>
<div class="drop-actions"><a class="btn btn-blu" href="#drop">Guarda le novità</a><a class="jump-link" href="/shop/">Tutto lo shop</a></div>
</div>
<div class="h4-board" aria-label="Le agende di Lumen sul tavolino di un bar">
<figure class="h4-photo">{foto("foto-kakebo-bar", "Il Kakebo 2027 su un tavolino da bar, accanto a un matcha freddo e agli occhiali da sole", sizes="(max-width: 800px) 70vw, 34vw", eager=True)}<span class="h4-tape t1" aria-hidden="true"></span></figure>
<a class="h4-cover c-ab" href="{URLS["lato-a-lato-b"]}">{foto("foto-lato-a-croissant", "Lato A / Lato B su un tavolino di marmo, con croissant e caffè", sizes="(max-width: 800px) 40vw, 18vw", eager=True)}<span class="h4-tape t2" aria-hidden="true"></span></a>
<a class="h4-cover c-kr" href="{URLS["uno-due-tre-corea"]}">{foto("foto-corea-passaporto", "Uno, due, tre, Corea! accanto a un passaporto e al nastro washi", sizes="(max-width: 800px) 40vw, 18vw", eager=True)}<span class="h4-tape t3" aria-hidden="true"></span></a>
<span class="h4-note n1 hand" aria-hidden="true">i conti, al bar ↓</span>
<span class="h4-note n2 hand" aria-hidden="true">da fare / da vivere</span>
<span class="h4-note n3 hand" aria-hidden="true">prossima fermata: Seoul</span>
<span data-drag class="sticker-wrap h4-s1">{bollino("#D6F27E", spark("#141414", 18) + "<b>appena<br>uscite</b>", "bollino sticker s2")}</span>
<span data-drag class="sticker s4 h4-s2">#ehilumen</span>
<img data-drag class="sticker s3 h4-s3" src="/assets/brand/lumen-bollino-nero.svg" alt="" width="120" height="120" draggable="false">
</div>
</div></section>
<div class="tapes tapes-1">{tape(["Agende e planner", "Diari e scrapbook", "Libri e giochi", "Una casa editrice per creator", "Carta, non app", "#ehilumen"]).replace('class="tape"', 'class="tape tape-2"', 1)}</div>
{drops_section()}
{quiz_section()}

<section class="wrap" aria-labelledby="titolo-shop">
<div class="row-head"><h2 class="h h-l" id="titolo-shop">Lo shop di Lumen.</h2><a class="jump-link" href="/shop/">Vedi tutto lo shop</a></div>
<div class="shop-grid">{pcard("lato-a-lato-b")}{pcard("uno-due-tre-corea")}{pcard("kakebo-2027")}{pcard("caso-chiuso")}{TEASER_ADESIVI()}{TEASER_DIARI()}{TEASER_MATR()}</div>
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
<a href="/pubblica-con-lumen/" class="c-ink" style="--deco:#2B4BF2"><span class="lab" style="color:var(--lime)">Per creator</span><b>Pubblica con Lumen</b></a>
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

<section class="bg-ink" aria-labelledby="titolo-pubblica"><div class="wrap split">
<div class="stack" style="gap:24px">
<img class="ed-sticker" src="/assets/brand/lumen-bollino-cobalto.svg" alt="" width="150" height="150" loading="lazy">
<p class="lab" style="color:var(--lime);margin:0">Lumen casa editrice</p>
<h2 class="h h-l" id="titolo-pubblica">Hai un libro in testa? Facciamolo.</h2>
<p class="lead" style="color:#D8D3CC">Lumen è anche una casa editrice moderna. Lavoro con creator, illustratori e autori che hanno una community e un’idea: un’agenda, un planner, un manuale, un diario guidato. Tu porti la voce, Lumen il resto.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-lime" href="/pubblica-con-lumen/">Proponi il tuo progetto</a><a class="btn btn-line" href="https://studio.ehilumen.com/autori/" style="color:#FFF8F2;border-color:#FFF8F2">Hai già un libro? Ads per autori</a></div>
</div>
<ol class="steps-mini">
<li><b>01</b><span>Mi racconti l’idea e la tua community</span></li>
<li><b>02</b><span>Progettiamo contenuti, grafica e impaginazione insieme</span></li>
<li><b>03</b><span>Lo stampiamo e lo distribuiamo, su Amazon e su Lumen</span></li>
<li><b>04</b><span>Lo lanciamo insieme, con contenuti e campagne</span></li>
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
pages.append(page("/", "Lumen | Kakebo 2027, agende, libri e una casa editrice per creator",
                  "Lumen è uno studio italiano indipendente che crea agende, planner, diari e libri, ed è una casa editrice per creator. Il primo quaderno: il Kakebo 2027, il metodo giapponese per risparmiare.",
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
{add_btn("kakebo-2027", "mobile-buy btn btn-blu", "Acquista") if K_LIVE else '<a href="#acquista" class="mobile-buy btn btn-blu">Avvisami all’uscita</a>'}
''' + newsletter("Il 2027 comincia su carta.", "Il Kakebo 2027 è in arrivo. Iscriviti: ti scrivo appena esce, prima dei social." if not K_LIVE else "Iscriviti per ricevere le novità di Lumen.", "Avvisami", "Sei in lista! Ti scrivo appena esce.")
pages.append(page(K_URL, "Kakebo 2027 · il quaderno dei conti di casa | Lumen",
                  "Kakebo 2027 di Lumen: il metodo giapponese per risparmiare. 196 pagine a colori, un piano per ogni mese, 4 categorie e 4 domande. 16,90 €.",
                  kakebo, "prodotto", "og-kakebo.jpg",
                  f'<script type="application/ld+json">{prod_ld}</script>\n<script type="application/ld+json">{faq_ld}</script>\n'))

# ================= SHOP =================
# Struttura a scaffali (dicembre 2026): nastro con i punti fermi, momenti, scaffali per linea, ispirazioni, quiz, garanzie, catalogo completo, domande.
def rail(pids, extra=""):
    return '<div class="rail">' + "".join(pcard(p) for p in pids) + extra + '</div>'
def shelf(id_, lab, titolo, pids, link=None, extra=""):
    more = f'<a class="jump-link" href="{link[0]}">{link[1]}</a>' if link else ""
    return f'''<section class="wrap shelf" id="{id_}" aria-labelledby="t-{id_}"><div class="row-head"><div class="stack" style="gap:6px"><p class="lab" style="margin:0;color:var(--cobalto)">{lab}</p><h2 class="h h-m" id="t-{id_}">{titolo}</h2></div>{more}</div>{rail(pids, extra)}</section>'''
MOMENTI = [("#per-i-soldi", "per i soldi", "Kakebo 2027", "#2B4BF2", "#FFF8F2"), (URLS["lato-a-lato-b"], "per le giornate", "Lato A / Lato B", "#F7A8C8", "#141414"),
           (URLS["uno-due-tre-corea"], "per i viaggi", "Uno, due, tre, Corea!", "#E2DCF7", "#141414"), (URLS["caso-chiuso"], "per giocare", "Caso Chiuso", "#F3C52E", "#141414"),
           ("#regalo", "da regalare", "idee regalo", "#D6F27E", "#141414"), ("#tutto", "in arrivo", "adesivi, diari, sposi", "#141414", "#FFF8F2")]
ISPIRA = [(K_URL, "un anno senza sorprese sul conto", "Kakebo 2027", "foto-kakebo-aperto", None),
          (URLS["lato-a-lato-b"], "girala: dall’altra parte ci sono le serate da ricordare", "Lato A / Lato B", "foto-lato-b-serate", None),
          (URLS["uno-due-tre-corea"], "trenta giorni, trenta timbri", "Uno, due, tre, Corea!", "foto-corea-caffe", None),
          (URLS["caso-chiuso"], "200 enigmi, una penna, nessun indizio gratis", "Caso Chiuso", None, "/assets/img/" + CC["cover"])]
def ispira_tile(u, frase, nome, ft, img):
    pic = foto(ft, "", sizes="(max-width: 800px) 70vw, 25vw") if ft else f'<img src="{img}" alt="" loading="lazy">'
    return f'<a class="isp" href="{u}"><span class="isp-img">{pic}</span><span class="isp-txt"><i class="hand">{frase}</i><b>{nome} →</b></span></a>'
SHOP_FAQ = [("Dove si comprano i prodotti Lumen?", "Il Kakebo 2027 e Caso Chiuso si comprano su Amazon: il pulsante Acquista di ogni scheda ti porta direttamente alla pagina giusta. Le novità arrivano su Amazon nei giorni dopo l’uscita: finché il link non c’è, il pulsante dice “Su Amazon a breve”."),
            ("Posso mandarlo in regalo a un’altra persona?", "Sì. Su Amazon, al momento dell’ordine, puoi inserire l’indirizzo di chi lo riceve e scegliere l’opzione regalo."),
            ("Come sono stampati?", "I quaderni sono stampati su richiesta, uno per ordine: niente magazzini pieni e niente copie buttate."),
            ("Le agende sono datate?", "Il Kakebo 2027 segue l’anno 2027. Lato A / Lato B è non datata: puoi iniziarla in qualsiasi mese."),
            ("Come faccio a sapere quando esce qualcosa di nuovo?", "Iscriviti alla newsletter in fondo alla pagina: scriviamo solo quando esce un prodotto nuovo.")]
shop_faq_html = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in SHOP_FAQ)
shop = f'''<div class="tapes tapes-shop">{tape(["Progettato in Italia da Lumen", "Acquisto sicuro su Amazon", "Si può spedire in regalo", "Stampato su richiesta", "Carta, non app"]).replace('class="tape"', 'class="tape tape-2"', 1)}</div>
<section class="wrap shop-top" aria-labelledby="titolo-shop-top">
<div class="row-head"><div class="stack" style="gap:10px"><p class="lab" style="color:var(--cobalto);margin:0">Shop</p><h1 class="h h-l" id="titolo-shop-top">Tutto Lumen.</h1></div><p class="lead" style="max-width:520px">Agende, diari e giochi di carta. Scegli da dove iniziare.</p></div>
<nav class="moments" aria-label="Scegli per momento">{"".join(f'<a href="{h}" style="--bg:{bg};--fg:{fg}"><i class="hand">{a}</i><b>{b}</b></a>' for h, a, b, bg, fg in MOMENTI)}</nav>
</section>
<section class="wrap shelf shelf-hero" id="per-i-soldi" aria-labelledby="t-soldi"><div class="sh-hero">
<a class="sh-hero-img" href="{K_URL}">{foto("foto-kakebo-bar", "Il Kakebo 2027 su un tavolino da bar", sizes="(max-width: 800px) 100vw, 40vw", eager=True)}</a>
<div class="stack" style="gap:14px"><p class="lab" style="margin:0;color:var(--lime)">Da dove iniziare</p><h2 class="h h-l" id="t-soldi">Kakebo 2027.</h2>
<p class="lead" style="color:#D8D3CC">Il quaderno giapponese dei conti di casa. Due minuti la sera, un anno intero su carta.</p>
<div class="facts"><span>{eur(K["price"])}</span><span>196 pagine a colori</span><span>15,2 × 22,9 cm</span></div>
<div class="drop-actions">{add_btn("kakebo-2027", "btn btn-lime", "Acquista · " + eur(K["price"]))}<a class="jump-link" href="{K_URL}" style="color:#FFF8F2">Come funziona</a></div></div>
</div></section>
{shelf("preferiti", "Novità e preferiti", "Da scrivere, giocare, regalare.", ["lato-a-lato-b", "uno-due-tre-corea", "kakebo-2027", "caso-chiuso"], ("#tutto", "Tutto il catalogo"))}
<section class="wrap shelf" aria-labelledby="t-ispira"><div class="row-head"><div class="stack" style="gap:6px"><p class="lab" style="margin:0;color:var(--cobalto)">Lasciati ispirare</p><h2 class="h h-m" id="t-ispira">Una pagina alla volta.</h2></div></div>
<div class="rail rail-isp">{"".join(ispira_tile(*x) for x in ISPIRA)}</div></section>
<section class="wrap" aria-label="Quiz"><a class="quiz-band" href="/#quiz"><span class="lab">Quiz · tre domande</span><b class="h h-m">Che anno sarà il tuo 2027?</b><span class="btn btn-ink">Fai il quiz</span>{bollino("#D6F27E", spark("#141414", 20), "bollino qb-deco", 80)}</a></section>
<section class="wrap shelf" id="regalo" aria-labelledby="t-regalo"><a class="photo-banner" href="#tutto">{foto("foto-regalo-shop", "Il Kakebo 2027 e Caso Chiuso incartati con un nastro rosa", cls="photo", sizes="100vw")}<div class="over stack"><p class="lab" style="color:var(--cobalto);margin:0">Da regalare</p><h2 class="h h-m" id="t-regalo">Un regalo che si usa tutto l’anno.</h2><span class="go">Arriva direttamente a chi vuoi tu →</span></div></a></section>
<section class="wrap" aria-label="Perché comprare da Lumen"><ul class="trust">
<li>{bollino("#2B4BF2", spark("#FFF8F2", 18), "bollino", 46)}<b>Progettato in Italia</b><span>ogni pagina disegnata da Lumen</span></li>
<li>{bollino("#F7A8C8", spark("#141414", 18), "bollino", 46)}<b>Acquisto sicuro</b><span>paghi e ricevi con Amazon</span></li>
<li>{bollino("#D6F27E", spark("#141414", 18), "bollino", 46)}<b>Da regalare</b><span>spedisci a chi vuoi, con l’opzione regalo</span></li>
<li>{bollino("#141414", spark("#D6F27E", 18), "bollino", 46)}<b>Stampato su richiesta</b><span>niente copie buttate</span></li>
</ul></section>
<section class="wrap product-intro" id="tutto" aria-labelledby="t-tutto">
<div class="row-head"><h2 class="h h-m" id="t-tutto">Tutto il catalogo.</h2></div>
<div class="filters" role="group" aria-label="Filtra i prodotti"><button type="button" data-filter="" aria-pressed="true">Tutto</button><button type="button" data-filter="agende" aria-pressed="false">Agende e planner</button><button type="button" data-filter="giochi" aria-pressed="false">Giochi</button><button type="button" data-filter="arrivo" aria-pressed="false">In arrivo</button></div>
<div class="shop-grid">{pcard("lato-a-lato-b")}{pcard("uno-due-tre-corea")}{pcard("kakebo-2027")}{pcard("caso-chiuso")}{TEASER_ADESIVI()}{TEASER_DIARI()}{TEASER_MATR()}</div>
</section>
<section class="wrap shop-faq" aria-labelledby="t-faq"><h2 class="h h-m" id="t-faq">Domande sullo shop.</h2><div class="faq">{shop_faq_html}</div></section>
{recensioni_section()}''' + newsletter()
pages.append(page("/shop/", "Shop · agende, planner e libri | Lumen", "Tutti i prodotti Lumen: il Kakebo 2027, agende e planner, diari e scrapbook, giochi e la linea matrimonio.", shop, "shop"))
# Cornice per le schede dei prodotti creati dal backoffice (functions/p/[id].js ci inserisce il prodotto). Non va nella sitemap.
page("/prodotto/", "Prodotto | Lumen", "Cose di carta, da scrivere, giocare, regalare.", '<!--PRODOTTO-->' + newsletter(), "prodotto", extra='<meta name="robots" content="noindex">\n')

# ================= PAGINE PRODOTTO DELLE NUOVE USCITE =================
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
        "offers": {"@type": "Offer", "price": f"{p['price']:.2f}", "priceCurrency": "EUR", "url": f"{DOMAIN}{url}", "availability": "https://schema.org/PreOrder"}}, ensure_ascii=False)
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

# ================= AGENDE E PLANNER =================
agende = f'''<section class="drop-hero wrap line-hero" aria-labelledby="titolo-agende">
<div class="drop-copy stack">
<p class="lab">Lumen Agende</p>
<h1 class="h" id="titolo-agende">Agende e <em>planner.</em></h1>
<p class="lead">Quaderni per organizzare tempo, soldi e idee. Pagine studiate una per una, copertine che hai voglia di lasciare sul tavolo. La novità è il <strong>Kakebo 2027</strong>.</p>
<div class="drop-actions"><a class="btn btn-blu" href="{K_URL}">Scopri il Kakebo 2027 · {eur(K["price"])}</a><a href="#prossimi" class="jump-link">Cosa arriva dopo</a></div>
</div>
<div class="hero-art photo-art">{foto("foto-kakebo-bar", "Il Kakebo 2027 su un tavolino da bar, con una mano che tiene la penna", sizes="(max-width: 800px) 100vw, 45vw", eager=True)}{bollino("#D6F27E", spark("#141414", 18) + "<b>novità</b>", "bollino sticker s2")}</div>
</section>
<section class="wrap" style="padding-top:0"><div class="row-head"><h2 class="h h-m">Le agende di Lumen.</h2></div>
<div class="shop-grid">{pcard("lato-a-lato-b")}{pcard("uno-due-tre-corea")}{pcard("kakebo-2027")}</div></section>
<section class="wrap" id="prossimi" style="padding-top:0">
<div class="row-head"><h2 class="h h-m">Prossimamente.</h2><span class="hand" style="font-size:28px;color:var(--cobalto)">ci sto lavorando ✿</span></div>
<div class="grid">
<div class="step c-rosa"><h3>Planner</h3><p>Settimane, abitudini e obiettivi, senza date da buttare.</p></div>
<div class="step c-lime"><h3>Quaderni guidati</h3><p>Manuali da compilare, un tema alla volta.</p></div>
<div class="step c-blu"><h3>Agende d’artista</h3><p>Copertine firmate dai creativi con cui collaboro.</p></div>
</div>
</section>''' + newsletter("Vuoi vederle per prima?", "Una mail a ogni nuovo quaderno, con anteprima e qualche pagina in regalo.")
pages.append(page("/linee/agende/", "Agende e planner · Kakebo 2027 | Lumen", "Agende, planner e quaderni guidati Lumen. La novità: il Kakebo 2027, il quaderno giapponese dei conti di casa.", agende, "linea"))

# ================= DIARI E SCRAPBOOK =================
diari = f'''<section class="wrap center" style="padding-bottom:40px">
<span class="lab">In arrivo</span>
<h1 style="margin:0;display:flex;flex-wrap:wrap;align-items:baseline;justify-content:center;gap:0 12px"><span class="wm-h" style="font-size:clamp(50px,9vw,72px)">{wordmark(label=True)}</span><span class="hand" style="font-size:clamp(44px,8vw,62px);color:var(--cobalto);transform:rotate(-4deg)">diari</span></h1>
<p class="lead">Diari di viaggio, scrapbook e album da riempire di biglietti, foto, mappe e ricordi. Pagine con spazio per incollare, scrivere e disegnare. Sto scegliendo carte e artisti: lascia la tua email e sarai tra i primi a vederli.</p>
<div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center"><span class="chip">Diari di viaggio</span><span class="chip">Scrapbook</span><span class="chip">Album dei ricordi</span><span class="chip">Quaderni da collage</span></div>
</section>
<section class="wrap" style="padding-top:0;max-width:760px">{foto("foto-caffe-scontrini", "Scontrini, monete, un croissant e una macchina fotografica rosa su un tavolino al sole", sizes="(max-width: 800px) 100vw, 760px")}</section>''' + newsletter("Avvisami quando escono.", "Una sola email al lancio, con l’anteprima e un vantaggio per i primi iscritti.", "Avvisami", "Sei in lista! Ti scrivo al lancio.")
pages.append(page("/linee/diari/", "Diari di viaggio e scrapbook · in arrivo | Lumen", "Diari di viaggio, scrapbook e album dei ricordi Lumen: in arrivo. Iscriviti per vederli per primo.", diari, "linea"))

# ================= PUBBLICA CON LUMEN =================
pub_faq = [("Chi può proporre un progetto?", "Creator, illustratori, autori, educatori e professionisti che hanno qualcosa da dire e una community con cui condividerlo, piccola o grande. Conta di più un’idea chiara e un pubblico che ti segue con interesse."),
           ("Che tipo di prodotti pubblica Lumen?", "Prodotti editoriali di carta: libri, agende, planner, quaderni guidati, manuali, diari e scrapbook. Il Kakebo 2027 è un esempio di quello che so fare."),
           ("Devo avere già il contenuto pronto?", "No. Puoi arrivare con un’idea, una bozza o un progetto quasi finito: lo sviluppiamo insieme dal punto in cui sei."),
           ("Come funzionano compenso e diritti?", "Ogni progetto è diverso, quindi definiamo insieme un accordo scritto e trasparente prima di iniziare. Il tuo nome resta sul prodotto, accanto a quello di Lumen."),
           ("Dove verrà venduto?", "Sullo shop di Lumen e su Amazon, con stampa su richiesta: niente magazzino da riempire. Lo lanciamo insieme con contenuti, newsletter e campagne."),
           ("Sono un’illustratrice, posso collaborare anche senza un libro mio?", "Sì: cerco anche illustratrici, illustratori e designer per copertine, agende e adesivi. C’è una <a href=\"/illustratori/\">open call dedicata</a>.")]
pub_faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in pub_faq)
pubblica = f'''<section class="bg-ink"><div class="wrap split">
<div class="stack" style="gap:24px">
<p class="crumb" style="margin:0"><a href="/" style="color:inherit">Home</a> / <a href="/creator/" style="color:inherit">Creator</a> / Pubblica con Lumen</p>
<img class="ed-sticker" src="/assets/brand/lumen-bollino-cobalto.svg" alt="" width="150" height="150" loading="lazy">
<p class="lab" style="color:var(--lime);margin:0">Lumen casa editrice</p>
<h1 class="h h-l">Il tuo libro, la tua agenda, il tuo nome.</h1>
<p class="lead" style="color:#D8D3CC">Lumen è una casa editrice moderna per creator. Se hai una community e un’idea, la trasformiamo in un prodotto di carta bello, utile e pronto da vendere: un libro, un’agenda, un planner, un quaderno guidato.</p>
<a class="btn btn-lime" href="#proposta" style="align-self:flex-start">Proponi il tuo progetto</a>
</div>
<div class="who"><span class="chip">Creator e influencer</span><span class="chip">Illustratrici e illustratori</span><span class="chip">Autrici e autori</span><span class="chip">Coach ed educatori</span><span class="chip">Professionisti con un metodo</span></div>
</div></section>

<section class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Cosa possiamo fare insieme.</h2>
<div class="grid">
<div class="step c-rosa"><h3>Libri</h3><p>Raccolte, manuali, libri illustrati o di giochi, con la tua voce.</p></div>
<div class="step c-lime"><h3>Agende e planner</h3><p>Il tuo metodo per organizzare tempo, soldi, abitudini o progetti.</p></div>
<div class="step c-blu"><h3>Quaderni guidati</h3><p>Pagine da compilare che accompagnano la tua community passo passo.</p></div>
<div class="step c-lime"><h3>Diari e scrapbook</h3><p>Per viaggi, ricordi e collezioni, con il tuo stile dalla copertina all’ultima pagina.</p></div>
</div>
</section>

<section class="bg-white"><div class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Come funziona.</h2>
<div class="timeline">
<div><b>01</b><h3>Mi racconti l’idea</h3><p>Chi sei, a chi parli e cosa vorresti creare. Ti rispondo con un primo parere.</p></div>
<div><b>02</b><h3>Lo progettiamo insieme</h3><p>Struttura, contenuti, grafica e impaginazione. Vedi e approvi ogni pagina.</p></div>
<div><b>03</b><h3>Stampa e distribuzione</h3><p>Stampa su richiesta, vendita sullo shop di Lumen e su Amazon. Niente magazzino.</p></div>
<div><b>04</b><h3>Il lancio</h3><p>Lo presentiamo insieme: contenuti per i tuoi social, newsletter e campagne.</p></div>
</div>
</div></section>

<section class="wrap split">
<div class="stack">
<p class="lab" style="color:var(--cobalto);margin:0">Cosa mette Lumen</p>
<h2 class="h h-l">Tu porti la voce. Lumen tutto il resto.</h2>
<ul class="ticks big">
<li>{spark("#2B4BF2", 14)} Sviluppo dell’idea e struttura editoriale</li>
<li>{spark("#2B4BF2", 14)} Design, copertina e impaginazione</li>
<li>{spark("#2B4BF2", 14)} Stampa, pubblicazione e distribuzione</li>
<li>{spark("#2B4BF2", 14)} Pagina prodotto, vendita e assistenza clienti</li>
<li>{spark("#2B4BF2", 14)} Strategia di lancio e campagne pubblicitarie</li>
</ul>
</div>
<a class="feature" href="{K_URL}" style="flex:1 1 380px">
<img src="/assets/img/{K["cover"]}" alt="Copertina del Kakebo 2027" loading="lazy">
<div class="stack"><p class="lab" style="color:var(--cobalto);margin:0">Un esempio</p><h3 class="h h-m">Kakebo 2027</h3><p>196 pagine progettate, scritte e impaginate da Lumen.</p><span class="go">Sfoglialo →</span></div>
</a>
</section>

<section class="mini-wrap" id="proposta"><div class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:10px">Proponi il tuo progetto.</h2>
<p class="muted" style="margin:0 0 26px">Bastano un link e poche righe. Leggo tutte le proposte e rispondo a ognuna.</p>
<form class="form" data-form="pubblica" data-ok="Grazie! Ho ricevuto il tuo progetto: ti rispondo presto." novalidate>
<input type="hidden" name="tipo" value="pubblica"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Nome e cognome<input name="nome" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Instagram, TikTok, portfolio o sito<input name="profilo" required placeholder="@tuonome o https://"></label>
<label class="field">Quanto è grande la tua community<select name="community"><option>Sto iniziando</option><option>Meno di 5.000 persone</option><option>Da 5.000 a 50.000</option><option>Da 50.000 a 250.000</option><option>Oltre 250.000</option></select></label>
<label class="field">Cosa vorresti creare<select name="prodotto"><option>Libro</option><option>Agenda o planner</option><option>Quaderno guidato</option><option>Manuale</option><option>Diario o scrapbook</option><option>Collaborazione grafica (copertine, agende, adesivi)</option><option>Non lo so ancora</option></select></label>
<label class="field">A che punto sei<select name="fase"><option>Ho un’idea</option><option>Ho una bozza</option><option>Il contenuto è quasi pronto</option></select></label>
<label class="field full">Raccontami il progetto<textarea name="idea" required placeholder="Di cosa parla, a chi si rivolge, perché proprio tu"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</label>
<label class="check full"><input type="checkbox" name="marketing" value="si"> Sì, voglio ricevere via email novità, uscite e offerte di Lumen. Il consenso è facoltativo e posso revocarlo quando voglio.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia la proposta</button><p class="form-msg" role="status"></p></div>
</form>
</div></section>

<section class="wrap"><a class="hub-band" href="https://studio.ehilumen.com/autori/"><span class="lab" style="color:var(--lime)">Hai già pubblicato da solo?</span><b>Ti aiutiamo a vendere il tuo libro con Amazon Ads e Meta Ads.</b><span class="go">Scopri i servizi per autori →</span></a></section>

<section class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:20px">Domande frequenti.</h2>
{pub_faq_html}
</section>'''
pages.append(page("/pubblica-con-lumen/", "Pubblica con Lumen · casa editrice per creator, illustratori e autori",
                  "Sei un creator, un’illustratrice o un’autrice? Con Lumen pubblichi il tuo libro, la tua agenda o il tuo planner: progettazione, stampa, vendita e lancio.",
                  pubblica, "pubblica"))

# ================= LANCIA IL TUO LIBRO (servizi per autori) =================
aut_pk = [
    ("c-bianco", "01", "Amazon Ads", "Farsi trovare su Amazon", "390 €", "una tantum · setup e 30 giorni",
     "Per un libro già pubblicato che non compare nelle ricerche.",
     ["Analisi di titolo, sottotitolo, 7 parole chiave, 3 categorie e descrizione",
      "3 campagne Sponsored Products: automatica, per parole chiave, per libri simili",
      "Ottimizzazione settimanale di offerte e parole negative per 30 giorni",
      "Report finale con punto di pareggio (ACOS massimo) e prossimi passi"],
     "5-10 € al giorno", "btn-line"),
    ("c-blu", "02", "Meta Ads", "Lettori da Instagram", "690 €", "8 settimane di gestione",
     "Per un libro con un pubblico definito, da sfogliare o da regalare.",
     ["Strategia e 3-4 messaggi da mettere alla prova",
      "4 creatività progettate da Lumen, in formato feed e storie, con i testi",
      "Campagna con link diretto ad Amazon e misurazione delle vendite dove disponibile",
      "Aggiornamento ogni 2 settimane e report finale"],
     "10-15 € al giorno", "btn-lime"),
    ("c-lime", "03", "Lancio", "Lancio completo", "1.490 €", "3 mesi · 4 settimane prima dell’uscita e 8 dopo",
     "Per un libro in uscita, da preparare prima della pubblicazione.",
     ["Tutto ciò che è incluso nei pacchetti 01 e 02",
      "Pagina del libro con anteprima, link d’acquisto e raccolta email",
      "3 email di lancio e 6 grafiche per i tuoi canali social",
      "Piano recensioni conforme alle regole di Amazon"],
     "600-900 € in totale", "btn-ink"),
]
def aut_card(c):
    cls, n, tag, t, price, dur, per, items, budget, btn = c
    li = "".join(f"<li>{spark('#2B4BF2' if cls != 'c-blu' else '#D6F27E', 12)} {x}</li>" for x in items)
    return f'''<article class="pk {cls}">
<div class="pk-top"><span class="pk-n">{n}</span><span class="pk-tag">{tag}</span></div>
<h3>{t}</h3><p class="pk-per">{per}</p>
<ul class="pk-list">{li}</ul>
<div class="pk-foot"><div><b class="pk-price">{price}</b><span class="pk-dur">{dur}</span><span class="pk-dur">Budget pubblicitario consigliato: {budget}</span></div>
<a class="btn {btn}" href="#richiesta" data-pk="{t}">Richiedi</a></div>
</article>'''
aut_faq = [("Garantite un numero di vendite?", "No. Nessuno può garantirlo in modo onesto. Garantiamo un metodo, un tetto di spesa definito prima di partire e report chiari su cosa ha funzionato."),
           ("Per quali libri funziona meglio?", "Manuali, libri pratici, agende, libri per bambini e serie, con un prezzo di copertina da 12 € in su. Se la royalty è sotto i 2 € a copia, di solito conviene lavorare prima su scheda e prezzo: te lo diciamo nel check."),
           ("Il budget pubblicitario è compreso?", "No. Lo paghi direttamente ad Amazon o a Meta con la tua carta, così resta sempre sotto il tuo controllo. Il prezzo del pacchetto copre strategia, creatività, gestione e report."),
           ("Devo aver pubblicato con Lumen?", "No. Il servizio è aperto a tutti gli autori che pubblicano su Amazon KDP, in modo indipendente o con un piccolo editore."),
           ("Come gestite le recensioni?", "Solo copie omaggio senza obbligo di recensione. Niente scambi di recensioni né richieste ad amici e parenti: sono vietati da Amazon e possono penalizzare l’account."),
           ("Come si paga?", "50% all’avvio e 50% a metà percorso. Il check della scheda si paga alla consegna e viene scalato se prosegui con un pacchetto entro 30 giorni.")]
aut_faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in aut_faq)
autori = f'''<section class="bg-ink"><div class="wrap split">
<div class="stack" style="gap:22px">
<p class="crumb" style="margin:0"><a href="/" style="color:inherit">Home</a> / Ads per autori</p>
<p class="lab" style="color:var(--lime);margin:0">Lumen Studio · servizi per autori</p>
<h1 class="h h-l">Il tuo libro è pubblicato. Ora deve essere trovato.</h1>
<p class="lead" style="color:#D8D3CC">Campagne Amazon Ads e Meta Ads per autori indipendenti su Amazon KDP. Partiamo dai numeri: calcoliamo quanto puoi spendere per ogni copia venduta e lavoriamo sotto quella soglia.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-lime" href="#richiesta">Richiedi il check della scheda · 90 €</a><a class="btn btn-line" href="#pacchetti" style="color:#FFF8F2;border-color:#FFF8F2">Vedi i pacchetti</a></div>
</div>
<div class="aut-num">
<div><b>01</b><span>Analisi della scheda Amazon prima di qualsiasi campagna</span></div>
<div><b>02</b><span>Punto di pareggio calcolato sulla tua royalty</span></div>
<div><b>03</b><span>Budget pubblicitario pagato da te, sempre sotto controllo</span></div>
<div><b>04</b><span>Report chiari, senza gergo</span></div>
</div>
</div></section>

<section class="wrap" id="pacchetti">
<p class="lab" style="color:var(--cobalto);margin:0 0 10px">Pacchetti</p>
<h2 class="h h-l" style="margin:0 0 12px">Tre modi per far crescere le vendite.</h2>
<p class="muted" style="margin:0 0 30px;max-width:46em">Prezzi IVA esclusa. Il budget pubblicitario non è incluso: lo paghi direttamente ad Amazon o a Meta.</p>
<div class="pk-grid">{"".join(aut_card(c) for c in aut_pk)}</div>
<div class="pk-extra">
<div><b>Check della scheda Amazon</b><span>Analisi scritta con le correzioni da fare · 90 €, scalati dal pacchetto</span></div>
<div><b>Mantenimento Amazon Ads</b><span>Dopo il pacchetto 01 · 120 € al mese</span></div>
<div><b>Mantenimento Meta Ads</b><span>2 nuove creatività al mese · 250 € al mese</span></div>
<div><b>Pagina del libro</b><span>Landing con anteprima e raccolta email · 390 €</span></div>
</div>
</section>

<section class="bg-white"><div class="wrap">
<h2 class="h h-l" style="margin-bottom:28px">Come lavoriamo.</h2>
<div class="timeline">
<div><b>01</b><h3>Analisi</h3><p>Copertina, titolo, parole chiave, categorie e prezzo. Se la scheda non converte, le ads non bastano.</p></div>
<div><b>02</b><h3>Numeri</h3><p>Royalty, punto di pareggio e budget. Sai prima quanto investire e cosa aspettarti.</p></div>
<div><b>03</b><h3>Campagne</h3><p>Partiamo con budget contenuti e più messaggi a confronto. Teniamo ciò che vende, spegniamo il resto.</p></div>
<div><b>04</b><h3>Report</h3><p>Risultati, decisioni prese e prossimi passi, in un documento che si legge in cinque minuti.</p></div>
</div>
</div></section>

<section class="wrap split">
<div class="stack">
<p class="lab" style="color:var(--cobalto);margin:0">Il metodo, sui nostri libri</p>
<h2 class="h h-m">Lo applichiamo prima ai titoli Lumen.</h2>
<p class="lead" style="margin:0">Il Kakebo 2027 è il nostro primo banco di prova: scheda Amazon, parole chiave, sei messaggi creativi e un piano di test in tre fasi. Pubblicheremo qui i risultati da gennaio 2027, quando le campagne avranno dati sufficienti.</p>
</div>
<a class="feature" href="{K_URL}" style="flex:1 1 380px">
<img src="/assets/img/{K["cover"]}" alt="Copertina del Kakebo 2027" loading="lazy">
<div class="stack"><p class="lab" style="color:var(--cobalto);margin:0">Caso studio in corso</p><h3 class="h h-m">Kakebo 2027</h3><p>196 pagine, pubblicato su Amazon KDP.</p><span class="go">Vedi il libro →</span></div>
</a>
</section>

<section class="mini-wrap" id="richiesta"><div class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:10px">Parliamo del tuo libro.</h2>
<p class="muted" style="margin:0 0 26px">Inviaci il link Amazon e qualche informazione. Rispondiamo entro due giorni lavorativi con un primo parere e il pacchetto più adatto.</p>
<form class="form" data-form="autori" data-ok="Grazie! Abbiamo ricevuto la richiesta: ti rispondiamo entro due giorni lavorativi." novalidate>
<input type="hidden" name="tipo" value="autori"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Nome e cognome<input name="nome" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Link Amazon del libro<input name="libro" required placeholder="https://www.amazon.it/dp/..."></label>
<label class="field">Servizio che ti interessa<select name="pacchetto"><option>Check della scheda (90 €)</option><option>Farsi trovare su Amazon (390 €)</option><option>Lettori da Instagram (690 €)</option><option>Lancio completo (1.490 €)</option><option>Non lo so ancora</option></select></label>
<label class="field">Il libro è<select name="stato"><option>Già pubblicato</option><option>In uscita nei prossimi 3 mesi</option><option>In lavorazione</option></select></label>
<label class="field">Budget pubblicitario mensile previsto<select name="budget"><option>Meno di 150 €</option><option>150-300 €</option><option>300-600 €</option><option>Oltre 600 €</option></select></label>
<label class="field full">Raccontaci il libro<textarea name="note" placeholder="Genere, prezzo di copertina, a chi si rivolge, cosa hai già provato"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required> Ho letto la <a href="/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</label>
<label class="check full"><input type="checkbox" name="marketing" value="si"> Sì, voglio ricevere via email novità, uscite e offerte di Lumen. Il consenso è facoltativo e posso revocarlo quando voglio.</label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia la richiesta</button><p class="form-msg" role="status"></p></div>
</form>
</div></section>

<section class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:20px">Domande frequenti.</h2>
{aut_faq_html}
</section>'''
# La pagina Ads per autori ora vive su Lumen Studio (studio.py): /lancia-il-tuo-libro/ rimanda lì dal middleware.


# ================= SEZIONE CREATOR (scelta) =================
# Dicembre 2026: sostituisce /per-autori/ (301 in _redirects).
cr_timbri = "".join(f'<span class="on">{bollino("#F7A8C8", spark("#2B4BF2", 18), "bollino", 46)}</span>' if i < 3 else "<span></span>" for i in range(5))
creator = f'''<section class="amb-hero cr-hero"><div class="wrap center">
<p class="lab" style="color:var(--cobalto);margin:0">Lumen per creator</p>
<h1 class="h h-l">Tu cosa sai fare? <span class="hand amb-hand">scegli da dove cominciare</span></h1>
<p class="lead" style="margin:0 auto">Racconti, scrivi o disegni: ci sono tre modi per fare qualcosa insieme a Lumen.</p>
</div></section>

<section class="wrap cr-wrap" aria-label="I tre modi per collaborare">
<div class="cr-grid">
<a class="cr-card cr-lilla" href="/ambassador/">
<div class="cr-art" aria-hidden="true"><div class="cr-tessera"><b class="wm">lumen</b><div>{cr_timbri}</div></div></div>
<p class="lab">Racconti</p>
<h2>Diventa ambassador</h2>
<p>Usi un prodotto Lumen e lo mostri nei tuoi contenuti. Ogni contenuto approvato vale un timbro e i timbri sbloccano regali e anteprime.</p>
<span class="btn btn-blu">Scopri il programma</span>
</a>
<a class="cr-card cr-rosa" href="/pubblica-con-lumen/">
<div class="cr-art" aria-hidden="true"><div class="cr-libro"><span class="hand">il tuo titolo</span><small>il tuo nome</small><b class="wm">lumen</b></div></div>
<p class="lab">Scrivi, progetti</p>
<h2>Pubblica con Lumen</h2>
<p>Hai un’idea e una community. La trasformiamo insieme in un libro, un’agenda o un planner con il tuo nome in copertina.</p>
<span class="btn btn-blu">Proponi il tuo progetto</span>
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
pages.append(page("/creator/", "Sei creator? Ambassador, autori e illustratori | Lumen",
                  "Tre modi per collaborare con Lumen: diventa ambassador, pubblica il tuo libro o la tua agenda, illustra uno dei prossimi prodotti di carta.",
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
           ("Come funzionano condizioni, diritti e compenso?", "Li definiamo insieme, progetto per progetto, e li mettiamo per iscritto prima di iniziare a disegnare."),
           ("È la stessa cosa di «Pubblica con Lumen»?", 'No. Qui il prodotto nasce insieme: noi portiamo formato e struttura, tu le illustrazioni e il tuo mondo. Se invece hai scritto un libro e cerchi una casa editrice, la pagina giusta è <a href="/pubblica-con-lumen/">Pubblica con Lumen</a>.')]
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
<div><b>03</b><h3>Mettiamo tutto per iscritto</h3><p>Condizioni, tempi e uso delle illustrazioni, prima di iniziare a disegnare.</p></div>
<div><b>04</b><h3>Nasce il prodotto</h3><p>Tu disegni, noi impaginiamo e prepariamo la stampa. In copertina c’è anche il tuo nome.</p></div>
</div>
</section>

<section class="mini-wrap" id="candidati"><div class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:10px">Facci vedere cosa disegni.</h2>
<p class="muted" style="margin:0 0 26px">Bastano un link ai tuoi lavori e poche righe.</p>
<form class="form" data-form="illustratori" data-ok="Grazie! Abbiamo ricevuto la tua candidatura: guardiamo i tuoi lavori e ti scriviamo." novalidate>
<input type="hidden" name="tipo" value="illustratori"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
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
                  illustratori, "illustratori"))

# ================= PROGRAMMA AMBASSADOR · LA TESSERA LUMEN =================
# Dicembre 2026: programma evergreen, niente compensi in denaro. Ogni contenuto approvato vale un timbro; i timbri sbloccano premi fissi.
# Le richieste arrivano in admin → Richieste con tipo "ambassador". I timbri si contano a mano e si comunicano via email.
AMB_TAPPE = [(1, "Benvenuta nel club", "Ricondividiamo il tuo contenuto sui profili Lumen e ti disegniamo uno sfondo per il telefono con il tuo nome.", "c-bianco"),
             (2, "Un regalo", "Un prodotto Lumen a scelta, spedito a casa tua. Gratis.", "c-rosa"),
             (4, "In anteprima", "Le nuove uscite ti arrivano a casa prima del lancio, prima che chiunque altro le veda.", "c-lime"),
             (6, "Le voci di Lumen", "Il tuo nome e il tuo profilo su questa pagina e un post in collaborazione che esce su tutti e due i profili.", "c-blu"),
             (10, "La tua pagina", "Una pagina firmata da te dentro una prossima uscita Lumen e una corsia preferenziale per creare il tuo prodotto con Pubblica con Lumen.", "c-rosa")]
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
<input type="hidden" name="tipo" value="ambassador"><input type="text" name="website" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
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
