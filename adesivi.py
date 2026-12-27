# Adesivi: i quattro fogli A5, il quiz «Che adesivo sei?» e la prova sulla copertina (/linee/adesivi/).
# Le immagini e le misure reali di ogni adesivo (in mm) stanno in adesivi.json, ricavate dai file di stampa.
# I quattro id dei fogli sono anche le voci "foglio-…" di LISTE_ATTESA (functions/_lib/iscrizioni.js): così si vede quale foglio è più richiesto.
AD_URL = "/linee/adesivi/"
AD_PEZZI = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "adesivi.json"), encoding="utf-8"))
FOGLI = {
    "lato-b": {"n": "01", "nome": "Lato B", "pezzi": 13, "frase": "Per le cose da vivere, non da fare.",
               "ris": "Le cose da fare possono aspettare, quelle da vivere no. Per te una cassetta, un vinile, un biglietto valido per un giorno senza fretta e un onesto “non è un no, è un non ora”.",
               "libro": "lato"},
    "planner": {"n": "02", "nome": "Planner", "pezzi": 39, "frase": "Giorni, mesi, scadenze e cose da rimandare.",
                "ris": "Ti piace vedere la settimana prima che cominci. Per te giorni, mesi, scadenze e un “da rimandare (senza sensi di colpa)”, perché ogni tanto capita anche a te.",
                "libro": "lato"},
    "kakebo-kit": {"n": "03", "nome": "Kakebo kit", "pezzi": 24, "frase": "Le quattro categorie e dieci “zero speso”.",
                   "ris": "I conti li guardi in faccia. Per te le quattro categorie del Kakebo, dieci bollini “zero speso” e un “fine mese, ce l’ho fatta” da guadagnarti.",
                   "libro": "kakebo"},
    "vita-vera": {"n": "04", "nome": "Vita vera", "pezzi": 13, "frase": "Per le giornate da batteria sociale al 12%.",
                  "ris": "Batteria sociale al 12%, 37 schede aperte, pausa pranzo sacra. Per te gli adesivi che rispondono al posto tuo quando hai finito le parole.",
                  "libro": "lato"},
}
# id: (nome, copertina, larghezza e altezza dell'immagine, larghezza vera del libro in mm, pagina)
AD_LIBRI = {"lato": ("Lato A / Lato B", "/assets/img/drop/agenda-lato-vinile-a.jpg", 700, 1114, 140, "/prodotti/lato-a-lato-b/"),
            "kakebo": ("Kakebo 2027", "/assets/img/kakebo-copertina.jpg", 919, 1388, 152, "/kakebo-2027/"),
            "corea": ("Uno, due, tre, Corea!", "/assets/img/corea/corea-copertina.jpg", 700, 1081, 140, "/prodotti/uno-due-tre-corea/")}
AD_QUIZ = [
    ("A febbraio, la tua agenda…", [("vita-vera", "è dispersa dal 9 gennaio"), ("planner", "è ancora in ordine, colori compresi"), ("lato-b", "è piena di biglietti e scontrini del bar"), ("kakebo-kit", "ha una pagina di conti che fa un po’ paura")]),
    ("Domenica sera…", [("kakebo-kit", "guardo quanto ho speso, con coraggio"), ("lato-b", "sono ancora fuori"), ("vita-vera", "fisso il soffitto e penso a lunedì"), ("planner", "preparo la settimana, con calma")]),
    ("Il messaggio che mandi più spesso…", [("planner", "“ti ho mandato l’invito in calendario”"), ("vita-vera", "“scusa, vedo solo ora”"), ("kakebo-kit", "“quanto ti devo?”"), ("lato-b", "“sono sotto casa tua, scendi”")]),
    ("In borsa non manca mai…", [("lato-b", "il biglietto di un concerto"), ("kakebo-kit", "uno scontrino, non si sa mai"), ("planner", "una penna che scrive davvero"), ("vita-vera", "un caricatore, di solito scarico")]),
    ("Quest’anno vorresti…", [("kakebo-kit", "arrivare a fine mese senza sorprese"), ("planner", "finire le cose che inizi"), ("vita-vera", "dire qualche no in più"), ("lato-b", "dire qualche sì in più")]),
]

def foglio_img(k, lazy=True, alt=None):
    f = FOGLI[k]
    return f'<img src="/assets/img/adesivi/fogli/{k}.webp" alt="{alt if alt is not None else "Il foglio adesivi " + f["nome"]}" width="900" height="1277"{" loading=lazy" if lazy else ""}>'

def foglio_card(k):
    """Scheda di un foglio, uguale nello shop e nella pagina adesivi. Senza data-pid: lo shop automatico la nasconderebbe."""
    f = FOGLI[k]
    return f'''<article class="pcard" data-cat="adesivi arrivo">
<a class="pimg pimg-b pimg-foglio" href="{AD_URL}?foglio={k}#prova" data-foglio="{k}" tabindex="-1">{foglio_img(k)}</a>
<p class="lab">Adesivi · in arrivo</p>
<h3 class="h h-s"><a href="{AD_URL}?foglio={k}#prova" data-foglio="{k}">{f["nome"]}</a></h3>
<p>{f["frase"]} Foglio A5, {f["pezzi"]} adesivi.</p>
<div class="prow"><a class="btn btn-line pbtn" href="{AD_URL}?foglio={k}#avvisami" data-foglio="{k}">Avvisami all’uscita</a></div>
</article>'''

def FOGLI_CARDS(): return "".join(foglio_card(k) for k in FOGLI)

def adesivi_page():
    qs = "".join(f'<fieldset class="qz-q" data-q="{i}"><legend><span class="qz-n">{i+1}/{len(AD_QUIZ)}</span>{q}</legend><div class="qz-opts">'
                 + "".join(f'<button type="button" class="qz-o" data-v="{v}">{t}</button>' for v, t in opts) + "</div></fieldset>"
                 for i, (q, opts) in enumerate(AD_QUIZ))
    ris = "".join(f'''<div class="qz-res ad-res" data-res="{k}" tabindex="-1" hidden>{foglio_img(k)}
<div class="stack" style="gap:12px"><p class="hand" style="margin:0;font-size:28px;color:var(--cobalto)">il tuo foglio è</p><h2 class="h h-m" style="margin:0">{f["nome"]}.</h2><p style="margin:0">{f["ris"]}</p>
<div class="drop-actions"><a class="btn btn-blu" href="#prova" data-foglio="{k}">Provalo sulla tua agenda</a><button type="button" class="btn btn-line" data-condividi="{k}">Condividi</button></div>
<button type="button" class="jump-link qz-again" data-qz-reset style="align-self:flex-start">Rifai il quiz</button><p class="fine" role="status" data-condiviso style="margin:0"></p></div></div>''' for k, f in FOGLI.items())
    libri = "".join(f'<button type="button" data-libro="{k}" aria-pressed="{"true" if k == "lato" else "false"}">{v[0]}</button>' for k, v in AD_LIBRI.items())
    fogli = "".join(f'<button type="button" data-tab-foglio="{k}" aria-pressed="{"true" if k == "lato-b" else "false"}">{f["nome"]}</button>' for k, f in FOGLI.items())
    dati = json.dumps({"fogli": {k: {"nome": f["nome"], "libro": f["libro"], "pezzi": AD_PEZZI[k]} for k, f in FOGLI.items()},
                       "libri": {k: {"nome": v[0], "img": v[1], "w": v[2], "h": v[3], "mm": v[4], "url": v[5]} for k, v in AD_LIBRI.items()}}, ensure_ascii=False).replace("</", "<\\/")
    return f'''<section class="wrap ad-quiz" id="quiz" aria-labelledby="t-quiz"><div class="qz-box" data-quiz-adesivi>
<div class="qz-head stack" style="gap:14px"><p class="lab" style="margin:0">Cinque domande</p><h1 class="h h-l" id="t-quiz">Che adesivo sei?</h1><p class="lead">Rispondi d’istinto: ti diciamo quale foglio ti somiglia e lo provi subito sulla copertina.</p>
<a class="jump-link" href="#fogli" style="align-self:flex-start">Vai ai quattro fogli</a></div>
<div class="qz-body">{qs}{ris}</div>
<span class="qz-deco" aria-hidden="true">{bollino("#D6F27E", spark("#141414", 22), "bollino", 86)}</span>
</div></section>
<section class="wrap ad-prova" id="prova" aria-labelledby="t-prova">
<div class="row-head"><div class="stack" style="gap:8px"><h2 class="h h-l" id="t-prova">Vesti la tua agenda.</h2><p class="lead">Tocca un adesivo per metterlo in copertina, poi spostalo dove vuoi. Le proporzioni sono quelle vere.</p></div></div>
<div class="ad-banco">
<div class="ad-piano">
<div class="ad-tabs" role="group" aria-label="Scegli il libro">{libri}</div>
<div class="ad-libro" data-libro-box><img src="{AD_LIBRI["lato"][1]}" alt="Copertina di {AD_LIBRI["lato"][0]}" width="700" height="1114" data-copertina></div>
<div class="ad-azioni"><button type="button" class="btn btn-ink" data-salva disabled>Salva l’immagine</button><button type="button" class="linkbtn" data-togli disabled>Togli l’ultimo</button><button type="button" class="linkbtn" data-svuota disabled>Ricomincia</button></div>
<p class="fine" role="status" data-stato style="margin:0"></p>
</div>
<div class="ad-cassetto">
<div class="ad-tabs" role="group" aria-label="Scegli il foglio">{fogli}</div>
<div class="ad-pezzi" data-pezzi></div>
</div>
</div>
</section>
<section class="wrap product-intro" id="fogli" aria-labelledby="t-fogli"><div class="row-head"><h2 class="h h-l" id="t-fogli">Quattro fogli, 89 adesivi.</h2></div>
<div class="shop-grid ad-grid">{FOGLI_CARDS()}</div></section>
<div id="avvisami">{newsletter("Ti avvisiamo quando escono.", "Una sola email, <span data-nome-foglio>quando i fogli sono disponibili</span>.", "Avvisami", "Fatto! Ti scriviamo quando esce.", attesa="linea-adesivi")}</div>
<script type="application/json" id="dati-adesivi">{dati}</script>
<script src="/assets/js/adesivi.js?v={ver("assets/js/adesivi.js")}" defer></script>'''
