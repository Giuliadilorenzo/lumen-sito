# Scheda di "Visualizzato alle 23:47" con il primo caso giocabile. Eseguito da build.py dopo pagine.py.
# Quando il libro è su Amazon: link in site/assets/js/config.js (amazon → visualizzato-2347) e SU_AMAZON_VIS = True qui sotto.
SU_AMAZON_VIS = False
V_URL = URLS["visualizzato-2347"]

# (chi scrive, testo, ora); None = Marta
V_CHAT = [(None, "Stanotte uno di voi quattro era sulle mie foto del 2019. Parlate.", "09:02"), ("Pietro", "Buongiorno anche a te", "09:04"),
          ("Tommaso", "2019? Quanto bisogna scorrere per arrivarci?", "09:05"), (None, "Appunto.", "09:05"), ("Ilaria", "Che cosa triste, dai", "09:11"),
          (None, "Ilaria, scusa, noi ci conosciamo?", "09:12"), ("Davide", "Posso uscire dal gruppo?", "09:13"), (None, "No.", "09:13")]
# nome, chi è, dichiarazione, risposta quando lo scegli, colpevole
V_SOSPETTI = [
    ("Davide", "l’ex di Marta", "Non sono stato io. E nemmeno Pietro, lui le foto non le guarda, le mette e basta.",
     "Non torna. Se fosse Davide mentirebbero in due: lui e Tommaso, che lo difende. Riprova.", False),
    ("Ilaria", "aggiunta al gruppo ieri", "È stato un uomo. Una donna sa come non farsi scoprire.",
     "È stata Ilaria. L’unica frase falsa è la sua, le altre tre tornano. Nella foto, accanto a Marta, c’è Davide. E Ilaria è la sua nuova fidanzata: voleva solo vedere com’era con i capelli lunghi.", True),
    ("Pietro", "il collega", "O è stato Davide o è stata Ilaria. Quei due hanno sempre il telefono in mano.",
     "Non torna. Se fosse Pietro mentirebbero in due: lui e Davide, che lo scagiona. Riprova.", False),
    ("Tommaso", "quello della palestra", "Non è stato Davide. Eravamo in montagna, nella stessa casa, e lo sentivo russare dal corridoio.",
     "Non torna. Chi ha messo il like mente, ma se fosse Tommaso la sua frase sarebbe vera. Riprova.", False)]
v_chat = "".join(f'<p class="v47-m{"" if chi else " io"}">{f"<b>{chi}</b>" if chi else ""}{t} <small>{o}</small></p>' for chi, t, o in V_CHAT)
v_sosp = "".join(f'<button type="button" class="v47-s" aria-pressed="false" data-esito="{r}"{" data-si" if si else ""}><b>{n}</b> <small>{chi}</small><span>“{d}”</span></button>'
                 for n, chi, d, r, si in V_SOSPETTI)
V_FAQ = [("Servono conoscenze di matematica?", "No. Basta leggere con attenzione e andare per esclusione. Solo pochi casi chiedono una somma o una moltiplicazione."),
         ("Da dove comincio?", "Dal primo livello: i casi diventano più difficili andando avanti. In fondo a ognuno c’è un aiutino capovolto e all’inizio del libro ti spieghiamo come si usa la griglia."),
         ("Si può giocare in compagnia?", "Sì. Ogni caso sta su due pagine, quindi si legge ad alta voce e si discute su chi mente."),
         ("È adatto come regalo?", "Sì, per adulti e ragazzi grandi. Su Amazon puoi spedirlo direttamente a chi lo riceve.")]
V_PAGINE = [("pagine-nonna", "Caso 08, È morta la nonna: la chat a sinistra, gli indizi e la griglia a destra", "Le griglie, per non tenere tutto a mente."),
            ("pagine-codice", "Caso 39, Tre passi avanti: un messaggio cifrato e l’alfabeto per decifrarlo", "I messaggi in codice."),
            ("pagine-tavolo", "Caso 45, Tavolo nove: sei persone intorno a un tavolo di nozze", "I tavoli di nozze, dove succede sempre qualcosa.")]
v_pag = "".join(f'<figure><img src="/assets/img/visualizzato/{f}.webp" alt="{a}" width="1200" height="900" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, a, c in V_PAGINE)
v_specs = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in VIS["specs"])
v_faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in V_FAQ)
def v_compra(cls="btn btn-blu"): return add_btn("visualizzato-2347", cls, "Acquista · " + eur(VIS["price"]), "#prova", "Su Amazon a breve")

vis = f'''<section class="wrap product-intro">
<p class="crumb"><a href="/">Home</a> / <a href="/linee/giochi/">Giochi</a> / {VIS["name"]}</p>
<div class="pdp" data-view-content="visualizzato-2347" data-price="{VIS["price"]}">
<div class="product-cover"><img src="/assets/img/{VIS["cover"]}" alt="Copertina di Visualizzato alle 23:47: l’orario in blu con due occhi al posto dei due punti, una chat censurata e una griglia di indizi" width="1020" height="1530" fetchpriority="high"></div>
<div class="buy">
<p class="lab">Lumen Giochi · Libro di enigmi</p>
<h1 class="h h-l">{VIS["name"]}</h1>
<p class="lead">{VIS["subtitle"]}. Ha visualizzato, non ha risposto: tu prendi una matita.</p>
<ul class="product-points"><li>Chat, scontrini, orari e bugie da smontare</li><li>Tre livelli, da “prima di dormire” a “chiama i rinforzi”</li><li>Una sola soluzione per ogni caso, spiegata in fondo</li></ul>
<div class="price">{eur(VIS["price"])} <span>IVA inclusa</span></div>
<div class="purchase" id="acquista">
{v_compra()}
<a class="btn btn-line" href="#prova">Prova il primo caso</a>
<p class="fine" style="margin:0">Stampato su richiesta e spedito da Amazon.</p>
</div>
</div>
</div>
</section>
<section class="v47-prova" id="prova" aria-labelledby="t-prova"><div class="wrap">
<div class="v47-testa"><h2 class="h h-l" id="t-prova">Chi era sulle foto di Marta?</h2>
<p class="lead">Ore 02:14. A qualcuno piace una sua foto dell’agosto 2019. Un secondo dopo la notifica non c’è più. Marta fa quello che farebbe chiunque: apre una chat di gruppo.</p></div>
<div class="v47-gioco">
<div class="v47-chat"><p class="v47-tit"><b>Allora, chi è stato</b><small>Marta, Davide, Ilaria, Pietro, Tommaso</small></p>{v_chat}</div>
<div class="v47-indizi">
<p class="v47-regola">Chi ha messo il like mente. Gli altri tre dicono la verità.</p>
<p class="v47-istr" id="v47-istr">Tocca chi secondo te è stato.</p>
<div class="v47-lista" role="group" aria-labelledby="v47-istr">{v_sosp}</div>
<div class="v47-esito" role="status" aria-live="polite"></div>
<noscript><p>La soluzione è nel libro, alla fine. Arriva alle 23:47.</p></noscript>
</div>
</div>
</div></section>
<section class="wrap v47-dentro" aria-labelledby="t-dentro">
<h2 class="h h-l" id="t-dentro">Altri 49 così, ma diversi.</h2>
<div class="v47-pagine">{v_pag}</div>
<div class="details-grid">
<table class="specs"><tbody>{v_specs}</tbody></table>
<div><p class="lead" style="margin-top:0">{VIS["desc"]}</p>{v_faq}</div>
</div>
</section>
<section class="wrap" style="padding-top:0"><a class="feature" href="{URLS["caso-chiuso"]}"><img src="/assets/img/{CC["cover"]}" alt="Copertina di Caso Chiuso" loading="lazy"><div class="stack"><h2 class="h h-m">Preferisci i delitti?</h2><p class="lead">Caso Chiuso: 200 enigmi gialli e un caso finale a Villa Ferri.</p><span class="go">Scopri Caso Chiuso →</span></div></a></section>
<script src="/assets/js/enigma.js?v={ver("assets/js/enigma.js")}" defer></script>
''' + newsletter("Il prossimo caso, prima di tutti.", "Ti scriviamo solo quando esce qualcosa di nuovo.")
v_ld = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": VIS["name"], "brand": {"@type": "Brand", "name": "Lumen"},
    "image": f"{DOMAIN}/assets/img/{VIS['cover']}", "description": VIS["desc"],
    "offers": {"@type": "Offer", "price": f"{VIS['price']:.2f}", "priceCurrency": "EUR", "url": f"{DOMAIN}{V_URL}",
               "availability": "https://schema.org/InStock" if SU_AMAZON_VIS else "https://schema.org/PreOrder"}}, ensure_ascii=False)
pages.append(page(V_URL, "Visualizzato alle 23:47 · 50 enigmi d’amore moderno | Lumen",
                  "50 enigmi d’amore moderno da risolvere con la logica: chat, scontrini, orari e bugie. Prova il primo caso gratis. 128 pagine, 12,99 €.",
                  vis, "prodotto", "visualizzato/og.jpg", f'<script type="application/ld+json">{v_ld}</script>\n'))
