# Scheda di "Vostro Onore, è stata lei" con il primo processo giocabile. Eseguito da build.py dopo pagine.py.
# Quando il libro è su Amazon: link in site/assets/js/config.js (amazon → vostro-onore) e SU_AMAZON_VO = True qui sotto.
SU_AMAZON_VO = False
O_URL = URLS["vostro-onore"]

# (chi scrive, testo): "io" = l'imputata. Testi del fascicolo 01 del libro.
O_CHAT = [("", "Dove sei?"), ("io", "sto arrivando!!"), ("", "Cos’è questo rumore?"), ("io", "piove")]
O_AGGRAVANTI = [("Eravamo già al dolce", 3), ("Ha dato la colpa al traffico", 1), ("È arrivata con un caffè in mano", 3), ("Ha chiesto “avete già ordinato?”", 1)]
O_ATTENUANTI = [("Ha portato qualcosa per tutte", -3), ("Era vestita benissimo", -1)]
O_ACCUSA = ["Arrivando da dove: dal bagno o dal letto?", "Quante volte ti sei cambiata?", "Perché dai la colpa al parcheggio, se sei venuta a piedi?"]
O_DIFESA = ["Arrivando è uno stato d’animo.", "Mi dite sempre l’orario finto, quindi ero in anticipo.", "Se arrivo puntuale vi preoccupate."]
# alcune delle 40 pene del libro, con il loro numero vero
O_PENE = [(2, "Per tutta la sera ti alzi tu. Anche per l’acqua."), (12, "Per mezz’ora parli di te solo in terza persona."), (15, "Imiti la giudice finché non ride."),
          (23, "Per un’ora chiami tutte “Vostro Onore”."), (29, "Reciti il menù di una pizzeria come una dichiarazione d’amore."), (40, "Grazia della giudice. Sei libera, ma non ti montare la testa.")]
O_FAQ = [("In quante si gioca?", "Da tre in su: una giudica, una accusa e una si difende. Se siete di più si aggiungono la difesa, la parte lesa e le testimoni."),
         ("Quanto dura un processo?", "Circa un quarto d’ora. Ne potete fare uno prima di cena o tenere aperto il tribunale tutta la sera."),
         ("Bisogna preparare qualcosa?", "No. Domande, scuse, punteggi e pene sono già scritti: serve solo una penna. In fondo ci sono sette fascicoli vuoti, per i fatti che conoscete solo voi."),
         ("E se qualcuna se la prende?", "Si processano solo le piccole cose, come una felpa mai tornata a casa. È anche l’unica regola seria del libro: se l’imputata non si diverte, il processo è finito e si mangia."),
         ("È adatto come regalo?", "Sì, per un compleanno, un addio al nubilato o un weekend insieme. Su Amazon puoi spedirlo direttamente a chi lo riceve.")]
O_PAGINE = [("pagine-nonhofame", "Fascicolo 11, Non ho fame: il fatto, la prova, le domande dell’accusa e le scuse della difesa. A destra il verbale con i punti", "A sinistra il fatto e la prova, a destra il verbale con i punti."),
            ("pagine-ex", "Fascicolo 21, Ha riscritto all’ex: la chat che prova tutto e il verbale", "Quattro parti: telefono, tavola, cuore e convivenza."),
            ("pagine-pene", "Le pene del libro, numerate da 1 a 20", "Quaranta pene numerate. L’imputata dice un numero, la giudice legge.")]
o_chat = "".join(f'<p class="v47-m {c}">{t}</p>' for c, t in O_CHAT)
def o_voci(voci): return "".join(f'<label class="vo-voce"><input type="checkbox" data-punti="{p}"><span>{t}</span><b>{"+" if p > 0 else "−"}{abs(p)}</b></label>' for t, p in voci)
o_lista = lambda voci: "<ol>" + "".join(f"<li>{x}</li>" for x in voci) + "</ol>"
o_num = "".join(f'<button type="button" class="vo-num" data-pena="{t}" aria-pressed="false">{n}</button>' for n, t in O_PENE)
o_pag = "".join(f'<figure><img src="/assets/img/vostro-onore/{f}.webp" alt="{a}" width="1200" height="900" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, a, c in O_PAGINE)
o_specs = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in VO["specs"])
o_faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in O_FAQ)

vo = f'''<section class="wrap product-intro">
<p class="crumb"><a href="/">Home</a> / <a href="/linee/giochi/">Giochi</a> / {VO["name"]}</p>
<div class="pdp" data-view-content="vostro-onore" data-price="{VO["price"]}">
<div class="product-cover"><img src="/assets/img/{VO["cover"]}" alt="Copertina di Vostro Onore, è stata lei: un fascicolo rosa con la foto di una felpa, l’elenco delle accuse e il timbro “colpevole”" width="1020" height="1530" fetchpriority="high"></div>
<div class="buy">
<p class="lab">Lumen Giochi · Libro gioco</p>
<h1 class="h h-l">{VO_NOME}</h1>
<p class="lead">{VO["subtitle"]}. Finalmente c’è un tribunale per la felpa mai restituita.</p>
<ul class="product-points"><li>40 processi già pronti, con prove, domande e scuse</li><li>Da tre amiche in su, un quarto d’ora a processo</li><li>40 pene numerate: l’imputata sceglie il numero, non la pena</li></ul>
<div class="price">{eur(VO["price"])} <span>IVA inclusa</span></div>
<div class="purchase" id="acquista">
{add_btn("vostro-onore", "btn btn-blu", "Acquista · " + eur(VO["price"]), "#prova", "Su Amazon a breve")}
<a class="btn btn-line" href="#prova">Prova un processo</a>
<p class="fine" style="margin:0">Stampato su richiesta e spedito da Amazon.</p>
</div>
</div>
</div>
</section>
<section class="vo-prova" id="prova" aria-labelledby="t-prova"><div class="wrap">
<div class="v47-testa"><h2 class="h h-l" id="t-prova">Oggi la giudice sei tu.</h2>
<p class="lead">Pensa all’amica che arriva sempre in ritardo. Leggi il fatto, segna nel verbale solo quello che ha fatto davvero e guarda se se la cava.</p></div>
<div class="v47-gioco">
<div class="vo-fasc"><p class="vo-tab">Fascicolo 01</p>
<div class="vo-corpo"><h3 class="h h-m">“Sto arrivando”</h3>
<p>Alle 20:30 l’imputata scriveva “sto arrivando”. Nello stesso minuto, in un vocale, si sentiva benissimo l’acqua della doccia.</p>
<div class="vo-chat">{o_chat}</div>
<div class="vo-due"><div><h4>Accusa</h4>{o_lista(O_ACCUSA)}</div><div><h4>Difesa</h4>{o_lista(O_DIFESA)}</div></div></div></div>
<div class="vo-verb">
<h3 class="h h-m">Verbale</h3>
<fieldset><legend>Aggravanti</legend>{o_voci(O_AGGRAVANTI)}</fieldset>
<fieldset><legend>Attenuanti</legend>{o_voci(O_ATTENUANTI)}</fieldset>
<p class="vo-tot"><span>Totale</span><output id="vo-tot">0</output></p>
<button type="button" class="btn btn-ink" id="vo-sentenza">Leggi la sentenza</button>
<div class="vo-esito" id="vo-esito" role="status" aria-live="polite"></div>
<div class="vo-pene" id="vo-pene" hidden><p id="vo-istr">Fai dire un numero all’imputata.</p><div role="group" aria-labelledby="vo-istr">{o_num}</div><p class="vo-pena" role="status" aria-live="polite"></p></div>
<noscript><p>Somma i punti: con 0 o meno è assolta, da 1 a 5 le tocca una pena, da 6 in su due.</p></noscript>
</div>
</div>
</div></section>
<section class="wrap v47-dentro" aria-labelledby="t-dentro">
<h2 class="h h-l" id="t-dentro">Altri 39 casi in calendario.</h2>
<div class="v47-pagine">{o_pag}</div>
<div class="details-grid">
<table class="specs"><tbody>{o_specs}</tbody></table>
<div><p class="lead" style="margin-top:0">{VO["desc"]}</p>{o_faq}</div>
</div>
</section>
<section class="wrap" style="padding-top:0"><a class="feature v47-feature" href="{URLS["visualizzato-2347"]}"><img src="/assets/img/{VIS["cover"]}" alt="Copertina di Visualizzato alle 23:47" width="1020" height="1530" loading="lazy"><div class="stack"><h2 class="h h-m">E se il colpevole è lui?</h2><p class="lead">Visualizzato alle 23:47: 50 enigmi d’amore moderno, tra chat, scontrini e orari che non tornano.</p><span class="go">Prova il primo caso →</span></div></a></section>
<script src="/assets/js/processo.js?v={ver("assets/js/processo.js")}" defer></script>
''' + newsletter("Il prossimo gioco, prima di tutti.", "Ti scriviamo solo quando esce qualcosa di nuovo.")
o_ld = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": VO["name"], "brand": {"@type": "Brand", "name": "Lumen"},
    "image": f"{DOMAIN}/assets/img/{VO['cover']}", "description": VO["desc"],
    "offers": {"@type": "Offer", "price": f"{VO['price']:.2f}", "priceCurrency": "EUR", "url": f"{DOMAIN}{O_URL}",
               "availability": "https://schema.org/InStock" if SU_AMAZON_VO else "https://schema.org/PreOrder"}}, ensure_ascii=False)
pages.append(page(O_URL, "Vostro Onore, è stata lei · libro gioco tra amiche | Lumen",
                  "Il libro gioco per mettere sotto processo le amiche: 40 processi con prove, accuse, scuse e pene. Prova un processo gratis. 128 pagine, 12,99 €.",
                  vo, "prodotto", "vostro-onore/og.jpg", f'<script type="application/ld+json">{o_ld}</script>\n'))
