# Blog e Risorse gratuite di Lumen.
# Viene eseguito da build.py dopo pagine.py e usa le sue funzioni (page, spark, bollino, signup, newsletter, K, K_URL).
# Per aggiungere un articolo: aggiungi una voce a ARTICOLI (slug, titolo, descrizione, data, tempo, testo in HTML).
# Per aggiungere una risorsa: metti il file in site/risorse/file/, aggiungi una voce a RISORSE qui sotto
# e una voce con lo stesso id (e il numero della sua lista Brevo) in functions/api/newsletter.js.

RISORSE = [
    {
        "id": "un-mese-di-kakebo",
        "titolo": "Un mese di kakebo",
        "sottotitolo": "Il metodo giapponese dei conti di casa in 10 pagine A4 da stampare: inizio mese, 5 settimane, bilancio e le quattro domande.",
        "file": "/risorse/file/un-mese-di-kakebo-lumen.pdf",
        "img": "/assets/img/kakebo-pag-settimana.jpg",
        "colore": "#F7A8C8",
        "etichetta": "PDF · 10 pagine",
    },
]

ARTICOLI = [
    {
        "slug": "cos-e-il-kakebo",
        "titolo": "Cos’è il kakebo e perché funziona",
        "desc": "Il kakebo è il libro giapponese dei conti di casa: come nasce, come funziona e perché scrivere le spese a mano aiuta davvero a risparmiare.",
        "data": "2026-12-17", "data_it": "17 dicembre 2026", "min": 4,
        "img": "/assets/img/foto-kakebo-bar.jpg",
        "testo": """
<p>Il kakebo (家計簿, si legge “kakeibo”) è il <b>libro dei conti di casa</b> giapponese. Non è un’app e non è un foglio Excel: è un quaderno in cui, ogni sera, scrivi a mano quello che hai speso. Sembra poco. È proprio per questo che funziona.</p>
<h2>Da dove arriva</h2>
<p>Il primo kakebo è stato pubblicato in Giappone nel 1904 da Hani Motoko, considerata la prima giornalista donna del Paese. L’idea era semplice: dare alle famiglie uno strumento per tenere i conti di casa senza bisogno di essere esperte di finanza. Più di cento anni dopo, il metodo è rimasto quasi identico.</p>
<h2>Come funziona, in breve</h2>
<ul>
<li><b>A inizio mese</b> scrivi quanto entra, le spese fisse e quanto vuoi mettere da parte.</li>
<li><b>Ogni sera</b> annoti le spese della giornata e dai a ognuna una categoria: Necessità, Optional, Cultura o Extra.</li>
<li><b>Ogni settimana</b> fai i totali e scrivi una riga su com’è andata.</li>
<li><b>A fine mese</b> tiri le somme e rispondi a quattro domande: quanto avevo, quanto volevo risparmiare, quanto ho speso davvero, come posso migliorare.</li>
</ul>
<h2>Perché scriverlo a mano fa la differenza</h2>
<p>Le app registrano le spese al posto tuo. Il kakebo ti chiede di farlo tu, e quel piccolo attrito è il punto: quando scrivi “caffè e brioche, 3,20 €” per la quinta volta nella settimana, te ne accorgi. Non c’è nessun giudizio, solo consapevolezza.</p>
<p>Le domande di fine mese poi trasformano i numeri in decisioni. Non ti dicono di smettere di spendere, ti aiutano a spendere per le cose che contano per te.</p>
<h2>Quanto si risparmia?</h2>
<p>Dipende da quanto spendi oggi senza accorgertene. Il kakebo non fa magie: ti mostra dove vanno i soldi. Chi lo usa con costanza di solito scopre una o due voci “invisibili” (delivery, abbonamenti dimenticati, piccoli acquisti online) ed è lì che si recupera.</p>
<h2>Da dove iniziare</h2>
<p>Il modo migliore è provarlo per un mese. Puoi scaricare gratis <a href="/risorse/">Un mese di kakebo</a>, il nostro PDF da stampare, e se ti trovi bene passare al <a href="/kakebo-2027/">Kakebo 2027</a>, il quaderno completo per tutto l’anno.</p>
""",
    },
    {
        "slug": "come-compilare-il-kakebo",
        "titolo": "Come compilare il kakebo: la guida passo passo",
        "desc": "Come si compila il kakebo: cosa scrivere a inizio mese, ogni sera, ogni settimana e a fine mese, con un esempio pratico e gli errori da evitare.",
        "data": "2026-12-17", "data_it": "17 dicembre 2026", "min": 5,
        "img": "/assets/img/foto-caffe-scontrini.jpg",
        "testo": """
<p>Compilare il kakebo richiede due minuti al giorno e un quarto d’ora a inizio e fine mese. Ecco come fare, passo per passo, con un esempio.</p>
<h2>1. Inizio mese: i numeri di partenza</h2>
<p>Prima di scrivere qualsiasi spesa, metti nero su bianco tre cose:</p>
<ul>
<li><b>Entrate</b>: stipendio, lavori extra, rimborsi. Tutto quello che entra nel mese.</li>
<li><b>Spese fisse</b>: affitto o mutuo, bollette, abbonamenti, rate. Quelle che paghi comunque.</li>
<li><b>Obiettivo di risparmio</b>: quanto vuoi mettere da parte questo mese. Meglio una cifra piccola e realistica.</li>
</ul>
<p>La differenza tra entrate e (fisse + risparmio) è quello che hai davvero a disposizione per il resto del mese.</p>
<p><i>Esempio: entrate 1.800 €, fisse 900 €, risparmio 150 €. Disponibile per il mese: 750 €.</i></p>
<h2>2. Ogni sera: le spese del giorno</h2>
<p>Prendi gli scontrini (o apri l’app della banca) e scrivi ogni spesa con la sua cifra nella colonna giusta:</p>
<ul>
<li><b>N · Necessità</b>: spesa alimentare, farmacia, benzina, trasporti.</li>
<li><b>O · Optional</b>: ristoranti, aperitivi, shopping, sfizi.</li>
<li><b>C · Cultura</b>: libri, corsi, mostre, cinema.</li>
<li><b>E · Extra</b>: imprevisti, regali, riparazioni.</li>
</ul>
<p>Non serve la precisione al centesimo: conta l’abitudine. Se salti una sera, recupera il giorno dopo.</p>
<h2>3. Ogni domenica: il totale della settimana</h2>
<p>Somma ogni colonna e scrivi una riga su com’è andata. Poi un piccolo proposito per la settimana dopo, concreto: “porto il pranzo due giorni su cinque”, non “spendo meno”.</p>
<h2>4. Fine mese: il bilancio e le quattro domande</h2>
<p>Somma le quattro settimane, sottrai il totale dal disponibile e guarda il risultato. Poi rispondi alle domande che sono il cuore del metodo:</p>
<ol>
<li>Quanti soldi avevo a disposizione?</li>
<li>Quanto volevo risparmiare?</li>
<li>Quanto sto spendendo davvero?</li>
<li>Come posso migliorare?</li>
</ol>
<p>La quarta è la più importante: la risposta diventa il punto di partenza del mese dopo.</p>
<h2>Gli errori più comuni</h2>
<ul>
<li><b>Voler essere perfetti.</b> Un kakebo “sporco” compilato tutti i giorni vale più di uno impeccabile abbandonato a metà mese.</li>
<li><b>Obiettivi di risparmio troppo alti.</b> Meglio partire bassi e alzare il mese dopo.</li>
<li><b>Dimenticare i pagamenti digitali.</b> Abbonamenti e acquisti online sono le spese che sfuggono di più.</li>
</ul>
<p>Vuoi provarlo subito? Scarica gratis <a href="/risorse/">Un mese di kakebo</a> da stampare. Per tutto l’anno c’è il <a href="/kakebo-2027/">Kakebo 2027</a>.</p>
""",
    },
    {
        "slug": "categorie-kakebo",
        "titolo": "Le 4 categorie del kakebo, con esempi",
        "desc": "Necessità, Optional, Cultura ed Extra: cosa va in ogni categoria del kakebo, con esempi pratici e i casi dubbi risolti.",
        "data": "2026-12-17", "data_it": "17 dicembre 2026", "min": 4,
        "img": "/assets/img/foto-kakebo-aperto.jpg",
        "testo": """
<p>Il kakebo divide ogni spesa in quattro categorie. Sceglierle bene è quello che trasforma una lista di numeri in qualcosa che ti fa riflettere. Ecco cosa va dove.</p>
<h2><span class="cat-dot" style="--c:#2B4BF2;color:#FFF8F2">N</span> Necessità</h2>
<p>Le spese che servono per vivere: spesa alimentare, farmacia, carburante e trasporti, prodotti per la casa e l’igiene. Sono quelle che è difficile tagliare, ma si possono ottimizzare.</p>
<h2><span class="cat-dot" style="--c:#F7A8C8">O</span> Optional</h2>
<p>Quello che ti piace ma potresti fare a meno di comprare: ristoranti, aperitivi, delivery, vestiti non necessari, sfizi. Non sono spese “sbagliate”: sono quelle su cui hai più scelta.</p>
<h2><span class="cat-dot" style="--c:#D6F27E">C</span> Cultura</h2>
<p>Ciò che ti fa crescere: libri, corsi, mostre, concerti, cinema, abbonamenti a giornali o piattaforme. Nel kakebo hanno una colonna tutta loro per ricordarti che valgono un investimento.</p>
<h2><span class="cat-dot" style="--c:#FF7A45">E</span> Extra</h2>
<p>Le spese che non avevi previsto: un regalo, una riparazione, una multa, il veterinario. Se a fine mese questa colonna è sempre piena, conviene mettere da parte un piccolo fondo imprevisti.</p>
<h2>I casi dubbi</h2>
<ul>
<li><b>La spesa al supermercato con dentro anche gli snack:</b> dividila se ti va, altrimenti tutto in Necessità. L’importante è essere coerenti.</li>
<li><b>Netflix e Spotify:</b> vanno nelle spese fisse di inizio mese. Se li paghi a parte, Cultura.</li>
<li><b>La cena fuori per un compleanno:</b> Optional se è una tua scelta, Extra se è un evento che non avevi messo in conto.</li>
<li><b>Il caffè al bar ogni mattina:</b> Optional. È proprio lì che il kakebo ti fa aprire gli occhi.</li>
</ul>
<p class="tip">La regola d’oro: nel dubbio, scegli la categoria che ti fa più riflettere.</p>
<p>Trovi le quattro categorie già colorate nel PDF gratuito <a href="/risorse/">Un mese di kakebo</a> e nel <a href="/kakebo-2027/">Kakebo 2027</a>.</p>
""",
    },
]

# ---------------- pagina Risorse ----------------
# Sfondi per il telefono: download diretto, senza email (arrivano dalle storie IG, devono essere immediati).
# Per aggiungerne uno: JPG 2160x3840 in site/risorse/file/sfondi/, anteprima 360x640 in assets/img/sfondi/, voce qui sotto, rifai lo zip.
SFONDI = [
    ("01-lato-a-lato-b", "Lato A, le cose da fare. Lato B, le cose da vivere"),
    ("02-sola-andata", "biglietto di sola andata, valido per un giorno senza fretta"),
    ("03-zero-speso", "zero speso, fine mese ce l'ho fatta"),
    ("04-buone-notizie", "da aprire solo per buone notizie"),
    ("05-batteria-sociale", "batteria sociale 12%"),
    ("06-boh", "boh."),
]

def sfondi_card():
    # Le anteprime si vedono sempre; i link si attivano solo dopo l'email (main.js, data-unlock).
    tiles = "".join(f'''<a class="sf-tile" data-href="/risorse/file/sfondi/lumen-sfondo-{i}.jpg" aria-disabled="true">
<img src="/assets/img/sfondi/{i}.webp" alt="Sfondo per telefono: {t}" width="360" height="640" loading="lazy"><span>scarica</span></a>''' for i, t in SFONDI)
    return f'''<article class="res-card sf-card" id="sfondi">
<div class="stack" style="gap:12px">
<p class="lab" style="margin:0;color:var(--cobalto)">Sfondi per il telefono · {len(SFONDI)} immagini · gratis</p>
<h2 class="h h-m" style="margin:0">Gli adesivi, sul tuo telefono.</h2>
<p style="margin:0">Le frasi dei nostri fogli adesivi diventano sfondi per la schermata di blocco, in alta risoluzione (2160x3840).</p>
<div class="sf-lock is-locked" data-locked="sfondi">
<p class="sf-done"><b>Sbloccati ✦</b> Tocca uno sfondo per salvarlo. Dal telefono: tienilo premuto e scegli “Salva immagine”.</p>
<div class="sf-grid">{tiles}</div>
<div class="sf-unlock">
<p class="sf-how"><b>Come si sbloccano:</b> lasci la tua email e gli sfondi si sbloccano subito, qui. Niente attese, niente email da cercare: tocchi quello che ti piace e lo salvi.</p>
<form class="inline-form waitlist" data-form="newsletter" data-unlock="sfondi" data-ok="Sbloccati! Tocca uno sfondo per salvarlo. Dal telefono: tienilo premuto e scegli “Salva immagine”.">
<input type="hidden" name="fonte" value="risorsa-sfondi-telefono"><input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="sr" for="r-sfondi">La tua email</label>
<input id="r-sfondi" name="email" type="email" required placeholder="la-tua@email.it" autocomplete="email">
<button class="btn btn-blu" type="submit">Sblocca gli sfondi</button>
<p class="form-msg" role="status" style="width:100%"></p>
</form>
<p class="fine" style="margin:0">Lasciando l’email ti iscrivi anche alla newsletter di Lumen (<a href="/privacy/">privacy</a>). Ti cancelli con un clic.</p>
</div>
<p class="sf-zip" style="margin:0"><a class="btn btn-line" data-href="/risorse/file/sfondi/lumen-sfondi-gratis.zip">Scaricali tutti (zip)</a></p>
</div>
</div></article>'''

def risorsa_card(r):
    return f'''<article class="res-card">
<div class="res-img">{bollino(r["colore"], "", "bollino res-shape")}<img src="{r["img"]}" alt="Anteprima di {r["titolo"]}" loading="lazy"></div>
<div class="stack" style="gap:12px">
<p class="lab" style="margin:0;color:var(--cobalto)">{r["etichetta"]} · gratis</p>
<h2 class="h h-m" style="margin:0">{r["titolo"]}</h2>
<p style="margin:0">{r["sottotitolo"]}</p>
<form class="inline-form waitlist" data-form="newsletter" data-download="{r["file"]}" data-ok="Fatto! Il download parte subito. Ti mandiamo anche qualche consiglio per usarlo al meglio.">
<input type="hidden" name="fonte" value="risorsa-{r["id"]}"><input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="sr" for="r-{r["id"]}">La tua email</label>
<input id="r-{r["id"]}" name="email" type="email" required placeholder="la-tua@email.it" autocomplete="email">
<button class="btn btn-blu" type="submit">Scaricalo gratis</button>
<p class="form-msg" role="status" style="width:100%"></p>
</form>
<p class="fine" style="margin:0">Il PDF si scarica subito, qui. Lasciando l’email ti iscrivi anche alla newsletter di Lumen (<a href="/privacy/">privacy</a>). Ti cancelli con un clic.</p>
</div></article>'''

risorse_body = f'''<section class="wrap page-hero">
<p class="lab" style="color:var(--cobalto)">Risorse gratuite</p>
<h1 class="h h-xl">Da stampare<br>e da salvare,<br>gratis.</h1>
<p class="lead" style="max-width:640px">Pagine pronte da stampare per iniziare con il kakebo e sfondi per il telefono con le frasi dei nostri adesivi. Lasci l’email e le scarichi subito.</p>
</section>
<section class="wrap stack" style="padding-top:0;gap:28px">{sfondi_card()}{"".join(risorsa_card(r) for r in RISORSE)}
<div class="res-more"><p class="hand" style="font-size:28px;color:var(--cobalto);margin:0">altre in arrivo ✦</p><p style="margin:0">Planner settimanale, lista dei desideri, budget per il matrimonio. Iscriviti e te le mandiamo appena escono.</p></div>
</section>
<section class="wrap"><div class="row-head"><h2 class="h h-l">Dal blog.</h2><a class="jump-link" href="/blog/">Tutti gli articoli</a></div>
<div class="post-grid">{"".join(f'<a class="post-card" href="/blog/{a["slug"]}/"><img src="{a["img"]}" alt="" loading="lazy"><p class="lab">{a["min"]} min di lettura</p><h3 class="h h-s">{a["titolo"]}</h3></a>' for a in ARTICOLI)}</div></section>
'''
pages.append(page("/risorse/", "Risorse gratuite | Sfondi per il telefono e kakebo da stampare | Lumen",
                  "Scarica gratis gli sfondi per il telefono di Lumen e Un mese di kakebo: il metodo giapponese dei conti di casa in 10 pagine A4 da stampare.",
                  risorse_body, "risorse"))

# ---------------- Blog ----------------
def post_card(a):
    return f'''<a class="post-card" href="/blog/{a["slug"]}/"><img src="{a["img"]}" alt="" loading="lazy">
<p class="lab">{a["data_it"]} · {a["min"]} min</p><h2 class="h h-s">{a["titolo"]}</h2><p>{a["desc"]}</p><span class="go">Leggi</span></a>'''

blog_body = f'''<section class="wrap page-hero">
<p class="lab" style="color:var(--cobalto)">Il blog di Lumen</p>
<h1 class="h h-xl">Conti di casa,<br>carta e buone abitudini.</h1>
<p class="lead" style="max-width:640px">Guide pratiche sul kakebo, sul risparmio senza ansia e su come usare agende e quaderni per davvero.</p>
</section>
<section class="wrap" style="padding-top:0"><div class="post-grid">{"".join(post_card(a) for a in ARTICOLI)}</div></section>
<section class="wrap"><div class="res-cta"><div class="stack" style="gap:10px"><p class="lab" style="margin:0;color:var(--lime)">Gratis</p><h2 class="h h-l" style="margin:0">Prova il kakebo per un mese.</h2><p style="margin:0">10 pagine A4 da stampare, con le quattro categorie già colorate.</p></div><a class="btn btn-lime" href="/risorse/">Scarica il PDF</a></div></section>
{newsletter("Un consiglio al mese, niente spam.", "Ti scriviamo quando esce un articolo nuovo, una risorsa da stampare o un prodotto Lumen.")}
'''
pages.append(page("/blog/", "Blog Lumen | Kakebo, risparmio e conti di casa",
                  "Guide pratiche sul kakebo e sul risparmio: cos’è il kakebo, come si compila, le quattro categorie e come tenere i conti di casa su carta.",
                  blog_body, "blog"))

import json as _json
for a in ARTICOLI:
    url = f"/blog/{a['slug']}/"
    schema = _json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": a["titolo"], "description": a["desc"],
                          "datePublished": a["data"], "dateModified": a["data"], "image": DOMAIN + a["img"],
                          "author": {"@type": "Organization", "name": "Lumen"}, "publisher": {"@type": "Organization", "name": "Lumen"},
                          "mainEntityOfPage": DOMAIN + url}, ensure_ascii=False)
    altri = [x for x in ARTICOLI if x is not a]
    body = f'''<article class="wrap article">
<p class="crumbs"><a href="/blog/">Blog</a> / {a["titolo"]}</p>
<p class="lab" style="color:var(--cobalto)">{a["data_it"]} · {a["min"]} min di lettura</p>
<h1 class="h h-xl" style="max-width:900px">{a["titolo"]}</h1>
<img class="article-img" src="{a["img"]}" alt="" width="1100" height="700">
<div class="prose article-body">{a["testo"]}</div>
<aside class="res-cta" style="margin-top:48px"><div class="stack" style="gap:10px"><p class="lab" style="margin:0;color:var(--lime)">Risorsa gratuita</p><h2 class="h h-l" style="margin:0">Un mese di kakebo.</h2><p style="margin:0">Il PDF da stampare per provare il metodo, gratis.</p></div><a class="btn btn-lime" href="/risorse/">Scaricalo</a></aside>
</article>
<section class="wrap"><h2 class="h h-l" style="margin-bottom:20px">Leggi anche.</h2><div class="post-grid">{"".join(post_card(x) for x in altri)}</div></section>
'''
    pages.append(page(url, f"{a['titolo']} | Blog Lumen", a["desc"], body, "articolo",
                      extra=f'<script type="application/ld+json">{schema}</script>'))
