# Scheda di "Come da mia ultima mail" con il caso 08 giocabile. Eseguito da build.py dopo pagine.py.
# Quando il libro è su Amazon: link in site/assets/js/config.js (amazon → ultima-mail) e SU_AMAZON_UM = True qui sotto.
SU_AMAZON_UM = False
M_URL = URLS["ultima-mail"]

# (chi risponde, testo, ora). Testi del caso 08 del libro.
M_RISPOSTE = [("Elio", "Condoglianze.", "11:07"), ("Ines", "Si può incollare?", "11:08"), ("Gino", "Undici pezzi, io lascerei perdere.", "11:09"), ("Franca", "Gino, chi ha detto undici?", "11:10")]
# nome, reparto, dichiarazione, risposta quando lo scegli, colpevole
M_SOSPETTI = [
    ("Elio", "logistica", "È stata Franca. Aveva le mani bagnate.",
     "Non torna. Se fosse Elio direbbero il vero in due: Gino e Ines. Riprova.", False),
    ("Franca", "comunicazione", "È stata Ines, l’ho vista correre.",
     "Non torna. Se fosse Franca direbbero il vero in tre: Elio, Gino e Ines. Riprova.", False),
    ("Gino", "contabilità", "Io non l’ho nemmeno sfiorata.",
     "È stato Gino. L’unica frase vera è quella di Ines. E poi il capo non aveva mai scritto quanti fossero i pezzi. La tazza nuova dice “Capo”.", True),
    ("Ines", "qualità", "Non correvo. E non sono stata io.",
     "Non torna. Se fosse Ines direbbero il vero in due: Franca e Gino. Riprova.", False)]
m_risp = "".join(f'<p class="um-r"><b>{chi}</b><small>{o}</small><span>{t}</span></p>' for chi, t, o in M_RISPOSTE)
m_sosp = "".join(f'<button type="button" class="v47-s" aria-pressed="false" data-esito="{r}"{" data-si" if si else ""}><b>{n}</b> <small>{chi}</small><span>“{d}”</span></button>'
                 for n, chi, d, r, si in M_SOSPETTI)
M_FAQ = [("Ci sono delitti?", "Nemmeno uno. Solo piccoli misteri quotidiani: pranzi spariti, termostati a 16 gradi, riunioni che potevano essere una mail."),
         ("Servono conoscenze di matematica?", "No. Basta leggere con attenzione e andare per esclusione. Solo pochi casi chiedono di sommare minuti, chilometri o cifre."),
         ("Da dove comincio?", "Dal primo livello: i casi diventano più difficili andando avanti. In fondo a ognuno c’è un aiutino capovolto e all’inizio del libro ti spieghiamo come si usa la griglia."),
         ("È adatto come regalo per un collega?", "Sì, per un compleanno, una pensione o un nuovo lavoro. Persone e aziende sono inventate. Su Amazon puoi spedirlo direttamente a chi lo riceve.")]
M_PAGINE = [("pagine-riunioni", "Caso 18, Poteva essere una mail: la mail a sinistra, gli indizi e la griglia a destra", "Le griglie, per capire chi ha convocato l’allineamento sull’allineamento."),
            ("pagine-termostato", "Caso 19, Sedici gradi: la piantina dell’open space con otto scrivanie e il termostato", "Le piantine dell’open space."),
            ("pagine-foglio", "Caso 33, Il foglio di calcolo: un messaggio nascosto nelle celle", "I messaggi nascosti nei fogli di calcolo.")]
m_pag = "".join(f'<figure><img src="/assets/img/ultima-mail/{f}.webp" alt="{a}" width="1200" height="900" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, a, c in M_PAGINE)
m_specs = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in UM["specs"])
m_faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in M_FAQ)

um = f'''<section class="wrap product-intro">
<p class="crumb"><a href="/">Home</a> / <a href="/linee/giochi/">Giochi</a> / {UM["name"]}</p>
<div class="pdp" data-view-content="ultima-mail" data-price="{UM["price"]}">
<div class="product-cover"><img src="/assets/img/{UM["cover"]}" alt="Copertina di Come da mia ultima mail: una tazza rossa con due occhi che spuntano dal tè e una griglia di indizi sull’etichetta della bustina" width="1020" height="1530" fetchpriority="high"></div>
<div class="buy">
<p class="lab">Lumen Giochi · Libro di enigmi</p>
<h1 class="h h-l">{UM["name"]}</h1>
<p class="lead">{UM["subtitle"]}. Nemmeno un delitto, solo colleghi.</p>
<ul class="product-points"><li>Mail, call, note spese e bugie da smontare</li><li>Tre livelli, da “tra una mail e l’altra” a “blocca il calendario”</li><li>Una sola soluzione per ogni caso, spiegata in fondo</li></ul>
<div class="price">{eur(UM["price"])} <span>IVA inclusa</span></div>
<div class="purchase" id="acquista">
{add_btn("ultima-mail", "btn btn-blu", "Acquista · " + eur(UM["price"]), "#prova", "Su Amazon a breve")}
<a class="btn btn-line" href="#prova">Prova un caso</a>
<p class="fine" style="margin:0">Stampato su richiesta e spedito da Amazon.</p>
</div>
</div>
</div>
</section>
<section class="um-prova" id="prova" aria-labelledby="t-prova"><div class="wrap">
<div class="v47-testa"><h2 class="h h-l" id="t-prova">Chi ha rotto la tazza del capo?</h2>
<p class="lead">Sul fondo del lavandino ci sono dei pezzi di ceramica. Ricomposti, dicono “Miglior capo del mondo”. L’aveva comprata lui.</p></div>
<div class="v47-gioco">
<div class="um-mail">
<dl><div><dt>Da</dt><dd><b>Il capo</b><small>11:05</small></dd></div><div><dt>A</dt><dd>Tutti</dd></div><div><dt>Oggetto</dt><dd><b>La mia tazza</b></dd></div></dl>
<p class="um-testo">Ragazzi,<br>non sono arrabbiato. Era solo una tazza. Una tazza che mi ha accompagnato per nove anni.<br>Non sono arrabbiato. Vorrei solo sapere chi, quando e perché.</p>
<div class="um-risp">{m_risp}</div></div>
<div class="v47-indizi">
<p class="v47-regola">Solo una di queste frasi è vera. Le altre tre sono false.</p>
<p class="v47-istr" id="v47-istr">Tocca chi secondo te è stato.</p>
<div class="v47-lista" data-firma="venerdì, 17:59" role="group" aria-labelledby="v47-istr">{m_sosp}</div>
<div class="v47-esito" role="status" aria-live="polite"></div>
<noscript><p>La soluzione è nel libro, alla fine. Arriva di venerdì, alle 17:59.</p></noscript>
</div>
</div>
</div></section>
<section class="wrap v47-dentro" aria-labelledby="t-dentro">
<h2 class="h h-l" id="t-dentro">Altri 49 in posta in arrivo.</h2>
<div class="v47-pagine">{m_pag}</div>
<div class="details-grid">
<table class="specs"><tbody>{m_specs}</tbody></table>
<div><p class="lead" style="margin-top:0">{UM["desc"]}</p>{m_faq}</div>
</div>
</section>
<section class="wrap" style="padding-top:0"><a class="feature v47-feature" href="{URLS["visualizzato-2347"]}"><img src="/assets/img/{VIS["cover"]}" alt="Copertina di Visualizzato alle 23:47" width="1020" height="1530" loading="lazy"><div class="stack"><h2 class="h h-m">E dopo l’ufficio?</h2><p class="lead">Visualizzato alle 23:47: 50 enigmi d’amore moderno, tra chat, scontrini e orari che non tornano.</p><span class="go">Prova il primo caso →</span></div></a></section>
<script src="/assets/js/enigma.js?v={ver("assets/js/enigma.js")}" defer></script>
''' + newsletter("Il prossimo caso, prima di tutti.", "Ti scriviamo solo quando esce qualcosa di nuovo.")
m_ld = json.dumps({"@context": "https://schema.org", "@type": "Product", "name": UM["name"], "brand": {"@type": "Brand", "name": "Lumen"},
    "image": f"{DOMAIN}/assets/img/{UM['cover']}", "description": UM["desc"],
    "offers": {"@type": "Offer", "price": f"{UM['price']:.2f}", "priceCurrency": "EUR", "url": f"{DOMAIN}{M_URL}",
               "availability": "https://schema.org/InStock" if SU_AMAZON_UM else "https://schema.org/PreOrder"}}, ensure_ascii=False)
pages.append(page(M_URL, "Come da mia ultima mail · 50 enigmi in ufficio | Lumen",
                  "50 enigmi in ufficio da risolvere con la logica: mail, call, note spese e nemmeno un delitto. Prova un caso gratis. 128 pagine, 12,99 €.",
                  um, "prodotto", "ultima-mail/og.jpg", f'<script type="application/ld+json">{m_ld}</script>\n'))
