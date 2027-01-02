# Sito Marketing, firmato Giulia Di Lorenzo: separato, su www.dilorenzogiulia.com.
# Le pagine vengono scritte in site/studio/; functions/_middleware.js serve quella cartella
# quando la visita arriva da www.dilorenzogiulia.com (stesso progetto Cloudflare, stessi moduli).
STUDIO_DOMAIN = "https://www.dilorenzogiulia.com"

import unicodedata as _ud
STUDIO_PAGES = []
# Da cambiare (con una pubblicazione a parte, senza toccare style.css) se dopo un aggiornamento la cache di Cloudflare
# ha salvato lo stile vecchio sotto la versione nuova: capita a chi apre il sito mentre la pubblicazione è in corso.
ST_CSS = "-b"
# Marchio del sito, separato da Lumen: unico rimando allo shop, scelto da Giulia, è la riga nel piè di pagina.
# Lo shop non rimanda mai a questo sito. Niente newsletter dello shop in queste pagine.
ST_NOME = "Giulia Di Lorenzo"
# Email pubblica del sito. Da cambiare insieme a STUDIO_EMAIL in functions/_lib/desk.js.
ST_EMAIL = "ciao@dilorenzogiulia.com"
ST_PIXEL = "1214083171310703"  # pixel Meta del solo sito Marketing; lo shop usa quello in config.js

ST_MENU = [("/servizi/", "Servizi"), ("/ottimizzazione-shopify/", "Negozi Shopify"), ("/casi-studio/", "Casi studio"), ("/articoli/", "Articoli")]

def studio_page(path, title, desc, body, extra="", tipo="website"):
    STUDIO_PAGES.append(path)
    voce = "/prodotti-digitali/" if path.startswith(("/creator-desk/", "/calcolatore/")) else "/articoli/" if path.startswith("/articoli/") else path
    menu = "".join(f'<a href="{u}"{" aria-current=page" if u == voce else ""}>{t}</a>' for u, t in ST_MENU)
    html = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{STUDIO_DOMAIN}{path}">
<meta property="og:type" content="{tipo}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta name="theme-color" content="#F3F1EF">
<link rel="icon" href="/assets/img/studio/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/HostGrotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v={ver("assets/css/style.css")}{ST_CSS}">
<link rel="stylesheet" href="/assets/css/giulia.css?v={ver("assets/css/giulia.css")}">
{extra}</head>
<body data-page="studio" class="studio">
<header class="wrap top st-top">
<a class="logo st-logo" href="/" aria-label="{ST_NOME}, home"><span>{ST_NOME}</span></a>
<nav class="st-nav" aria-label="Menu principale">{menu}<a class="btn btn-ink" href="/#contatto">Scrivimi</a>
<details class="st-menu"><summary>Menu</summary><div onclick="this.parentNode.open=false">{menu}</div></details></nav>
</header>
<main id="contenuto">
{body}
</main>
<footer class="foot">
<div class="wrap cols">
<div class="stack" style="gap:12px"><a class="logo logo-foot st-logo" href="/" aria-label="{ST_NOME}, home"><span>{ST_NOME}</span></a><p style="margin:0">Performance marketing per chi vende online.</p><p class="ft-shop">Il mio shop di agende e libri: <a href="https://ehilumen.com/" target="_blank" rel="noopener">Lumen</a></p></div>
<div><h4>Servizi</h4><ul><li><a href="/consulenza/">Consulenza di un’ora</a></li><li><a href="/servizi/#campagne">Campagne pubblicitarie</a></li><li><a href="/servizi/#sito">Sito e conversione</a></li><li><a href="/ottimizzazione-shopify/">Ottimizzazione Shopify</a></li><li><a href="/servizi/#email">Email e automazioni</a></li><li><a href="/servizi/#numeri">Tracciamento e numeri</a></li></ul></div>
<div><h4>Pagine</h4><ul><li><a href="/casi-studio/">Casi studio</a></li><li><a href="/articoli/">Articoli</a></li><li><a href="/check-up/">Check-up gratuito</a></li><li><a href="{ST_CORSO["url"]}" target="_blank" rel="noopener">Corso per aprire un negozio</a></li><li><a href="/prodotti-digitali/">Prodotti digitali</a></li><li><a href="/#contatto">Contatti</a></li><li><a data-email href="#">Email</a></li></ul></div>
<div><h4>Aiuto</h4><ul><li><a href="/servizi/condizioni/">Condizioni dei servizi</a></li><li><a href="/creator-desk/condizioni/">Condizioni Creator Desk</a></li><li><a href="/privacy/">Privacy</a></li><li><a href="/cookie/">Cookie</a></li><li><a href="#" data-open-cookie>Preferenze cookie</a></li></ul></div>
</div>
<div class="wrap legal"><span>© {datetime.date.today().year} {ST_NOME} · <span data-piva>P.IVA 04611870983</span></span></div>
</footer>
<div class="cookie" role="dialog" aria-label="Preferenze cookie">
<p style="margin:0">Usiamo cookie tecnici per far funzionare il sito e, solo con il tuo consenso, cookie di statistica (Google Analytics) e di marketing (Meta) per capire come usi il sito e misurare le nostre campagne. <a href="/cookie/">Dettagli</a></p>
<div class="acts"><button class="btn btn-lime" data-consent="si" type="button">Accetta</button><button class="btn btn-line" style="color:#fff;border-color:#fff" data-consent="no" type="button">Solo necessari</button></div>
</div>
<script src="/assets/js/config.js?v={ver("assets/js/config.js")}"></script>
<script>LUMEN.email="{ST_EMAIL}";LUMEN.metaPixelId="{ST_PIXEL}";(function(t,f){{f=function(){{t.classList.toggle('giu',scrollY>24)}};addEventListener('scroll',f,{{passive:true}});f()}})(document.querySelector('.st-top'));
/* clic verso il corso su Veda: fbq e gtag esistono solo dopo il consenso */
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href*="/corsi/aprire-negozio-online"]');if(!a)return;var d=a.closest('footer')?'piè di pagina':'contenuto',t=a.href.indexOf('/m1-')>0?'prima lezione':'corso';if(window.gtag)gtag('event','clic_corso',{{link_url:a.href,link_text:t+', '+d}});if(window.fbq)fbq('trackCustom','ClicCorso',{{destinazione:t,punto:d}})}})</script>
<script src="/assets/js/main.js?v={ver("assets/js/main.js")}"></script>
</body>
</html>'''
    out = os.path.join(ROOT, "studio", path.strip("/"), "" if path.endswith(".html") else "index.html").rstrip("/")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)

st_lampada = '<img src="/assets/img/studio/lampada.jpg" alt="" width="1080" height="848" loading="lazy">'
st_faq = [("Ti occupi anche dei post sui social?", "No, sui social mi occupo di pubblicità e non della gestione quotidiana, cioè piano editoriale, post, commenti e messaggi. Se la segue già qualcuno, ci coordiniamo volentieri."),
          ("Lavori solo con e-commerce?", "Lavoro con chi vende online: negozi, ma anche corsi, consulenze, prenotazioni e prodotti digitali. Il percorso è lo stesso, cambia cosa c’è alla fine."),
          ("Quanto budget pubblicitario serve?", "Per avere dati utili da un primo test consiglio almeno 300-600 € al mese, che paghi direttamente alle piattaforme. Il mio compenso è separato e lo definiamo prima di partire."),
          ("Garantisci i risultati?", "Non posso garantirli, perché dipendono anche dal prodotto, dal prezzo e dal mercato. All’inizio scegliamo insieme quale numero seguire, e nei report trovi cosa sta funzionando e cosa no."),
          ("Posso chiederti solo una parte?", "Sì. Puoi partire dalle sole campagne, dalle email o da una landing. Se però mi sembra che il problema sia altrove, te lo dico prima di iniziare."),
          ("Quanto dura un incarico?", "Per le campagne propongo un primo periodo di 3 mesi, poi decidiamo insieme se continuare, cambiare budget o fermarci. Sito, landing e automazioni sono progetti a preventivo; per i negozi Shopify ci sono due formule a prezzo fisso.")]
st_form = '''<section class="mini-wrap" id="contatto"><div class="wrap" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:14px">Raccontami il tuo negozio</h2>
<p class="lead" style="margin:0 0 34px">Scrivi pure con parole tue, non servono numeri. Guardo il sito, gli annunci e il percorso d’acquisto e ti rispondo entro due giorni lavorativi con una prima analisi, gratuita.</p>
<form class="form" data-form="studio" data-ok="Grazie! La richiesta è arrivata: ti rispondo entro due giorni lavorativi." novalidate>
<input type="hidden" name="tipo" value="studio"><input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">Come ti chiami<input name="nome" required autocomplete="name"></label>
<label class="field">Email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Il tuo sito, se c’è già<input name="sito" placeholder="https:// oppure @nome"></label>
<label class="field">Cosa vendi online<select name="settore"><option>Prodotti, ho un e-commerce</option><option>Un servizio o consulenze</option><option>Corsi o prodotti digitali</option><option>Sto per aprire</option><option>Altro</option></select></label>
<label class="field">Su cosa vorresti una mano<select name="servizio"><option>Non lo so, guardiamolo insieme</option><option>Campagne pubblicitarie</option><option>Sito, scheda prodotto o carrello</option><option>Email e automazioni</option><option>Tracciamento e numeri</option></select></label>
<label class="field">Budget pubblicitario al mese<select name="budget"><option>Non lo so ancora</option><option>Meno di 300 €</option><option>300-600 €</option><option>600-1.500 €</option><option>Oltre 1.500 €</option><option>Non mi servono campagne</option></select></label>
<label class="field full">Racconta<textarea name="note" placeholder="Cosa vendi, a chi, cosa hai già provato e cosa vorresti migliorare"></textarea></label>
<label class="check full"><input type="checkbox" name="privacy" required><span>Ho letto la <a href="/privacy/">privacy policy</a> e acconsento a essere ricontattata/o.</span></label>
<label class="check full"><input type="checkbox" name="marketing" value="si"><span>Accetto di ricevere email da Giulia Di Lorenzo, anche commerciali (facoltativo).</span></label>
<div class="full" style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><button class="btn btn-ink" type="submit">Invia</button><p class="form-msg" role="status"></p></div>
</form>
</div></section>'''

# Casi studio: sempre in forma anonima (solo il settore), con periodo, fonte e limiti dei dati.
def st_cento(quota, testo):
    """Cento visite, un pallino ciascuna: pieni quelli con un prodotto nel carrello (l'ultimo può essere pieno in parte)."""
    p = "".join(f'<i style="--q:{round(max(0, min(1, quota - n)) * 100)}%"></i>' for n in range(100))
    return f'<div class="cs-cento" role="img" aria-label="{testo}">{p}</div>'
st_candeline = ('<svg class="cs-cand" viewBox="0 0 420 200" role="img" aria-label="105 candeline, una per ogni richiesta di prenotazione">'
    + "".join(f'<g transform="translate({n % 21 * 20 + 10} {n // 21 * 40 + 4})"><path class="cs-f" d="M0 0c4 5 5 7 5 9a5 5 0 0 1-10 0c0-2 1-4 5-9z"/><rect x="-3" y="16" width="6" height="17" rx="1.5"/></g>' for n in range(105))
    + '</svg>')
st_casi = f'''<section class="wrap pg-testa"><h1 class="h">Casi studio</h1>
<p class="lead">I nomi dei clienti restano riservati. Trovi il settore, cosa ho fatto, cosa è cambiato e quali sono i limiti di quei numeri.</p></section>
<section class="cs cs-pag"><div class="wrap">
<article class="cs-uno" id="ecommerce">
<div class="cs-t"><p class="cs-s">E-commerce · sito e percorso d’acquisto</p>
<h2>Le visite c’erano, ma i prodotti nel carrello erano pochi</h2></div>
<div class="cs-conf">
<figure>{st_cento(3, "Prima: 3 visite su 100 con un prodotto nel carrello")}<figcaption><b>3 su 100</b><span>Prima: visite con un prodotto nel carrello</span></figcaption></figure>
<figure class="cs-dopo">{st_cento(10.75, "Dopo: quasi 11 visite su 100 con un prodotto nel carrello")}<figcaption><b>quasi 11 su 100</b><span>Dopo, a parità di visite dagli annunci</span></figcaption></figure>
</div>
<div class="cs-giu">
<div><h3>Cosa ho fatto</h3><p>Ho coordinato il progetto e rivisto il sito. Le campagne non le gestivo io.</p></div>
<ul><li>Apertura della pagina più chiara</li><li>Pagina prodotto riorganizzata</li><li>Carrello laterale, che si apre senza lasciare la pagina</li><li>Meno ostacoli tra la scelta e il pagamento</li></ul>
<div><h3>Gli acquisti: da 11 a 25</h3><p class="cs-n">Dati Meta sulle visite dagli annunci: 1.460 tra agosto e settembre 2026, 1.423 dal 1° novembre al 27 dicembre. Nel secondo periodo sono cambiate anche campagne e offerte, quindi il merito non è tutto del sito.</p></div>
</div>
</article>

<div class="cs-due">
<article class="cs-festa" id="compleanni"><p class="cs-s">Parco giochi · campagne per i compleanni</p>
<h2>105 richieste per festeggiare un compleanno</h2>
{st_candeline}
<p>Circa 22 € di pubblicità per ognuna. Ho contato solo chi è arrivato alla pagina di ringraziamento, non chi ha solo cliccato.</p>
<p class="cs-n">Dati Meta, dal 4 agosto al 27 dicembre 2026. Non dicono quante richieste sono poi diventate feste.</p></article>
<article class="cs-corsi" id="formazione"><p class="cs-s">Formazione online · raccolta contatti</p>
<h2>Webinar e guide per farsi conoscere, prima di proporre un corso</h2>
<dl><div><dt>Iscrizioni al webinar</dt><dd>133</dd><dd class="cs-c">3,59 € l’una</dd></div><div><dt>Richieste delle guide gratuite</dt><dd>164</dd><dd class="cs-c">1,59 € l’una</dd></div></dl>
<p class="cs-n">Dati Meta, campagne del 2025. Misurano i contatti raccolti, non le vendite.</p></article>
</div>
<p class="cs-fine">Se una di queste situazioni somiglia alla tua, <a href="/#contatto">raccontamela</a> quando vuoi.</p>
</div></section>'''
# "Chi sono": compare nella home solo quando c'è la foto vera (site/assets/img/studio/giulia.jpg, verticale 4:5)
st_chi = '''<section class="chi" id="chi-sono">
<img src="/assets/img/studio/giulia.jpg" alt="Giulia" width="1080" height="1350" loading="lazy">
<div><h2 class="h h-l">Ciao, sono Giulia.</h2>
<p>Vendo online anche prodotti miei. Sito, schede, campagne ed email li gestisco io, quindi so com’è guardare una campagna che spende e non vende, e dover decidere se spegnerla o aspettare un giorno in più.</p>
<p>Con me parli direttamente, dalla prima analisi all’ultimo report. Se un’idea non mi convince te lo dico, e ti spiego perché.</p>
<a class="btn btn-line" href="#contatto">Scrivimi</a></div>
</section>''' if os.path.exists(os.path.join(ROOT, "assets", "img", "studio", "giulia.jpg")) else ""
# ---- Servizi acquistabili: i prezzi stanno in functions/_lib/servizi.js e si leggono da lì ----
def st_prezzo(sid):
    """Prezzo intero in euro, o None se Giulia non l'ha ancora deciso: in quel caso il pulsante resta spento."""
    riga = next(l for l in open(os.path.join(ROOT, "..", "functions", "_lib", "servizi.js"), encoding="utf-8") if f"id: '{sid}'" in l)
    m = _re.search(r"cent: (\d+)", riga)
    return int(m.group(1)) // 100 if m else None
st_pc = st_prezzo("consulenza")
st_pc_txt = f"{st_pc} €" if st_pc else "Prezzo da definire"
# Dove porta la scheda della consulenza.
ST_CONSULENZA = "/consulenza/"
# Corso di Giulia su Veda: la sezione titolo, prezzo e modulo gratuito vengono dalla pagina del corso (2/1/2027); se cambiano lì, aggiornarli qui.
ST_CORSO = {"url": "https://academy.veda.consulting/corsi/aprire-negozio-online", "titolo": "Aprire un negozio online, dai conti al lancio", "prezzo": "149 €",
    "lezione": "https://academy.veda.consulting/corsi/aprire-negozio-online/m1-01-dove-vendere"}  # prima lezione, leggibile senza account
ST_CORSO["testo"] = f'Il mio corso su Veda Academy, per chi sta pensando di vendere online: dove farlo, quanto resta di ogni ordine e come organizzare i primi 30 giorni. Costa {ST_CORSO["prezzo"]}, IVA inclusa, e <a href="{ST_CORSO["lezione"]}" target="_blank" rel="noopener">il primo modulo è gratuito</a>.'
st_corso = f'''<section class="co" id="corso"><div><h2 class="h">{ST_CORSO["titolo"]}</h2><p>{ST_CORSO["testo"]}</p></div>
<a class="btn btn-ink" href="{ST_CORSO["url"]}" target="_blank" rel="noopener">Vai al corso</a></section>'''
# Home breve: modulo con i soli campi che servono per rispondere, e le quattro domande più utili.
st_form_breve = _re.sub(r'<label class="field">(?:Cosa vendi online|Budget pubblicitario).*?</label>\n', "", st_form)
st_faq_home = [st_faq[n] for n in (0, 2, 3, 5)]
st_faq_home_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in st_faq_home)
st_home = f'''<section class="hb"><h1 class="h"><span>Campagne <i aria-hidden="true" style="background-image:url(/assets/img/studio/cursore.jpg)"></i></span> <span>sito <i aria-hidden="true" style="background-image:url(/assets/img/studio/borsa.jpg)"></i></span> <span>ed email <i aria-hidden="true" style="background-image:url(/assets/img/studio/busta.jpg)"></i></span> <span class="hb-u">per chi vende online</span></h1>
<div class="hb-g"><p>Performance marketing per e-commerce. Ogni progetto lo seguo io, dall’inizio alla fine.</p>
<a class="hb-c" href="{ST_CONSULENZA}"><span><b>Consulenza di un’ora</b>Per capire cosa ti serve e da dove partire</span><em>{st_pc_txt}</em><strong>Prenota</strong></a></div></section>

<section class="fr"><p>Sono Giulia. Aiuto chi vende online a far crescere il fatturato, con le campagne pubblicitarie e tutto quello che ci sta intorno.</p>
<p class="fr-2">Ho un background in economia e lo unisco al mio lavoro nella pubblicità, perché il ritorno sull’investimento è importante.</p></section>

<section class="bn" id="servizi" aria-label="Servizi">
<a class="bn-a" href="{ST_CONSULENZA}" style="background-image:url(/assets/img/studio/colonne.jpg)"><h2>Consulenza di un’ora</h2><div><p>Parliamo del tuo progetto, di cosa ti serve e da dove conviene partire. {st_pc_txt}.</p><span>Inizia da qui</span></div></a>
<a class="bn-b" href="/ottimizzazione-shopify/#formule"><img src="/assets/img/studio/borsa.jpg" alt="" loading="lazy"><h2>Negozio Shopify</h2><div><p>Home, pagina prodotto e carrello più chiari. Da 390 €.</p><span>Vedi le formule</span></div></a>
<a href="/servizi/#campagne" style="background-image:url(/assets/img/studio/cursore.jpg)"><h2>Campagne</h2><div><span>Scopri</span></div></a>
<a href="/servizi/#email" style="background-image:url(/assets/img/studio/busta.jpg)"><h2>Email</h2><div><span>Scopri</span></div></a>
</section>

<section class="co" id="check-up" style="background:#e9e5e2"><div><h2 class="h">Fai i conti del tuo negozio</h2><p>Quanto puoi spendere per un cliente, quanto deve rendere la pubblicità e da dove conviene partire. È gratuito e bastano un paio di minuti.</p></div>
<a class="btn btn-ink" href="/check-up/">Inizia il check-up</a></section>
{st_corso}
<section class="nm" id="casi"><div class="nm-t"><h2 class="h h-l">Alcuni lavori</h2><a class="btn btn-line" href="/casi-studio/">Leggi i casi studio</a></div>
<ul>
<li><a href="/casi-studio/#ecommerce"><span>E-commerce</span><b>da 3 a quasi 11</b><p>Visite su cento con un prodotto nel carrello, prima e dopo il lavoro sul sito. Nel frattempo sono cambiate anche campagne e offerte.</p></a></li>
<li><a href="/casi-studio/#compleanni"><span>Parco giochi</span><b>105</b><p>Richieste per un compleanno, a circa 22 € l’una.</p></a></li>
<li><a href="/casi-studio/#formazione"><span>Formazione online</span><b>133</b><p>Iscrizioni a un webinar, a 3,59 € l’una. Sono contatti, non vendite.</p></a></li>
</ul></section>
{st_chi}

{st_form_breve}

<section class="wrap st-faq" style="max-width:900px">
<h2 class="h h-l" style="margin-bottom:20px">Domande e risposte</h2>
{st_faq_home_html}
</section>'''
# Dati strutturati per Google: chi è lo Studio, cosa fa, domande frequenti.
st_org_ld = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService", "name": ST_NOME,
    "url": f"{STUDIO_DOMAIN}/", "logo": f"{STUDIO_DOMAIN}/assets/img/studio/favicon.svg",
    "description": "Performance marketing per e-commerce e per chi vende online un prodotto o un servizio: campagne pubblicitarie, sito e conversione, email e automazioni, tracciamento.",
    "areaServed": {"@type": "Country", "name": "Italia"}, "inLanguage": "it",
    "knowsAbout": ["Performance marketing", "E-commerce", "Conversion rate optimization", "Meta Ads", "Facebook Ads", "Instagram Ads", "Google Ads", "TikTok Ads", "Amazon Ads", "Pinterest Ads", "LinkedIn Ads", "Landing page", "Siti web", "Email marketing", "Marketing automation"]}, ensure_ascii=False)
st_faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in st_faq_home]}, ensure_ascii=False)
studio_page("/", "Giulia Di Lorenzo · Performance marketing per e-commerce",
            "Ads, sito, carrello, email e tracciamento: seguo il percorso di vendita del tuo e-commerce e ti aiuto a migliorarlo. Prima analisi gratuita.", st_home,
            f'<script type="application/ld+json">{st_org_ld}</script>\n<script type="application/ld+json">{st_faq_ld}</script>\n')

def st_acquista(sid, testo):
    """Casella delle condizioni e pulsante verso Stripe."""
    if not st_prezzo(sid):
        return '<div class="ac-f"><button class="btn btn-ink" type="button" disabled>Disponibile a breve</button></div>'
    return f'''<form class="ac-f" method="post" action="/api/acquista"><input type="hidden" name="servizio" value="{sid}">
<label class="check"><input type="checkbox" name="condizioni" value="si" required><span>Acquisto per la mia attività, anche se la sto avviando, e ho letto <a href="/servizi/condizioni/" target="_blank" rel="noopener">condizioni</a> e <a href="/privacy/" target="_blank" rel="noopener">privacy</a>.</span></label>
<button class="btn btn-ink" type="submit">{testo}</button></form>'''
ST_ACQ_CSS = f'<link rel="stylesheet" href="/assets/css/consulenza.css?v={ver("assets/css/consulenza.css")}">\n'
st_meta = -(-st_prezzo("shopify-tutto") // 2)

# ---- Servizi: ogni servizio ha il suo esempio di lavoro, dichiarato come inventato ----
st_servizi = f'''<section class="sz-top"><div class="wrap">
<h1 class="h">Servizi</h1>
<p class="lead">Se non sai quale servizio ti serve, puoi partire dalla situazione più simile alla tua.</p>
<ul>
<li><a href="#campagne"><b>Ho un buon prodotto, ma lo vedono in pochi</b><span>Campagne</span></a></li>
<li><a href="#sito"><b>Ricevo visite, ma pochi ordini</b><span>Sito</span></a></li>
<li><a href="#email"><b>Chi compra una volta di solito non torna</b><span>Email</span></a></li>
<li><a href="#numeri"><b>Non so da dove arrivano gli ordini</b><span>Numeri</span></a></li>
<li><a href="#corso"><b>Non ho ancora un negozio online</b><span>Corso</span></a></li>
</ul>
</div></section>

<section class="wrap li" id="acquista"><h2 class="h h-l">Da acquistare subito</h2>
<ul>
<li><a href="/consulenza/"><h3>Consulenza di un’ora</h3><p>Guardiamo insieme sito, annunci e numeri, e capiamo da dove partire.</p><b>{st_pc_txt if st_pc else "Da definire"}</b></a></li>
<li><a href="/ottimizzazione-shopify/#formule"><h3>Shopify, una pagina</h3><p>Una pagina riordinata e i testi di un prodotto. Una settimana.</p><b>{st_prezzo("shopify-una")} €</b></a></li>
<li><a href="/ottimizzazione-shopify/#formule"><h3>Shopify, percorso completo</h3><p>Home, pagina prodotto e carrello. Due o tre settimane.</p><b>{st_prezzo("shopify-tutto")} €</b></a></li>
<li id="corso"><a href="{ST_CORSO["url"]}" target="_blank" rel="noopener"><h3>Corso, aprire un negozio online</h3><p>Per chi parte da zero. Si compra e si segue su Veda Academy, il primo modulo è gratuito.</p><b>{ST_CORSO["prezzo"]}</b></a></li>
</ul>
<p class="li-n">Campagne, siti ed email cambiano molto da un’attività all’altra, quindi preparo un preventivo. Puoi partire dalla consulenza o <a href="#contatto">scrivermi</a>.</p></section>

<section class="wrap sz" id="campagne">
<div class="sz-t"><h2 class="h">Campagne pubblicitarie</h2>
<p>Gestisco campagne su Meta, Google, TikTok, Amazon, Pinterest e LinkedIn. Di solito non servono tutte: si comincia da una o due, quelle dove i tuoi clienti già cercano o si lasciano incuriosire.</p>
<p>Scrivo i messaggi, preparo le grafiche, scelgo i pubblici e metto a confronto più versioni. Poi sposto il budget su quelle che portano ordini e fermo le altre.</p></div>
<figure class="sz-tab"><table><caption>Tre annunci per la stessa lampada, dopo una settimana</caption>
<thead><tr><th scope="col">Cosa dice</th><th scope="col">Speso</th><th scope="col">Ordini</th><th scope="col">Costo per ordine</th><th scope="col">Cosa faccio</th></tr></thead>
<tbody><tr class="no"><th scope="row">«Una luce che non fa ufficio»</th><td>60 €</td><td>1</td><td>60 €</td><td>Spengo</td></tr>
<tr class="si"><th scope="row">«Alta 32 cm, sta anche sul comodino»</th><td>60 €</td><td>4</td><td>15 €</td><td>Alzo il budget</td></tr>
<tr><th scope="row">«Ordini oggi, arriva giovedì»</th><td>60 €</td><td>3</td><td>20 €</td><td>Aspetto altri dati</td></tr></tbody></table>
<figcaption>Esempio inventato, per far vedere il tipo di decisione.</figcaption></figure>
<dl class="sz-n"><div><dt>Come funziona</dt><dd>Un primo periodo di 3 mesi, poi decidiamo se continuare. Il budget consigliato è di almeno 300-600 € al mese, che paghi tu direttamente alle piattaforme. Il mio compenso è a parte.</dd></div>
<div><dt>Cosa ti chiedo</dt><dd>L’accesso agli account, che restano tuoi, e il margine sui prodotti principali.</dd></div>
<div><dt>Quando è meglio aspettare</dt><dd>Se chi arriva sul sito fa fatica a comprare. In quel caso conviene sistemare prima il sito, e portare altre visite dopo.</dd></div></dl>
</section>

<section class="sz-bianco" id="sito"><div class="wrap sz sz-inv">
<div class="sz-t"><h2 class="h">Sito, scheda prodotto e carrello</h2>
<p>Lavoro sulle pagine che contano di più per la vendita: apertura, scheda prodotto, landing, carrello e pagamento. A volte basta riordinare quello che c’è già, a volte conviene rifare una pagina.</p>
<p>Parto dal telefono, perché dagli annunci si arriva spesso da lì. Cambio poche cose per volta, così è più facile capire cosa ha funzionato.</p></div>
<figure class="sz-sch"><div class="sz-tel">{st_lampada}<div><b>Lampada Fungo</b><p class="n1">49,00 €, spedizione gratis da 55 €</p><p class="n2">Alta 32 cm, come una bottiglia d’acqua</p><p class="n3">Ordini oggi, arriva giovedì</p><em>Aggiungi al carrello</em></div></div>
<ol><li><b>Il costo della spedizione si legge subito</b>, prima di arrivare al pagamento.</li><li><b>Le misure si capiscono</b> anche senza prendere il metro.</li><li><b>C’è una data</b> al posto di «24-48 ore lavorative».</li></ol>
<figcaption>Esempio inventato di scheda prodotto rivista.</figcaption></figure>
<dl class="sz-n"><div><dt>Come funziona</dt><dd>È un progetto a preventivo, deciso dopo la prima analisi gratuita. Puoi chiedermi anche una sola pagina. Se il negozio è su Shopify, ci sono <a href="/ottimizzazione-shopify/">due formule a prezzo fisso</a>.</dd></div>
<div><dt>Cosa ti chiedo</dt><dd>L’accesso al sito e alle statistiche, le foto che hai e le domande che ti fanno più spesso i clienti.</dd></div>
<div><dt>Quando è meglio aspettare</dt><dd>Se le visite sono ancora poche: sarebbe difficile capire se le modifiche hanno cambiato qualcosa.</dd></div></dl>
<div class="sz-mis" id="misura"><div><h3>Nel sito è compresa anche la misura</h3><p>Quando il sito è online devi poter vedere se funziona. Per questo preparo anche la parte dei numeri, e te la lascio in ordine.</p></div>
<ul><li><b>Google Analytics, intestato a te</b><span>Lo creo o sistemo quello che hai. L’account resta tuo, anche se un domani lavori con qualcun altro.</span></li>
<li><b>Le azioni che contano</b><span>Oltre alle visite si vedono carrelli, ordini, moduli inviati e clic sui pulsanti principali. Se fai pubblicità collego anche il pixel.</span></li>
<li><b>Il consenso ai cookie</b><span>Statistiche e pixel partono solo quando chi visita il sito accetta.</span></li>
<li><b>Una prova prima della consegna</b><span>Faccio il percorso come un cliente, fino all’ordine o al modulo, e controllo che i dati arrivino.</span></li>
<li><b>Una guida di una pagina</b><span>I pochi numeri da guardare ogni mese, e dove si trovano.</span></li></ul></div>
</div></section>

<section class="wrap sz" id="email">
<div class="sz-t"><h2 class="h">Email e automazioni</h2>
<p>Preparo le email che partono da sole nei momenti che contano: quando qualcuno si iscrive, lascia il carrello a metà, riceve l’ordine o non compra da mesi. Posso seguire anche le newsletter di vendita: testi, grafica e invio.</p>
<p>Curo anche i moduli del sito, così resta un contatto anche di chi oggi non compra.</p></div>
<figure class="sz-mail"><ul>
<li><span>Dopo 2 ore</span><b>La lampada è ancora nel carrello</b><small>Un promemoria breve, senza sconto.</small></li>
<li><span>Il giorno dopo</span><b>Quanto è grande, davvero</b><small>Risponde al dubbio più frequente su quel prodotto.</small></li>
<li><span>Dopo 3 giorni</span><b>Se cambi idea, la rimandi indietro</b><small>Spiega il reso. Se compra prima, questa non parte.</small></li></ul>
<figcaption>Esempio inventato di sequenza per un carrello abbandonato.</figcaption></figure>
<dl class="sz-n"><div><dt>Come funziona</dt><dd>Le automazioni sono un progetto a preventivo. Le newsletter si possono aggiungere dopo.</dd></div>
<div><dt>Cosa ti chiedo</dt><dd>L’accesso allo strumento che usi per le email e l’elenco dei contatti che hanno dato il consenso.</dd></div>
<div><dt>Quando è meglio aspettare</dt><dd>Se hai ancora pochi contatti. Prima conviene trovare un buon motivo per farli iscrivere.</dd></div></dl>
</section>

<section class="sz-bianco" id="numeri"><div class="wrap sz sz-inv">
<div class="sz-t"><h2 class="h">Tracciamento e numeri</h2>
<p>Installo e controllo pixel, conversioni e statistiche. È una parte che si vede poco, ma serve per poterci fidare dei dati su cui prendiamo le decisioni.</p>
<p>Capita che più piattaforme si attribuiscano la stessa vendita. Per questo confronto i loro numeri con gli ordini del negozio, e ogni mese ti mando un report scritto in modo semplice.</p></div>
<figure class="sz-ord"><dl><div><dt>Meta dice</dt><dd style="--q:62%">31 ordini</dd></div><div><dt>Google dice</dt><dd style="--q:44%">22 ordini</dd></div><div class="vero"><dt>Il negozio ne ha ricevuti</dt><dd style="--q:74%">37</dd></div></dl>
<p>Sommando le due piattaforme verrebbero 53 ordini. Alcuni sono contati due volte.</p>
<figcaption>Esempio inventato.</figcaption></figure>
<dl class="sz-n"><div><dt>Come funziona</dt><dd>Nei progetti di sito è <a href="#misura">già compreso</a>, e lo controllo sempre prima di accendere una campagna. Se il sito ce l’hai già, puoi chiederlo anche da solo, a preventivo.</dd></div>
<div><dt>Cosa ti chiedo</dt><dd>L’accesso a sito, statistiche e account pubblicitari.</dd></div>
<div><dt>Da sapere</dt><dd>Chi rifiuta i cookie non viene tracciato, quindi una parte degli ordini resterà sempre senza provenienza.</dd></div></dl>
</div></section>

<section class="cz" id="cosa"><div class="wrap">
<h2 class="h h-l">Mi occupo di pubblicità, non della gestione dei social</h2>
<p class="cz-p">Piano editoriale, post, commenti e messaggi non rientrano nel mio lavoro. Se li segue già qualcuno, ci coordiniamo volentieri. Sui risultati preferisco non fare promesse: dipendono da tante cose, e li guardiamo insieme lungo il percorso.</p>
</div></section>

{st_form}'''
studio_page("/servizi/", "Servizi: campagne, sito, email e tracciamento | Giulia Di Lorenzo",
            "Cosa faccio per chi vende online: campagne pubblicitarie, sito e scheda prodotto, email e automazioni, tracciamento. Come funziona, cosa serve e quando è meglio aspettare.", st_servizi, ST_ACQ_CSS)

studio_page("/casi-studio/", "Casi studio: e-commerce, prenotazioni e formazione | Giulia Di Lorenzo",
            "Tre lavori raccontati con i numeri, le fonti e i loro limiti: un e-commerce, un parco giochi e la formazione online. I nomi dei clienti restano riservati.", st_casi)

# ---- Ottimizzazione Shopify: servizio a sé, con prezzo scritto. L'esempio della borsa è inventato e dichiarato. ----
def st_borsa(h):
    """Borsa di tela, disegnata; h è l'altezza della foto (la larghezza è sempre 270)."""
    s = h / 270
    return (f'<svg viewBox="0 0 270 {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 0h270v{h}H0z" fill="#EADDD5"/><path d="M0 {h * .8:.0f}h270v{h * .2 + 1:.0f}H0z" fill="#D9C6BC"/>'
        f'<g transform="translate({135 - 135 * s:.1f} 0) scale({s:.3f})"><ellipse cx="137" cy="238" rx="86" ry="8" fill="#3B3431" opacity=".22"/>'
        '<path d="M94 104C94 22 176 22 176 104" fill="none" stroke="#43302A" stroke-width="9"/>'
        '<path d="M60 92h150l12 144H48z" fill="#A9786A"/><path d="M182 92h28l12 144h-34z" fill="#8F6155"/><path d="M60 92h150l1.200 14H59z" fill="#8F6155"/>'
        '<path d="M88 106C88 20 182 20 182 106" fill="none" stroke="#5A4138" stroke-width="10"/><path d="M80 100h16v26H80zM174 100h16v26h-16z" fill="#5A4138"/>'
        '<path d="M84 108h8M84 119h8M178 108h8M178 119h8" stroke="#fff" stroke-width="1.500"/><path d="M112 152h50v34h-50z" fill="#EADDD5"/><path d="M121 164h32M121 173h20" stroke="#5A4138" stroke-width="3" stroke-linecap="round"/></g></svg>')
sh_faq = [("Puoi modificare anche la pagina di pagamento?", "Solo in parte, e non dipende da me. Con i piani Shopify normali lì si cambiano logo, colori, caratteri e alcune impostazioni; modifiche più profonde richiedono Shopify Plus. Per questo lavoro soprattutto su quello che viene prima."),
          ("Quanto aumenteranno le vendite?", "Non posso saperlo in anticipo, perché contano anche il prodotto, il prezzo e chi arriva sul sito. Dopo 30 giorni guardiamo insieme i dati, qualunque sia il risultato."),
          ("Il negozio ha ancora poche visite. Ha senso?", "Si possono togliere gli ostacoli evidenti, ma i dati dopo 30 giorni diranno poco. Se le visite sono ancora poche te lo dico prima, così valuti con calma se è il momento giusto."),
          ("Devo per forza fare anche pubblicità con te?", "No, sono due servizi separati. Se più avanti vorrai portare più persone sul negozio, ne parliamo volentieri."),
          ("Il mio negozio non è su Shopify", "Scrivimi lo stesso. Su altre piattaforme tempi e prezzo possono cambiare, quindi preparo un preventivo dopo aver guardato il sito.")]
sh_form = st_form.replace("Raccontami il tuo negozio", "Fammi vedere il negozio").replace(
    "Scrivi pure con parole tue, non servono numeri. Guardo il sito, gli annunci e il percorso d’acquisto e ti rispondo entro due giorni lavorativi con una prima analisi, gratuita.",
    "Provo a comprare qualcosa dal telefono, come farebbe un tuo cliente. Entro due giorni lavorativi ti scrivo cosa ho notato e se una delle due formule può esserti utile. L’analisi è gratuita.").replace(
    'Il tuo sito, se c’è già<input name="sito" placeholder="https:// oppure @nome">', 'Indirizzo del negozio<input name="sito" placeholder="https://">')
sh_form = _re.sub(r'<label class="field">Cosa vendi online.*?</label>', '<label class="field">Dove si trova<select name="piattaforma"><option>Shopify</option><option>Un’altra piattaforma</option><option>Non lo so</option></select></label>', sh_form)
sh_form = _re.sub(r'<label class="field">Su cosa vorresti.*?</label>\n<label class="field">Budget.*?</label>', '<label class="field full">Cosa ti interessa<select name="servizio"><option>Ottimizzazione Shopify, non so quale formula</option><option>Ottimizzazione Shopify, una pagina</option><option>Ottimizzazione Shopify, percorso completo</option></select></label>', sh_form)
sh_form = sh_form.replace("Cosa vendi, a chi, cosa hai già provato e cosa vorresti migliorare", "Cosa vendi, e in che punto ti sembra che le persone si fermino")
st_shopify = f'''<section class="wrap pg-testa sh-testa"><h1 class="h">Ottimizzo il tuo negozio Shopify senza rifarlo da capo</h1>
<div><p class="lead">Lavoro sulle pagine in cui si decide l’acquisto: home, prodotto, carrello. È un servizio a sé, a prezzo fisso, e non è necessario fare anche pubblicità.</p>
<div class="hx-btns"><a class="btn btn-ink" href="#contatto">Fammi vedere il negozio</a><a class="btn btn-line" href="#formule">Formule e prezzi</a></div></div></section>

<section class="sh-es"><div class="wrap">
<div class="sh-t"><h2 class="h">La stessa borsa, prima e dopo</h2>
<p>Il prodotto e il prezzo sono uguali. Cambia quello che si capisce prima di dover scorrere.</p>
<ul><li>Il nome è quello che userebbe un cliente</li><li>Spedizione e consegna stanno accanto al prezzo</li><li>C’è la risposta a una domanda frequente: ci sta il portatile?</li><li>Il pulsante si vede subito</li></ul>
<p class="sh-nota">Esempio inventato.</p></div>
<div class="sh-tels">
<figure><figcaption>Prima</figcaption><div class="sh-tel">{st_borsa(310)}
<div class="sh-in"><b class="sh-lungo">BORSA SHOPPER DONNA TELA CANVAS GRANDE TOTE BAG NATURALE</b><p class="sh-eur">38,00 €</p><p>Imposte incluse. Spese di spedizione calcolate al check-out.</p><p>Quantità</p><p class="sh-q"><span>−</span><span>1</span><span>+</span></p><em>Aggiungi al carrello</em></div></div></figure>
<figure><figcaption>Dopo</figcaption><div class="sh-tel">{st_borsa(236)}
<div class="sh-in"><b>Borsa grande in tela</b><p class="sh-eur">38,00 €</p><p class="sh-ok">Spedizione 4,90 €, arriva giovedì</p><p class="sh-ok">Ci sta un portatile da 15 pollici</p><p class="sh-ok">Si lava in lavatrice a 30°</p><em>Aggiungi al carrello</em><p class="sh-piu">Misure e materiali</p><p class="sh-piu">Resi e cambi</p></div></div></figure>
<p class="sh-fine"><span>Qui finisce lo schermo</span></p>
</div>
</div></section>

<section class="wrap sh-for" id="formule"><h2 class="h">Due formule</h2>
<div class="sh-due">
<article><h3>Una pagina</h3><p class="sh-prezzo" data-voce="una">390 €</p><p>Per chi vende pochi prodotti, o sa già quale pagina vorrebbe migliorare. Di solito è la pagina prodotto.</p>
<ul><li>La pagina riordinata, su telefono e computer</li><li>Testi rivisti per un prodotto</li><li>Pronta in una settimana</li></ul>
<details class="ac"><summary class="btn btn-ink">Acquista</summary>{st_acquista("shopify-una", f"Paga {st_prezzo('shopify-una')} €")}</details></article>
<article class="sh-tutto"><h3>Percorso completo</h3><p class="sh-prezzo" data-voce="tutto">890 €</p><p>Per chi riceve già visite e vuole sistemare tutta la strada, dall’arrivo sul sito fino al pagamento.</p>
<ul><li>Home, pagina prodotto e carrello, su telefono e computer</li><li>Testi rivisti per tre prodotti</li><li>Impostazioni del pagamento e della spedizione controllate</li><li>Google Analytics collegato e provato con un ordine</li><li>Pronto in 2 o 3 settimane</li></ul>
<details class="ac"><summary class="btn btn-ink">Inizia con {st_meta} €</summary><p>Gli altri {st_meta} € li paghi quando il lavoro è pronto, prima di pubblicarlo.</p>{st_acquista("shopify-tutto", f"Paga {st_meta} €")}</details></article>
</div>
<p class="sh-iva">Prima di iniziare guardo il negozio. Se la formula che hai scelto non è adatta te lo dico, e ti rimborso tutto. Sono in regime forfettario: ai prezzi non si aggiunge l’IVA.</p>
<dl class="sz-n sh-con"><div><dt>Compreso in tutte e due</dt><dd>Prima di iniziare controllo che visite, carrelli e ordini vengano registrati bene. Poi un giro di modifiche dopo che hai visto l’anteprima, e un controllo dei dati dopo 30 giorni.</dd></div>
<div><dt>Escluso</dt><dd>App e temi a pagamento, foto nuove, funzioni da programmare su misura. Se ne serve una, te lo dico prima di iniziare.</dd></div>
<div><dt>Per tutti i prodotti</dt><dd>Su Shopify molte schede condividono lo stesso modello: sistemato quello, il nuovo ordine vale per tutte le schede che lo usano.</dd></div></dl>
</section>

<section class="sh-come"><div class="wrap"><h2 class="h">Mentre lavoro, il negozio resta aperto</h2>
<ol>
<li><h3>Guardo e ti scrivo</h3><p>Ti mando una prima analisi gratuita. Se nessuna delle due formule fa al caso tuo, te lo dico.</p></li>
<li><h3>Mi dai un accesso limitato</h3><p>Entro come collaboratore, solo con i permessi che scegli tu. La tua password non mi serve, e l’accesso lo togli quando vuoi.</p></li>
<li><h3>Lavoro su una copia del tema</h3><p>I clienti continuano a vedere il negozio di sempre. Tu guardi l’anteprima e mi dici cosa cambiare.</p></li>
<li><h3>Pubblichiamo quando dici sì</h3><p>Il tema di prima resta salvato, così si può tornare indietro. Dopo 30 giorni guardiamo i dati.</p></li>
</ol></div></section>

<section class="wrap st-faq" style="max-width:900px"><h2 class="h h-l" style="margin-bottom:20px">Domande e risposte</h2>
{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in sh_faq)}
</section>

<section class="wrap ar-dopo"><h2>Se vuoi provarci prima da te</h2><ul><li><a href="/articoli/shopify-visite-ma-nessuna-vendita/">Visite ma nessuna vendita: cosa controllare</a></li><li><a href="/articoli/carrelli-abbandonati-shopify/">Carrelli abbandonati: perché succede e cosa sistemare</a></li><li><a href="/articoli/scheda-prodotto-cosa-scrivere/">Scheda prodotto: cosa scrivere</a></li></ul></section>

{sh_form}
<p class="wrap sh-marchio">Shopify è un marchio di Shopify Inc. Giulia Di Lorenzo lavora in modo indipendente, senza affiliazioni con Shopify.</p>'''
studio_page("/ottimizzazione-shopify/", "Ottimizzazione negozio Shopify: pagina prodotto e carrello | Giulia Di Lorenzo",
            "Miglioro home, pagina prodotto e carrello del tuo negozio Shopify, senza rifarlo da capo. Due formule con prezzo chiaro e prima analisi gratuita.", st_shopify, ST_ACQ_CSS)

# ---- Consulenza di un'ora: pagina a sé, pensata anche per il link nel profilo Instagram ----
co_ore = [(10, "Mi racconti", "Cosa vendi, a chi, e cosa vorresti ottenere nei prossimi mesi."),
          (30, "Guardiamo insieme", "Apriamo sito, annunci e statistiche sullo schermo. Provo ad acquistare come farebbe un cliente e cerchiamo i punti in cui le persone si fermano."),
          (20, "Mettiamo in ordine", "Scegliamo le prime cose da fare, quelle che possono aspettare e quelle che puoi fare senza di me.")]
def co_scala():
    """I sessanta minuti, una tacca ciascuno, divisi nelle tre parti dell'incontro."""
    h, da = "", 0
    for n, (min_, t, p) in enumerate(co_ore):
        h += f'<li style="--m:{min_}"><div class="co-tac" aria-hidden="true">{"<i></i>" * min_}</div><small>{min_} minuti</small><h3>{t}</h3><p>{p}</p></li>'
    return f'<ol class="co-ora">{h}</ol>'
co_faq = [("Che differenza c’è con l’analisi gratuita?", "L’analisi gratuita è una prima risposta scritta: guardo il sito da fuori e ti dico cosa noto. Nella consulenza lavoriamo insieme per un’ora, anche sui tuoi dati, e puoi farmi tutte le domande che vuoi."),
          ("Non ho ancora iniziato a vendere. Mi serve?", f'Può essere utile se hai già un prodotto o un servizio in mente, per capire quali passi fare prima e quanto budget considerare. Se invece è ancora presto te lo dico prima dell’incontro e ti rimborso. Se parti da zero puoi cominciare dal <a href="{ST_CORSO["url"]}" target="_blank" rel="noopener">mio corso su Veda Academy</a>: il primo modulo è gratuito.'),
          ("Devo preparare qualcosa?", "Dopo il pagamento trovi poche domande a cui rispondere. Se hai già account pubblicitari o statistiche, tienili aperti: me li mostri condividendo lo schermo, non ti chiedo password."),
          ("Posso spostare l’appuntamento?", "Sì, fino a 24 ore prima. Entro lo stesso termine puoi anche annullare e ricevere il rimborso completo."),
          ("Dopo devo continuare con te?", "No. Il riepilogo resta tuo e puoi usarlo da solo, o con chi già ti segue.")]
st_consulenza = f'''<section class="wrap co-testa"><h1 class="h">Un’ora per capire da dove partire</h1>
<div><p class="lead">Ci vediamo in videochiamata e guardiamo insieme il tuo sito, gli annunci e i numeri. Alla fine hai un elenco chiaro di cose da fare, in ordine di importanza.</p>
<div class="co-vai"><a class="btn btn-ink" href="#prenota">Prenota la consulenza</a><b>{st_pc_txt}</b></div></div></section>

<section class="co-pan"><div class="wrap"><h2 class="h h-l">Come usiamo i sessanta minuti</h2>{co_scala()}</div></section>

<section class="wrap co-pd">
<div><h2 class="h h-l">Prima</h2><p>Rispondi a poche domande su cosa vendi e su cosa vorresti chiarire. Io guardo il sito prima di incontrarci, così non usiamo l’ora per le presentazioni.</p></div>
<div><h2 class="h h-l">Dopo</h2><p>Entro due giorni lavorativi ti mando un riepilogo scritto: le tre priorità, perché vengono prima delle altre e come iniziare.</p></div>
</section>

<section class="co-pren" id="prenota"><div class="wrap"><div><h2 class="h h-l">Consulenza di un’ora</h2><p class="co-pr">{st_pc_txt}</p></div>
<div><ol><li>Paghi con carta sulla pagina di Stripe</li><li>Rispondi alle domande</li><li>Fissiamo giorno e ora</li></ol>
{st_acquista("consulenza", f"Paga {st_pc} €")}
<p class="co-nota">Sono in regime forfettario: l’IVA non si aggiunge. Ricevi la fattura via email.</p></div></div></section>

<section class="wrap st-faq"><h2 class="h h-l">Domande e risposte</h2>
{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in co_faq)}
</section>'''
studio_page("/consulenza/", "Consulenza di un’ora per chi vende online | Giulia Di Lorenzo",
            "Un’ora in videochiamata su sito, annunci e numeri, per capire da dove partire. Dopo l’incontro ricevi un riepilogo scritto con le priorità.", st_consulenza, ST_ACQ_CSS)

# Condizioni dei servizi: BOZZA, da far verificare a un consulente prima della pubblicazione.
studio_page("/servizi/condizioni/", "Condizioni dei servizi | Giulia Di Lorenzo", "Cosa comprendono i servizi acquistabili online, pagamenti, spostamenti e rimborsi.", '<section class="wrap lg"><h1 class="h">Condizioni dei servizi</h1>' + "".join(f"<h2>{t}</h2><p>{x}</p>" for t, x in [
    ("Chi vende", f"Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia. Email {ST_EMAIL}, telefono 3315949004."),
    ("A chi sono rivolti", "I servizi sono riservati a chi li acquista per la propria impresa o professione, anche in fase di avvio. Non sono rivolti ai consumatori, cioè a chi acquista per scopi estranei alla propria attività."),
    ("Consulenza di un’ora", "Comprende un incontro in videochiamata di 60 minuti e un riepilogo scritto, inviato entro due giorni lavorativi. Puoi spostare l’incontro, o annullarlo con rimborso completo, fino a 24 ore prima. Se annulli più tardi o non ti presenti, l’importo non viene rimborsato. Se devo spostarlo io, scegli tra una nuova data e il rimborso completo."),
    ("Ottimizzazione Shopify", "Cosa comprende ogni formula è scritto nella <a href=\"/ottimizzazione-shopify/#formule\">pagina del servizio</a>. Prima di iniziare controllo il negozio: se la formula non è adatta te lo dico e rimborso tutto. I tempi partono da quando ho accessi e materiali. Le modifiche vengono pubblicate solo dopo la tua approvazione."),
    ("Pagamenti", "La consulenza e la formula da una pagina si pagano per intero all’acquisto. Il percorso completo si paga in due parti uguali: la prima all’acquisto, la seconda a lavoro pronto, prima della pubblicazione. In regime forfettario l’IVA non si aggiunge. I pagamenti con carta sono gestiti da Stripe."),
    ("Se ci si ferma a metà", "Se decidi di interrompere un lavoro già iniziato, paghi solo la parte svolta fino a quel momento e ti consegno quello che è pronto. Se l’importo versato è più alto, rimborso la differenza."),
    ("Risultati", "Mi impegno a svolgere il lavoro con cura. Non posso garantire vendite o altri risultati, perché dipendono anche da prodotto, prezzo, mercato e traffico."),
    ("Accessi e riservatezza", "Chiedo solo gli accessi necessari, che puoi togliere in qualsiasi momento, e non ti chiedo password. Le informazioni sulla tua attività restano riservate."),
]) + "</section>")

# ---- Prodotti digitali: per ora Creator Desk e il calcolatore gratuito ----
st_prodotti = '''<section class="wrap pg-testa"><h1 class="h">Prodotti digitali</h1>
<p class="lead">Strumenti che si scaricano o si aprono nel browser. Per ora sono pensati per chi crea contenuti e lavora con i brand.</p></section>
<section class="wrap pd">
<article class="pd-uno"><a class="pd-img" href="/creator-desk/" tabindex="-1" aria-hidden="true"><img src="/assets/img/creator-desk-calendario.jpg" width="984" height="656" alt=""></a>
<div><h2 class="h">Creator Desk</h2>
<p>Un gestionale personale per tenere insieme collaborazioni, calendario, pagamenti e media kit. Funziona sul computer, anche senza connessione.</p>
<p class="pd-p"><b>29,70 €</b> una volta sola, senza abbonamento</p>
<a class="btn btn-ink" href="/creator-desk/">Guarda come funziona</a></div></article>
<article class="pd-due"><h2 class="h">Quanto ti resta di un Reel</h2>
<p>Un calcolatore per sapere chi ti deve ancora pagare e quanto puoi spendere, tolte le spese e una parte per le tasse. È gratuito: ti arriva via email lasciando il tuo indirizzo.</p>
<a href="/calcolatore/">Ricevi il calcolatore</a></article>
</section>'''
studio_page("/prodotti-digitali/", "Prodotti digitali per creator | Giulia Di Lorenzo",
            "Creator Desk, il gestionale per creator a 29,70 € senza abbonamento, e il calcolatore gratuito per sapere quanto ti resta di un Reel.", st_prodotti)

studio_page("/creator-desk/", "Creator Desk · Gestionale per creator | Giulia Di Lorenzo", "Calendario, collaborazioni, spese e media kit in un gestionale personale per creator. Download per computer a 29,70 €, senza abbonamento.", "<div id=\"cd\" data-view-content=\"creator-desk\" data-price=\"29.70\">\n<section class=\"wrap cdhero\">\n<div><small>CREATOR DESK　/　PER CHI CREA CONTENUTI</small>\n<h1>Chi ti deve<br>ancora <em>pagare?</em></h1>\n<p>Il brief è su WhatsApp, le scadenze nelle note e il saldo in una vecchia mail. Con Creator Desk organizzi collaborazioni, contenuti e pagamenti in un solo posto.</p>\n<div class=\"actions\"><a href=\"#acquista\" class=\"buybtn\">Acquista · 29,70 €</a><a href=\"#demo\" id=\"start\">▶ Demo di 30 secondi</a></div>\n<p class=\"hint\">Pagamento unico · Per computer · Funziona anche offline</p></div>\n<div id=\"demo\">\n<div class=\"device\"><div id=\"monitor\"><iframe title=\"Schermate illustrative di Creator Desk\" id=\"screen\" tabindex=\"-1\" inert></iframe></div></div>\n<div class=\"control\"><button id=\"backSlide\" aria-label=\"Schermata precedente\">←</button><button id=\"playSlide\">▶ Avvia demo</button><button id=\"nextSlide\" aria-label=\"Schermata successiva\">→</button><button id=\"fullSlide\">Ingrandisci</button></div>\n<div id=\"steps\"></div><p id=\"caption\" aria-live=\"polite\">Anteprima con dati di esempio</p>\n<noscript>Attiva JavaScript per esplorare la demo e utilizzare il gestionale.</noscript>\n</div></section>\n<section class=\"stripe\"><div class=\"wrap split\"><div><small>FACCIAMO DUE CONTI</small><h2>Un Reel da 250 €.<br>Quanto ti resta?</h2><p>Il brand ti ha versato un acconto e hai già pagato i materiali. Prova a cambiare le cifre per vedere cosa hai incassato e quanto devi ancora ricevere.</p></div>\n<div class=\"calc\"><div class=\"trio\"><label>Compenso (€)<input type=\"number\" id=\"fee\" min=\"0\" step=\"0.01\" value=\"250\"></label><label>Incassato (€)<input type=\"number\" id=\"paid\" min=\"0\" step=\"0.01\" value=\"100\"></label><label>Spese (€)<input type=\"number\" id=\"cost\" min=\"0\" step=\"0.01\" value=\"20\"></label></div>\n<div id=\"sums\" aria-live=\"polite\"><div>Da ricevere<b id=\"pending\">150 €</b></div><div>Incassi meno spese<b id=\"cash\">80 €</b></div></div><p class=\"hint\" id=\"tip\">Esempio prima delle imposte. I dati inseriti qui non vengono salvati.</p></div></div></section>\n<section class=\"wrap cdlead\" id=\"calcolatore\"><div class=\"leadbox\"><div><small>GRATIS · CALCOLATORE PER CREATOR</small><h2>Vuoi fare i conti<br>con <em>tutte</em> le collaborazioni?</h2><p>Il calcolatore completo: aggiungi tutte le collaborazioni, scopri chi ti deve ancora pagare e quanto puoi spendere dopo aver messo da parte le tasse. Lo usi dal telefono o dal computer.</p></div><div><form class=\"inline-form\" data-form=\"newsletter\" data-download=\"/calcolatore-reel/\" data-download-label=\"Apri il calcolatore\" data-no-autodownload data-ok=\"Fatto! Ti abbiamo mandato anche il link via email.\"><input type=\"hidden\" name=\"fonte\" value=\"risorsa-calcolatore-reel\"><input type=\"text\" name=\"lumen_vuoto\" tabindex=\"-1\" autocomplete=\"off\" class=\"sr\" aria-hidden=\"true\"><label class=\"sr\" for=\"cd-email\">La tua email</label><input id=\"cd-email\" name=\"email\" type=\"email\" required placeholder=\"la-tua@email.it\" autocomplete=\"email\"><button type=\"submit\">Ricevi il calcolatore</button><p class=\"form-msg\" role=\"status\"></p></form><p class=\"hint\">Lasciando l’email accetti di ricevere le email di Giulia Di Lorenzo, anche commerciali, come quelle su Creator Desk (<a href=\"/privacy/\">privacy</a>). Ti cancelli con un clic.</p></div></div></section>\n<section class=\"wrap features\"><small>DAL PRIMO MESSAGGIO ALLA CONSEGNA</small><h2>Un brand ti ha scritto.<br><em>Da dove inizi?</em></h2>\n<div class=\"trio\"><article><small>01　/　ACCORDI</small><h3>«Ci mandi un preventivo?»</h3>Annota contatto, compenso, revisioni e diritti d’uso. Se ricevi prodotti, tienili separati dai compensi in denaro.</article>\n<article><small>02　/　CALENDARIO</small><h3>«Va online giovedì.»</h3>Dal brief crea una scheda per il contenuto. Segna quando consegni la bozza e quando pubblichi. Le due date compaiono nel calendario mensile.</article>\n<article><small>03　/　MOVIMENTI</small><h3>«Il saldo arriva a fine mese.»</h3>Registra costi e incassi. Controlla le scadenze dalla dashboard e scarica le tabelle in CSV per fare il punto.</article></div></section>\n<section class=\"wrap extras split\"><div><small>INCLUSI NEI 29,70 €</small><h2>Hai anche<br>qualcosa da <em>mostrare.</em></h2><p>Ti serve una presentazione per rispondere a un brand o uno spunto per il prossimo video?</p><a class=\"buybtn\" href=\"#acquista\">Voglio Creator Desk ↓</a></div><div>\n<h3>Media kit e portfolio UGC</h3><p>Aggiungi foto, statistiche e link ai lavori. Condividi il PDF senza mostrare accordi e compensi.</p>\n<h3>50 idee per Reel e 30 aperture</h3><p>Scegli una traccia su lifestyle, beauty, viaggi, tutorial o contenuti per i brand e portala nel calendario.</p>\n<h3>4 modelli per le Storie</h3><p>Personalizza titolo e firma, scarica il PNG verticale e aggiungi le tue risposte su Instagram.</p></div></section>\n<section class=\"wrap info\"><h2>Fa per te?</h2><div class=\"split\"><p><b>Sì, se</b> gestisci le tue prime collaborazioni in autonomia e vuoi un solo file da aprire sul computer, senza account o canoni.</p><p><b>Se invece</b> lavori solo dal telefono, vuoi collaborare in tempo reale con un team o hai bisogno di fatturazione elettronica, Creator Desk non copre queste esigenze.</p></div>\n<details><summary>Serve un numero minimo di follower?</summary><p>No. Puoi usarlo anche prima della prima collaborazione pagata, per pianificare contenuti o preparare il portfolio.</p></details>\n<details><summary>Posso usarlo su Mac, Windows o dal telefono?</summary><p>È progettato per computer Mac e Windows con un browser moderno, preferibilmente Chrome. Puoi acquistarlo dal telefono e aprire il link dell’email sul computer. Non è un’app per smartphone.</p></details>\n<details><summary>Che cosa ricevo dopo il pagamento?</summary><p>Un link personale nella pagina di conferma e via email. Salva il file Creator-Desk.html in una cartella stabile e aprilo con il browser. Non servono Excel o Canva. Se il link non arriva, controlla lo spam e scrivi a " + ST_EMAIL + ".</p></details>\n<details><summary>Dove finiscono i dati dei miei clienti?</summary><p>Restano nel browser sul tuo dispositivo. Apri sempre lo stesso file con lo stesso profilo del browser ed evita la navigazione privata. Non ricevo le informazioni che inserisci nel gestionale.</p></details>\n<details><summary>Come cambio computer senza perdere i progetti?</summary><p>Premi Backup e conserva il file JSON in un luogo sicuro. Trasferisci il gestionale e il backup, apri Creator Desk e premi Importa. Fai una copia anche prima di spostare il file o cancellare i dati del browser. Scaricare di nuovo il gestionale non recupera il tuo archivio.</p></details>\n<details><summary>Ci sono rinnovi o altre spese?</summary><p>Paghi 29,70 € una volta per la licenza individuale della versione acquistata. Puoi condividere i materiali che esporti con i brand.</p></details></section>\n<div id=\"dock\"><a class=\"buybtn\" href=\"#acquista\">Acquista Creator Desk · 29,70 €</a></div>\n<section class=\"wrap buy split\" id=\"acquista\"><div><small>LICENZA PERSONALE</small><h2>Creator Desk</h2><p class=\"price\"><b>29,70 €</b><span>una volta sola<br>niente abbonamento</span></p><ul class=\"incl\"><li>Calendario, collaborazioni e movimenti</li><li>Media kit e portfolio UGC</li><li>50 idee per Reel e 30 aperture</li><li>4 modelli per le Storie</li></ul><p class=\"hint\">Per computer Mac e Windows, meglio con Chrome. Funziona anche offline.</p></div>\n<div class=\"buybox\"><h3>Prima di pagare</h3><ul class=\"know\"><li><b>Ricevi subito il file.</b> Il link per scaricarlo arriva nella pagina di conferma e via email.</li><li><b>I dati restano tuoi.</b> Sono salvati nel browser del tuo computer: scarica spesso il backup.</li><li><b>Non emette fatture.</b> È un registro per organizzarti, non un gestionale fiscale.</li></ul>\n<form method=\"post\" action=\"/api/creator-desk\" data-checkout=\"creator-desk\" data-price=\"29.70\"><label><input type=\"checkbox\" required name=\"accept\" value=\"yes\"><span>Ho letto le <a href=\"/creator-desk/condizioni/\" target=\"_blank\" rel=\"noopener\">condizioni di vendita</a> e l’<a href=\"/privacy/\" target=\"_blank\" rel=\"noopener\">informativa privacy</a>. Chiedo di ricevere subito il contenuto digitale e so che, con l’inizio della fornitura, perdo il diritto di recesso.</span></label><button class=\"btn btn-ink\" type=\"submit\">Acquista per 29,70 € ↗</button><p class=\"secure\">Pagamento sicuro con Stripe · carta o Apple Pay</p></form></div></section>\n<dialog id=\"carrello\" aria-labelledby=\"carrello-titolo\"><div class=\"cart-head\"><h2 id=\"carrello-titolo\">Il tuo carrello</h2><button type=\"button\" id=\"cartClose\" aria-label=\"Chiudi il carrello\">×</button></div>\n<div class=\"cart-item\"><img src=\"/assets/img/creator-desk-prodotto.jpg?v=2\" width=\"520\" height=\"373\" alt=\"\"><div><h3>Creator Desk</h3><p>Licenza personale, file da scaricare</p></div></div>\n<ul><li>Calendario, collaborazioni e movimenti</li><li>Media kit e portfolio UGC</li><li>50 idee per Reel e 30 aperture</li><li>4 modelli per le Storie</li></ul>\n<div class=\"cart-tot\"><span>Totale, una volta sola</span><b>29,70 €</b></div>\n<div id=\"cartForm\"></div></dialog>\n<section class=\"wrap terms\" id=\"condizioni\"><p>Condizioni di vendita, diritto di recesso e dati del venditore: <a href=\"/creator-desk/condizioni/\" target=\"_blank\" rel=\"noopener\">leggi le condizioni</a>.</p></section>\n</div>", extra="<style>body.studio .st-top{display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:nowrap;padding-block:20px}\n.st-top .st-nav{display:none!important}.st-top:after{content:'CREATOR DESK';font:600 12px monospace;letter-spacing:.04em}\n#cd{overflow:clip;--blue:#2b4bf2;--pink:#f7a8c8;--green:#d6f27e;--black:#1f1a1c;color:var(--black);font:500 18px/1.48 Figtree,sans-serif}\n#cd h1,#cd h2,#cd h3{font:850 clamp(36px,4.2vw,68px)/1 Gabarito,sans-serif;letter-spacing:-.043em;margin:20px 0}\n#cd h1{font-size:clamp(52px,5.6vw,89px);line-height:1.04}\n#cd h3{font-size:29px;letter-spacing:-.025em}\n#cd em{font-style:normal;background:linear-gradient(transparent 25%,var(--pink) 25% 94%,transparent 94%)}\n#cd small{font:600 13px/1.4 'Geist Mono',monospace}\n#cd p{margin:16px 0 24px}#cd .hint{font-size:15px;margin:14px 0}\n.cdhero,.split,.trio,#sums{display:grid;grid-template-columns:1fr 1fr;gap:5%;align-items:center}\n.cdhero{grid-template-columns:.94fr 1.06fr;padding-block:62px 76px}.cdhero>* , .split>*,.trio>*{min-width:0}\n#cd .actions,.control,#steps{display:flex;gap:12px;align-items:center;flex-wrap:wrap}\n#cd .buybtn,#cd button,#start{background:var(--black);color:white;padding:16px 22px;display:inline-flex;justify-content:center;align-items:center;border-radius:60px;font:750 17px Gabarito,sans-serif;text-decoration:none;border:0;cursor:pointer}\n#start{background:none;color:var(--black);padding-inline:6px;text-decoration:underline;text-underline-offset:5px}\n#cd .buybtn:hover,#cd button:hover{background:var(--blue);color:white}\n#demo{scroll-margin:20px;text-align:center;padding:32px 24px 18px;border-radius:35px;background:#f7a8c8}\n.device{margin:0 auto 21px;width:92%;background:#1f1a1c;border-radius:17px 17px 4px 4px;padding:2%;position:relative}\n.device:after{content:'';position:absolute;top:100%;height:10px;left:-6%;width:112%;background:linear-gradient(#999,#dadada 35%,#9f9e9d);border-radius:1px 1px 20px 20px}\n#monitor{aspect-ratio:1120/790;position:relative;overflow:hidden;background:#fbf1e6}\n#screen{position:absolute;inset:0;width:1120px;height:790px;max-width:none;transform-origin:top left;border:none;pointer-events:none}\n.control,#steps{justify-content:center;gap:7px}#cd .control button{font-size:15px;padding:11px 14px}#cd #fullSlide{background:white;color:var(--black)}\n#steps{margin-top:14px}#cd #steps button{font:600 12px Figtree;padding:6px 9px;background:transparent;color:var(--black);border:1px solid #1f1a1c55}\n#cd #steps button[aria-pressed=true]{background:var(--black);color:white}#cd #caption{font-size:16px;margin:12px auto 0;min-height:48px}\n#cd #demo.large{position:fixed;inset:0;z-index:99999;overflow:auto;border-radius:0;padding:24px 12px}#demo.large .device{max-width:min(1000px,88vh);padding:8px}#demo.large #monitor{overflow:auto}#demo.large #fullSlide{position:sticky;top:0}\n.stripe{background:var(--blue);color:white;padding-block:70px}.stripe h2{color:white}\n.calc{background:white;color:var(--black);border-radius:28px;padding:28px}.trio{grid-template-columns:repeat(3,1fr);gap:14px;align-items:stretch}\n.calc label{font-size:14px;font-weight:700}.calc input{margin-top:8px;display:block;width:100%;min-width:0;background:#fbf1e6;border:0;padding:14px 10px;font:700 22px Gabarito;color:var(--black);border-radius:12px}\n#sums{gap:10px;margin-top:22px;align-items:stretch}#sums div{padding:18px;border-radius:16px;background:var(--pink);font-size:15px;overflow-wrap:anywhere}#sums div+div{background:var(--green)}#sums b{display:block;font:800 30px Gabarito}\n.features,.info{padding-block:80px}#cd .features h2{margin-bottom:38px}.features article{padding:32px;border-radius:28px;background:white}.features article+article{background:var(--pink)}.features article:last-child{background:var(--green)}\n#cd .extras{background:var(--black);color:white;border-radius:30px;padding:5%}#cd .extras h2,#cd .extras h3{color:white}#cd .extras em{background:none;color:var(--pink)}#cd .extras a{background:var(--green);color:var(--black)}#cd .extras h3{font-size:25px;margin-bottom:8px}#cd .extras p{margin-top:4px}\n#cd .info details{border-top:1px solid #1f1a1c44;padding-block:19px}#cd summary{font:700 22px Gabarito;cursor:pointer}#cd details p{max-width:70ch}\n#cd .buy{background:white;border-radius:32px;padding:5%;scroll-margin:22px;align-items:start}#cd .buy .price{display:flex;align-items:center;gap:14px;margin:8px 0 18px}#cd .buy .price b{font:850 54px/1 Gabarito,sans-serif;letter-spacing:-.03em}#cd .buy .price span{font-size:15px;line-height:1.3}#cd .incl{list-style:none;margin:0 0 8px;padding:16px 0 0;border-top:2px solid var(--black)}#cd .incl li{padding:5px 0 5px 26px;position:relative}#cd .incl li:before{content:'✦';position:absolute;left:0;color:var(--blue)}#cd .buybox{background:#fbf1e6;border-radius:24px;padding:28px}#cd .buybox h3{font-size:24px;margin:0 0 12px}#cd .know{list-style:none;margin:0 0 20px;padding:0;font-size:15px;line-height:1.45}#cd .know li{padding:10px 0;border-bottom:1px solid #1f1a1c22}#cd .know b{display:block;font-size:16px}#cd form[data-checkout] label{display:flex;gap:12px;align-items:flex-start;font-size:14px;line-height:1.45;cursor:pointer}#cd form[data-checkout] input[type=checkbox]{flex:none;width:20px;height:20px;margin:1px 0 0;accent-color:var(--black)}#cd form[data-checkout] button{width:100%;margin-top:18px}#cd form[data-checkout] .secure{text-align:center;font-size:13px;margin:10px 0 0;opacity:.75}@media(max-width:900px){#cd .buybox{padding:20px}#cd .buy .price b{font-size:44px}}\n#cd .terms{font-size:15px;padding-block:48px}#cd .terms h2{font-size:30px}#dock{display:none}\n#cd .cdlead{padding-top:70px}#cd .leadbox{display:grid;grid-template-columns:1.1fr 1fr;gap:5%;align-items:center;background:var(--green);border-radius:32px;padding:5%}#cd .leadbox h2{font-size:clamp(32px,3.6vw,56px)}#cd .leadbox form{display:flex;flex-wrap:wrap;gap:10px}#cd .leadbox input[type=email]{flex:1 1 220px;min-width:0;border:0;border-radius:60px;padding:16px 20px;font:600 17px Figtree,sans-serif;background:white}#cd .leadbox .form-msg{width:100%;margin:4px 0 0;font-weight:700}#cd .leadbox .form-msg a{background:var(--black);color:white}@media(max-width:900px){#cd .leadbox{grid-template-columns:1fr;padding:26px}#cd .cdlead{padding-top:44px}}\n@media(max-width:900px){.cdhero,.split,.features .trio{grid-template-columns:1fr;gap:24px}.cdhero{padding-block:24px 50px}.features,.info,.stripe{padding-block:44px}#cd .extras,#cd .buy{padding:26px}#cd h1{font-size:clamp(45px,11vw,70px)}#cd{font-size:17px}.st-top .st-logo{gap:6px}.st-top .wordmark{width:94px}#demo{padding:20px 10px}#cd .control button{padding:10px;font-size:14px}#cd .actions{gap:7px}#cd .actions a{font-size:15px;padding:13px 10px}.calc{padding:17px}.calc .trio{gap:6px}.calc label{font-size:12px}.calc input{padding:12px 6px;font-size:18px}#sums div{padding:13px;font-size:13px}#sums b{font-size:23px}#dock.active{position:fixed;bottom:0;left:0;right:0;background:#fbf1e6;z-index:50;padding:10px 14px calc(10px + env(safe-area-inset-bottom));display:block}#dock a{width:100%}#cd #demo.large .device{width:96%;margin-top:5px}#demo.large #monitor{height:55vh;aspect-ratio:auto}#demo.large #screen{pointer-events:none}}\n@media(max-width:380px){.st-top:after{font-size:10px}.st-top .st-tg{display:none}#cd h1{font-size:40px}#cd .actions{flex-direction:column;align-items:stretch}#cd .control{gap:3px}}\n/* carrello laterale */\nhtml:has(#carrello[open]){overflow:hidden}\n#carrello{position:fixed;inset:0 0 0 auto;width:min(460px,100%);height:100dvh;max-width:none;max-height:none;margin:0;border:0;padding:24px 28px calc(24px + env(safe-area-inset-bottom));overflow:auto;overscroll-behavior:contain;background:#fbf1e6;color:var(--black);transform:translateX(100%);transition:transform .3s ease,overlay .3s allow-discrete,display .3s allow-discrete}\n#carrello[open]{transform:none}@starting-style{#carrello[open]{transform:translateX(100%)}}\n#carrello::backdrop{background:#1f1a1c80}\n.cart-head,.cart-tot{display:flex;justify-content:space-between;align-items:center;gap:12px}#cd .cart-head h2{font-size:34px;margin:0}\n#cd #cartClose{width:46px;height:46px;padding:0;font-size:26px;background:white;color:var(--black)}#cd #cartClose:hover{background:var(--black);color:white}\n.cart-item{display:grid;grid-template-columns:44% 1fr;gap:16px;align-items:center;margin-top:20px;padding:14px;border-radius:24px;background:var(--pink)}.cart-item img{display:block;width:100%;height:auto;border-radius:12px}#cd .cart-item h3{margin:0;font-size:25px}#cd .cart-item p{margin:6px 0 0;font-size:15px;line-height:1.35}\n#carrello ul{list-style:none;margin:16px 0;padding:0;font-size:16px}#carrello li{padding:4px 0 4px 26px;position:relative}#carrello li:before{content:'✦';position:absolute;left:0;color:var(--blue)}\n.cart-tot{border-top:2px solid var(--black);padding:16px 0}.cart-tot b{white-space:nowrap;font:800 32px Gabarito,sans-serif}\n\n#carrello .cookie{position:static;margin:0 0 20px;box-shadow:none}#cd .cookie button{padding:10px 20px;font-size:15px}#cd .cookie .btn-lime{background:var(--green);color:var(--black)}#cd .cookie .btn-line{background:none}\n@media(prefers-reduced-motion:reduce){#carrello{transition:none}}\n</style><script defer src=\"/assets/js/creator-tour.js?v=5\"></script>")

studio_page("/creator-desk/condizioni/", "Condizioni di vendita · Creator Desk | Giulia Di Lorenzo", "Condizioni di vendita, diritto di recesso e dati del venditore di Creator Desk.", "<section class=\"wrap terms\" style=\"padding-block:56px 80px;max-width:820px\"><small><a href=\"/creator-desk/\">← Creator Desk</a></small><h1 style=\"font:850 clamp(34px,4vw,52px)/1.05 Gabarito,sans-serif;letter-spacing:-.04em;margin:18px 0 24px\">Condizioni di vendita</h1><p>Venditore: Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia, Italia. Tel. 3315949004, " + ST_EMAIL + ". Creator Desk 1.0, licenza individuale per uso anche professionale. Prezzo totale 29,70 € una tantum. Dopo il pagamento ricevi via email e sulla pagina di conferma un link personale per scaricare il file HTML. Conservane una copia. Richiede computer, browser moderno con JavaScript e memoria locale. Salva periodicamente il backup JSON. Nessun servizio cloud o abbonamento. Puoi usare e condividere i materiali che crei, senza rivendere o distribuire il software. Per i consumatori il termine di recesso è di 14 giorni dalla conclusione del contratto. Con la tua richiesta espressa di esecuzione immediata e la tua accettazione della perdita del diritto, il recesso viene meno all’inizio della fornitura digitale. Fino a quel momento puoi scrivere a " + ST_EMAIL + " indicando nome, ordine, data e volontà di recedere. Resta ferma la garanzia legale di conformità, inclusi i rimedi previsti dalla legge. Per assistenza e reclami contatta il venditore.</p><p>Per problemi tecnici o richieste relative all’ordine, scrivi dall’indirizzo usato per il pagamento indicando la data. Non inviare dati della carta. Per gestire pagamento e consegna utilizziamo Stripe e Brevo. Registriamo i dati necessari all’ordine e all’assistenza separatamente dai dati che inserisci nel gestionale. L’acquisto non ti iscrive alla newsletter.</p></section>")

# Pagina di iscrizione per gli annunci: chiede l'email e apre il calcolatore gratuito (/calcolatore-reel/).
calc_css = """<style>.st-top .st-nav{display:none!important}body.studio .st-top{padding-block:20px}
#cl{overflow:clip;color:#1f1a1c;font:500 18px/1.48 Figtree,sans-serif}
#cl h1,#cl h2,#cl h3{font:850 clamp(32px,3.8vw,56px)/1 Gabarito,sans-serif;letter-spacing:-.043em;margin:0}
#cl h1{font-size:clamp(46px,5.6vw,84px);margin:16px 0 18px}
#cl em{font-style:normal;background:linear-gradient(transparent 25%,#f7a8c8 25% 94%,transparent 94%)}
#cl small{font:600 13px/1.4 'Geist Mono',monospace}
#cl p{margin:0}
.clhero{display:grid;grid-template-columns:1.02fr .98fr;gap:6%;align-items:center;padding-block:36px 72px}.clhero>*{min-width:0}
#cl .lead{max-width:34em}
#cl form{display:flex;flex-wrap:wrap;gap:10px;margin:24px 0 12px}
#cl input[type=email]{flex:1 1 230px;min-width:0;border:2px solid #1f1a1c;border-radius:60px;padding:16px 20px;font:600 17px Figtree,sans-serif;background:#fff;color:#1f1a1c}
#cl button{border:0;cursor:pointer;background:#1f1a1c;color:#fff;border-radius:60px;padding:17px 24px;font:750 17px Gabarito,sans-serif}
#cl button:hover{background:#2b4bf2}#cl .form-msg{flex:1 1 100%;font-weight:700}#cl .form-msg:empty{display:none}
#cl .hint{font-size:14px;line-height:1.45;max-width:44em}
#cl .clsheet{background:#d6f27e;border-radius:32px;padding:26px}
#cl .in{background:#fff;border-radius:20px;padding:18px 20px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
#cl .in label{font-size:14px;font-weight:700;min-width:0;white-space:nowrap}#cl .in input{display:block;width:100%;min-width:0;margin-top:7px;background:#fbf1e6;border:0;border-radius:12px;padding:13px 10px;font:700 21px Gabarito,sans-serif;color:#1f1a1c}
#cl .out{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
#cl .out div{background:#f7a8c8;border-radius:20px;padding:16px 20px;font-size:15px}#cl .out .big{grid-column:1/-1;background:#2b4bf2;color:#fff}
#cl .out b{display:block;font:850 32px/1.1 Gabarito,sans-serif;letter-spacing:-.03em}#cl .out .big b{font-size:clamp(60px,8vw,104px);line-height:.95}
#cl .clsheet .hint{margin-top:14px}
.clwhat{background:#1f1a1c;color:#fff;padding-block:64px}#cl .clwhat h2{color:#fff;margin-bottom:30px}
#cl dl{margin:0}#cl dl div{display:grid;grid-template-columns:.8fr 1.2fr;gap:5%;padding:20px 0;border-top:1px solid #ffffff44}#cl dt{font:800 25px/1.1 Gabarito,sans-serif;letter-spacing:-.025em}#cl dd{margin:0}
#cl .again{display:inline-block;margin-top:26px;background:#d6f27e;color:#1f1a1c;border-radius:60px;padding:17px 24px;font:750 17px Gabarito,sans-serif;text-decoration:none}
@media(max-width:900px){.clhero{grid-template-columns:1fr;gap:34px;padding-block:14px 52px}#cl .clsheet{padding:16px;border-radius:26px}#cl form button{flex:1 1 100%}#cl dl div{grid-template-columns:1fr;gap:6px}#cl .in{padding:14px;gap:9px}#cl .in label{font-size:13px;letter-spacing:-.01em}}
</style>
"""
calc_body = """<div id="cl"><section class="wrap clhero"><div><small>GRATIS · PER CHI FA COLLABORAZIONI</small>
<h1>Un Reel da 250&nbsp;€.<br>Quanto puoi <em>spendere?</em></h1>
<p class="lead">Il calcolatore mette in fila tutte le tue collaborazioni: chi ti deve ancora pagare, quanto hai speso e quanto ti resta dopo aver messo da parte le tasse.</p>
<form data-form="newsletter" data-evento="Lead" data-download="/calcolatore-reel/" data-download-label="Apri il calcolatore" data-no-autodownload data-ok="Fatto! Ti abbiamo mandato anche il link via email." id="iscrizione">
<input type="hidden" name="fonte" value="risorsa-calcolatore-reel"><input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="sr" for="cl-email">La tua email</label><input id="cl-email" name="email" type="email" required placeholder="la-tua@email.it" autocomplete="email"><button type="submit">Ricevi il calcolatore</button><p class="form-msg" role="status"></p></form>
<p class="hint">Lasciando l’email accetti di ricevere le email di Giulia Di Lorenzo, anche commerciali, come quelle su Creator Desk. Ti cancelli con un clic. <a href="/privacy/">Privacy</a></p></div>
<div class="clsheet"><div class="in"><label>Compenso (€)<input type="number" inputmode="decimal" min="0" step="0.01" id="cf" value="250"></label><label>Incassato (€)<input type="number" inputmode="decimal" min="0" step="0.01" id="cp" value="100"></label><label>Spese (€)<input type="number" inputmode="decimal" min="0" step="0.01" id="cc" value="20"></label></div>
<div class="out" aria-live="polite"><div>Da ricevere<b id="r1">150 €</b></div><div>Incassi meno spese<b id="r2">80 €</b></div><div class="big">Oggi puoi spendere<b id="r3">60 €</b></div></div>
<p class="hint">Prova a cambiare le cifre. Qui mettiamo da parte il 25% per tasse e contributi: è un esempio, nel calcolatore scegli tu la percentuale.</p></div></section>
<section class="clwhat"><div class="wrap"><h2>Cosa trovi nel calcolatore</h2>
<dl><div><dt>Tutte le collaborazioni</dt><dd>Una riga per ogni brand: compenso, incassato e spese. Ne aggiungi quante vuoi.</dd></div>
<div><dt>Il totale da ricevere</dt><dd>Vedi subito chi non ha ancora saldato, senza cercare nelle mail.</dd></div>
<div><dt>I tuoi dati restano tuoi</dt><dd>Le cifre restano nel browser che usi. Lo apri da telefono o computer e puoi scaricare la tabella in CSV.</dd></div></dl>
<a class="again" href="#iscrizione">Ricevi il calcolatore gratis</a></div></section></div>
<script>(function(){var g=function(i){return document.getElementById(i)},n=function(i){return Math.max(0,parseFloat(g(i).value)||0)},e=function(v){return (Math.round(v*100)/100).toLocaleString('it-IT')+' €'};
function c(){var f=n('cf'),p=n('cp'),s=p-n('cc');g('r1').textContent=e(Math.max(0,f-p));g('r2').textContent=e(s);g('r3').textContent=e(Math.max(0,s*.75))}
['cf','cp','cc'].forEach(function(i){g(i).addEventListener('input',c)})})();</script>"""
studio_page("/calcolatore/", "Quanto ti resta di un Reel? Calcolatore gratuito per creator | Giulia Di Lorenzo", "Calcolatore gratuito per creator: scopri chi ti deve ancora pagare e quanto ti resta di ogni collaborazione, tolte spese e tasse.", calc_body, extra=calc_css)

# ---- Check-up dei numeri: gratuito, per chi ha già un negozio. I conti stanno in functions/_lib/checkup.js, usati anche dall'email. ----
ck_conti = _re.sub(r"^export ", "", open(os.path.join(os.path.dirname(ROOT.rstrip("/")), "functions", "_lib", "checkup.js"), encoding="utf-8").read(), flags=_re.M)
ck_conti = _re.sub(r"^\s*//.*\n", "", ck_conti, flags=_re.M)
# L'invito finale segue la pagina della consulenza, quando esiste.
ck_cons = globals().get("ST_CONSULENZA", "#contatto")
ck_cons = "/#contatto" if ck_cons.startswith("#") else ck_cons
def ck_campo(i, testo, aiuto="", unita="€", ph="", attr="required"):
    return f'<div class="ck-c"><label for="ck-{i}">{testo}</label><span class="ck-i"><input id="ck-{i}" name="{i}" type="text" inputmode="{"decimal" if unita else "numeric"}" autocomplete="off" placeholder="{ph}" {attr}{f""" aria-describedby="ck-{i}-a" """ if aiuto else ""}>{f"<i>{unita}</i>" if unita else ""}</span>{f"""<small id="ck-{i}-a">{aiuto}</small>""" if aiuto else ""}</div>'
ck_css = """<style>
body.studio.studio main>.ck{padding-top:0}
.ck form{margin:0}
.ck-g{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ck-p{background:#e9e5e2;border-radius:var(--pan);padding:clamp(20px,2.4vw,40px);border:0;margin:0;min-width:0}
.ck-p legend{float:left;width:100%;padding:0;margin:0 0 clamp(18px,2vw,30px);font-size:clamp(25px,2.2vw,36px);letter-spacing:-.045em;line-height:1.05}
.ck-c{clear:both;display:grid;grid-template-columns:minmax(0,1fr) 148px;gap:2px 20px;align-items:center;padding:14px 0;border-top:1px solid #3b343126}
.ck-c label{font-size:18px;line-height:1.25}.ck-c small{font-size:14.5px;line-height:1.35;color:var(--ink-2);grid-column:1}
.ck-i{position:relative;grid-column:2;grid-row:1/3}.ck-c:not(:has(small)) .ck-i{grid-row:1}
.ck-i :is(input,select){width:100%;height:54px;border:0;border-radius:14px;background-color:#fff;color:var(--ink);font-size:20px;padding:0 34px 0 14px;text-align:right;letter-spacing:-.02em}
.ck-i select{font-size:17px;text-align:left;padding:0 34px 0 14px;-webkit-appearance:none;appearance:none;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8' fill='none' stroke='%233B3431' stroke-width='1.6'%3E%3Cpath d='m1 1 5 5 5-5'/%3E%3C/svg%3E") no-repeat right 14px center;text-overflow:ellipsis}.ck-i input::placeholder{color:#a39a95}
.ck-i i{position:absolute;right:14px;top:0;line-height:54px;font-style:normal;color:var(--muted);pointer-events:none}
.ck-i input[aria-invalid=true]{box-shadow:inset 0 0 0 2px #a3402c}
.ck-v{display:flex;flex-wrap:wrap;gap:14px 26px;align-items:center;padding:26px 0 0}.ck-v p{margin:0;font-size:16px;color:var(--ink-2);max-width:34em}
body.studio.studio .ck-v .ck-e{color:#8f3422;font-weight:500}.ck-e:empty{display:none}
body.studio.studio main>.ck-r{width:calc(100% - 24px);margin:0 12px 12px;border-radius:var(--pan);background:var(--cielo);padding-block:clamp(36px,5vw,84px)}
.ck-r[hidden],.ck-dopo[hidden]{display:none!important}
body.studio.studio .ck-r h2:focus-visible{outline:0}
.ck-t{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:20px clamp(32px,6vw,110px);align-items:end}
body.studio.studio .ck-t h2{font-size:clamp(44px,6.4vw,118px);line-height:.95;margin:0;text-transform:lowercase}
.ck-t p{margin:0;font-size:clamp(18px,1.4vw,22px);line-height:1.42}
.ck-note{margin:22px 0 0;padding:0;list-style:none;font-size:16px;color:var(--ink-2);max-width:46em}.ck-note:empty{display:none}
.ck-s{margin-top:clamp(36px,5vw,76px)}
body.studio.studio .ck-r h3{font-size:clamp(21px,1.7vw,27px);margin:0 0 16px}
.ck-b{display:flex;gap:3px;height:clamp(92px,9vw,140px)}.ck-b i{display:block;min-width:0;border-radius:12px;flex:0 1 auto;transition:flex-grow .4s}
.ck-iva{background:#fff9}.ck-pro{background:#c9aa9c}.ck-spe{background:#a9786a}.ck-mar{background:var(--vino)}
.ck-l{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px 20px;margin:18px 0 0;padding:0;list-style:none;font-size:16px}
.ck-l li{display:grid;grid-template-columns:14px 1fr;gap:0 10px;align-items:baseline}.ck-l i{width:14px;height:14px;border-radius:5px;align-self:center}
.ck-l b{grid-column:2;font-weight:400;font-size:25px;letter-spacing:-.04em}
.ck-n{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-bottom:0}
.ck-n div{background:#f3f1ef;border-radius:var(--pan);padding:clamp(18px,1.8vw,30px);display:flex;flex-direction:column;gap:10px}
body.studio.studio .ck-n dt{font-weight:400;font-size:17px;letter-spacing:-.015em}.ck-n dd{margin:0;font-size:15.5px;line-height:1.4;color:var(--ink-2)}
.ck-n .ck-x{font-size:clamp(44px,5vw,86px);line-height:.95;letter-spacing:-.065em;color:var(--ink);white-space:nowrap;order:0}
.ck-vis{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:24px clamp(32px,6vw,110px);align-items:center}
.ck-q{display:grid;gap:14px}.ck-q p{margin:0;display:grid;gap:6px;font-size:16px}.ck-q p span{display:flex;justify-content:space-between;gap:12px}.ck-q p i{display:block;height:34px;border-radius:10px;min-width:4px;transition:width .4s}
.ck-cl{display:flex;align-items:center;justify-content:space-between;gap:16px}.ck-cl label{font-size:18px;line-height:1.3}.ck-cl .ck-i{flex:0 0 124px}.ck-vis small{display:block;margin-top:12px;font-size:15px;line-height:1.4;color:var(--ink-2)}
.ck-d{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px clamp(20px,3vw,50px);margin:0;padding:0;list-style:none}.ck-d li{border-top:1px solid #3b343159;padding-top:14px;font-size:17.5px;line-height:1.42}
body.studio.studio main>.ck-dopo>.wrap{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding-inline:12px}
.ck-m,.ck-o{border-radius:var(--pan);padding:clamp(22px,2.8vw,48px);display:flex;flex-direction:column;align-items:flex-start;gap:16px}
.ck-m{background:#e9e5e2}.ck-o{background:var(--vino);color:#fff;justify-content:space-between}
body.studio.studio .ck-dopo h2{font-size:clamp(32px,3.3vw,56px);margin:0;text-transform:lowercase}.ck-dopo p{margin:0;font-size:17px;line-height:1.45;max-width:32em}
body.studio.studio .ck-o .btn{background:#fff;color:var(--ink)}
.ck-m form{width:100%;display:grid;gap:14px;margin:0}.ck-m .field{font-weight:400;font-size:16px}
body.studio.studio .ck-m .field input{border:0;box-shadow:none;border-radius:14px;min-height:54px;font-size:18px}
.ck-m .check{font-size:16px;line-height:1.4}.ck-m .form-msg{font-weight:500}.ck-m .form-msg:empty{display:none}.ck-m .btn{justify-self:start}.ck-m small{font-size:14.5px;line-height:1.4;color:var(--ink-2)}
body.studio.studio .ck-come>h2{grid-row:1/30}
.ck-come details p{max-width:42em}
@media(max-width:860px){.ck-g,.ck-t,.ck-vis,body.studio.studio main>.ck-dopo>.wrap,.ck-n,.ck-d{grid-template-columns:minmax(0,1fr)}.ck-l{grid-template-columns:1fr 1fr}
body.studio.studio main>.ck .wrap,body.studio.studio main>.ck-dopo .wrap{padding-inline:8px}body.studio.studio main>.ck-r{width:calc(100% - 16px);margin:0 8px 8px}.ck-v{padding-inline:10px}
.ck-n div{display:grid;gap:6px}.ck-c{grid-template-columns:minmax(0,1fr) 128px;gap:2px 14px}.ck-c label{font-size:17px}.ck-o{min-height:300px}}
@media(prefers-reduced-motion:reduce){.ck-b i,.ck-q i{transition:none}}
</style>
"""
ck_js = """<script>(function(){
""" + ck_conti + """
var g=function(i){return document.getElementById(i)},f=g('ck-f'),visto=false,contato=false,campi=['prezzo','prodotto','spedizione','visite','ordini','ads'];
function leggi(){var d={iva:Number(g('ck-iva').value),clic:ckNumero(g('ck-clic').value)};campi.forEach(function(k){var v=g('ck-'+k).value.trim();d[k]=k==='ads'&&!v?0:ckNumero(v)});return d}
function lista(el,voci){el.textContent='';voci.forEach(function(v){var li=document.createElement('li');li.textContent=v;el.appendChild(li)})}
function errore(x){campi.concat('clic').forEach(function(k){g('ck-'+k).removeAttribute('aria-invalid')});g('ck-err').textContent=g('ck-err2').textContent='';
if(x){(x.campo==='clic'?g('ck-err2'):g('ck-err')).textContent=x.testo;if(x.campo!=='iva')g('ck-'+x.campo).setAttribute('aria-invalid','true')}}
function mostra(){var d=leggi(),r=ckConti(d);errore(r.errore);if(r.errore)return r;
var t=ckTesti(r),e=ckEuro,pos=r.margine>0;
g('ck-h').textContent=t.titolo;g('ck-perche').textContent=t.perche;lista(g('ck-note'),t.note);lista(g('ck-passi'),t.passi);
[['iva',r.iva],['pro',d.prodotto],['spe',d.spedizione],['mar',Math.max(0,r.margine)]].forEach(function(x){g('ck-b-'+x[0]).style.flexGrow=x[1];g('ck-b-'+x[0]).style.display=x[1]>0?'':'none';g('ck-l-'+x[0]).textContent=e(x[0]==='mar'?r.margine:x[1])});
g('ck-cpa').textContent=pos?e(r.margine):'0 €';g('ck-cpa-t').textContent=pos?'Con questa cifra vai in pari sul primo ordine. Per guadagnare devi spendere meno.':'Il primo ordine non lascia spazio per la pubblicità.';
g('ck-roas').textContent=pos?ckRoas(r.roas):'n.d.';g('ck-roas-t').textContent=pos?'Gli euro di vendite che servono per ogni euro di annunci, se la piattaforma conta gli ordini IVA inclusa'+(d.iva?'. Senza IVA diventa '+ckRoas(r.roasNetto)+'.':'.')+' Spesso si chiama ROAS.':'Con un margine a zero o negativo non c’è una resa che basti.';
g('ck-cr').textContent=d.visite?ckCento(r.quota):'n.d.';g('ck-cr-t').textContent=!d.visite?'Servono le visite del mese per calcolarlo.':r.serve?'Per andare in pari con gli annunci ne servirebbero '+ckCento(r.serve)+', con clic da '+e(r.clic)+'.':'È il tasso di conversione del tuo negozio.';
var mx=Math.max(r.visita||0,r.clic);g('ck-vis').hidden=!pos||!d.visite;g('ck-q1').textContent=e(r.visita||0);g('ck-q2').textContent=e(r.clic);g('ck-w1').style.width=(r.visita||0)/mx*100+'%';g('ck-w2').style.width=r.clic/mx*100+'%';
g('ck-mese').textContent=d.ordini||d.ads?(r.resta<0?'Nel mese, tolti i costi degli ordini e la pubblicità, mancano '+e(-r.resta):'Nel mese, tolti i costi degli ordini e la pubblicità, restano '+e(r.resta))+', prima di tasse e spese fisse.':'';
g('ck-r').hidden=g('ck-dopo').hidden=false;visto=true;return r}
f.addEventListener('submit',function(ev){ev.preventDefault();var r=mostra();if(r.errore){g(r.errore.campo==='clic'?'ck-clic':'ck-'+r.errore.campo).focus();return}
if(!contato){contato=true;if(window.fbq)fbq('trackCustom','CheckupRisultato');if(window.gtag)gtag('event','checkup_risultato')}
g('ck-h').focus({preventScroll:true});g('ck-r').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})});
f.addEventListener('input',function(){if(visto)mostra()});g('ck-clic').addEventListener('input',mostra);
var m=g('ck-mail'),msg=m.querySelector('.form-msg'),b=m.querySelector('button');
m.addEventListener('submit',function(ev){ev.preventDefault();if(!m.checkValidity()){m.reportValidity();return}
if(mostra().errore){msg.textContent='C’è un numero da ricontrollare qui sopra.';return}
var d=leggi();new FormData(m).forEach(function(v,k){d[k]=v});d.lumen_vuoto='';b.disabled=true;msg.textContent='Invio in corso…';
fetch('/api/checkup',{method:'POST',headers:{'content-type':'application/json',Accept:'application/json'},body:JSON.stringify(d)}).then(function(r){return r.json().catch(function(){return{}}).then(function(x){if(!r.ok||!x.ok)throw x;return x})})
.then(function(){msg.textContent='Fatto, il riepilogo è in arrivo. Se non lo vedi, guarda anche nello spam.'+(d.condividi?' Ho ricevuto anche i tuoi numeri.':'');if(window.lumenTrack)lumenTrack('Lead',{content_name:'checkup'});m.reset()})
.catch(function(x){msg.textContent=x&&x.errore||'L’invio non è riuscito. Riprova tra poco, il risultato resta qui sopra.'}).then(function(){b.disabled=false})});
})();</script>"""
ck_faq = [("Perché proprio sito, margine o campagne?", f"Confronto due cifre: quanto ti può costare al massimo una visita e quanto costa un clic. Se la prima è più alta, c’è spazio per le campagne. Se è più bassa, guardo quanti ordini ogni 100 visite servirebbero per andare in pari: fino a 3 proverei a migliorare il sito, oltre 3 lavorerei prima sul margine."),
          ("Perché la soglia è di 3 ordini ogni 100 visite?", "È una scelta mia, basata su un dato. Secondo Littledata, <a href=\"https://www.shopify.com/blog/ecommerce-benchmarks\" rel=\"noopener\">citata da Shopify</a> a novembre 2026, i negozi Shopify ricevono in media 1,3 ordini ogni 100 visite e solo uno su cinque arriva a 2,8. Nel tuo settore può essere diverso."),
          ("Cosa resta fuori dal conto?", "Resi, tasse, affitti, abbonamenti e il tuo tempo. Resta fuori anche chi compra più di una volta: se i tuoi clienti tornano, puoi permetterti di spendere di più per il primo ordine. E chi arriva da un annuncio può comprare meno di chi ti conosce già."),
          ("Chi vede i miei numeri?", "Il conto si fa nel tuo browser. I numeri partono solo se chiedi il riepilogo via email, e io li vedo solo se spunti la casella per condividerli. Trovi i dettagli nella <a href=\"/privacy/\">privacy policy</a>.")]
ck_body = f"""<section class="wrap pg-testa"><h1 class="h">I conti del tuo negozio</h1>
<p class="lead">Un check-up gratuito per chi vende online. Con i numeri di un mese vedi quanto puoi spendere per un cliente, quanto deve rendere la pubblicità e da dove conviene partire. Bastano un paio di minuti e il risultato appare subito.</p>
<p style="margin:18px 0 0;font-size:17px">Non hai ancora un negozio? Parti dai <a href="/articoli/aprire-negozio-online-conti/">conti da fare prima di aprire</a>.</p></section>
<section class="ck"><div class="wrap"><form id="ck-f" novalidate><div class="ck-g">
<fieldset class="ck-p"><legend>Un ordine medio</legend>
{ck_campo("prezzo", "Quanto paga il cliente", "IVA inclusa, senza la spedizione", ph="48,80")}
<div class="ck-c"><label for="ck-iva">IVA sui tuoi prodotti</label><span class="ck-i"><select id="ck-iva" name="iva"><option value="22">22%</option><option value="10">10%</option><option value="5">5%</option><option value="4">4%</option><option value="0">Non la applico</option></select></span><small>«Non la applico» se sei in regime forfettario</small></div>
{ck_campo("prodotto", "Quanto costano a te i prodotti", "Senza IVA, se la detrai", ph="14,00")}
{ck_campo("spedizione", "Spedizione, imballo, commissioni", "Solo la parte che paghi tu", ph="8,00")}
</fieldset>
<fieldset class="ck-p"><legend>L’ultimo mese</legend>
{ck_campo("visite", "Visite al negozio", "Su Shopify si chiamano sessioni", unita="", ph="2.000")}
{ck_campo("ordini", "Ordini ricevuti", "Dello stesso mese", unita="", ph="24")}
{ck_campo("ads", "Spesa in pubblicità", "Lascia vuoto se non ne hai fatta", ph="0", attr="")}
</fieldset></div>
<div class="ck-v"><button class="btn btn-ink" type="submit">Guarda il risultato</button><p>I numeri restano nel tuo browser finché non decidi di inviarli.</p><p class="ck-e" id="ck-err" role="alert"></p></div>
</form></div></section>

<section class="ck-r" id="ck-r" hidden><div class="wrap">
<div class="ck-t"><h2 id="ck-h" tabindex="-1"></h2><p id="ck-perche"></p></div>
<ul class="ck-note" id="ck-note"></ul>
<div class="ck-s"><h3>Dove va a finire un ordine</h3>
<div class="ck-b" aria-hidden="true"><i class="ck-iva" id="ck-b-iva"></i><i class="ck-pro" id="ck-b-pro"></i><i class="ck-spe" id="ck-b-spe"></i><i class="ck-mar" id="ck-b-mar"></i></div>
<ul class="ck-l"><li><i class="ck-iva"></i>IVA<b id="ck-l-iva"></b></li><li><i class="ck-pro"></i>Prodotti<b id="ck-l-pro"></b></li><li><i class="ck-spe"></i>Spedizione e commissioni<b id="ck-l-spe"></b></li><li><i class="ck-mar"></i>Quello che resta<b id="ck-l-mar"></b></li></ul></div>
<dl class="ck-n ck-s"><div><dt>Spesa massima per un cliente</dt><dd class="ck-x" id="ck-cpa"></dd><dd id="ck-cpa-t"></dd></div>
<div><dt>Resa minima della pubblicità</dt><dd class="ck-x" id="ck-roas"></dd><dd id="ck-roas-t"></dd></div>
<div><dt>Ordini ogni 100 visite</dt><dd class="ck-x" id="ck-cr"></dd><dd id="ck-cr-t"></dd></div></dl>
<div class="ck-vis ck-s" id="ck-vis"><div><h3>Una visita, tra valore e costo</h3><div class="ck-q"><p><span>Quanto ti può costare al massimo <b id="ck-q1"></b></span><i class="ck-mar" id="ck-w1"></i></p><p><span>Quanto costa <b id="ck-q2"></b></span><i class="ck-spe" id="ck-w2"></i></p></div></div>
<div><div class="ck-cl"><label for="ck-clic">Costo di un clic sui tuoi annunci</label><span class="ck-i"><input id="ck-clic" type="text" inputmode="decimal" autocomplete="off" value="0,50" aria-describedby="ck-clic-a"><i>€</i></span></div><small id="ck-clic-a">0,50 € è solo un’ipotesi. Se hai già fatto campagne, metti il tuo: lo trovi alla voce CPC.</small><p class="ck-e" id="ck-err2" role="alert"></p></div></div>
<div class="ck-s"><h3>Tre cose da cui cominciare</h3><ol class="ck-d" id="ck-passi"></ol><p id="ck-mese" style="margin:28px 0 0;color:var(--ink-2)"></p></div>
</div></section>

<section class="ck-dopo" id="ck-dopo" hidden style="padding-top:0"><div class="wrap">
<div class="ck-m"><h2 class="h">Vuoi tenerlo?</h2><p>Ti mando il riepilogo via email, con tutti i passaggi del conto e cosa cambierebbe con piccoli miglioramenti.</p>
<form id="ck-mail" novalidate><input type="text" name="lumen_vuoto" tabindex="-1" autocomplete="off" class="sr" aria-hidden="true">
<label class="field">La tua email<input name="email" type="email" required autocomplete="email"></label>
<label class="field">Il tuo sito, se vuoi<input name="sito" autocomplete="url" maxlength="200"></label>
<label class="check"><input type="checkbox" name="condividi" value="si"><span>Condivido i miei numeri con Giulia Di Lorenzo, che può ricontattarmi per parlarne (facoltativo).</span></label>
<label class="check"><input type="checkbox" name="marketing" value="si"><span>Accetto di ricevere email da Giulia Di Lorenzo, anche commerciali (facoltativo).</span></label>
<button class="btn btn-ink" type="submit">Mandami il riepilogo</button><p class="form-msg" role="status"></p>
<small>Senza caselle spuntate uso l’email solo per questo invio. <a href="/privacy/">Privacy</a></small></form></div>
<div class="ck-o"><h2 class="h">Se vuoi, li guardiamo insieme</h2><div style="display:grid;gap:22px;justify-items:start"><p>Un numero dice dove guardare, il motivo spesso sta nel negozio. Se ti va, partiamo da qui e vediamo cosa si può migliorare.</p><a class="btn" href="{ck_cons}">{"Scrivimi" if ck_cons == "/#contatto" else "Prenota un’ora con me"}</a></div></div>
</div></section>

<section class="wrap st-faq ck-come"><h2 class="h h-l">Come leggo questi numeri</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in ck_faq)}</section>
{ck_js}"""
studio_page("/check-up/", "Check-up gratuito dei numeri del tuo e-commerce | Giulia Di Lorenzo", "Quanto puoi spendere per un cliente e quanto deve rendere la pubblicità? Inserisci i numeri di un mese e scopri se partire da sito, margine o campagne.", ck_body, extra=ck_css)

# ---- Articoli: guide per chi ha un negozio Shopify. Per aggiungerne una basta un elemento in st_articoli. ----
# Regole: esempi inventati e dichiarati, fonti collegate nel testo, obiettivo "vendere di più" e mai una promessa.
ar_conta = '''<figure class="ar-conta" id="conta">
<figcaption><b>Dove si fermano, su 100 visite</b><span>Questi sono numeri inventati: metti i tuoi. Restano nel tuo browser.</span></figcaption>
<div class="ar-in"><label>Visite<input id="ac-v" type="number" inputmode="numeric" min="0" value="1000"></label><label>Con aggiunta al carrello<input id="ac-c" type="number" inputmode="numeric" min="0" value="60"></label><label>Arrivate al pagamento<input id="ac-p" type="number" inputmode="numeric" min="0" value="32"></label><label>Ordini<input id="ac-o" type="number" inputmode="numeric" min="0" value="14"></label></div>
<div class="ar-punti" id="ac-d" aria-hidden="true">''' + "".join(f'<i class="{"o" if n < 1 else "p" if n < 3 else "c" if n < 6 else ""}"></i>' for n in range(100)) + '''</div>
<ul class="ar-leg" aria-live="polite"><li class="c"><b id="ac-1">6 su 100</b> visite riempiono il carrello</li><li class="p"><b id="ac-2">53 su 100</b> carrelli arrivano al pagamento</li><li class="o"><b id="ac-3">44 su 100</b> pagamenti iniziati diventano ordini</li></ul>
<p class="ar-nota" id="ac-n">In tutto, 1,4 ordini ogni 100 visite.</p>
</figure>
<script>(function(){var g=function(i){return document.getElementById(i)},v=function(i){return Math.max(0,parseFloat(g(i).value)||0)},d=g('ac-d').children,
q=function(a,b){if(!b)return 'n.d.';var x=a/b*100;return x.toLocaleString('it-IT',{maximumFractionDigits:x<10?1:0})+' su 100'};
function c(){var V=v('ac-v'),C=v('ac-c'),P=v('ac-p'),O=v('ac-o');g('ac-1').textContent=q(C,V);g('ac-2').textContent=q(P,C);g('ac-3').textContent=q(O,P);
var ok=V>0&&C<=V&&P<=C&&O<=P,r=function(x){return ok?Math.round(x/V*100):0};
for(var i=0;i<100;i++)d[i].className=i<r(O)?'o':i<r(P)?'p':i<r(C)?'c':'';
g('ac-n').textContent=!ok?'Ricontrolla i numeri: di solito ogni passaggio è più piccolo di quello prima.':'In tutto, '+(O/V*100).toLocaleString('it-IT',{maximumFractionDigits:1})+' ordini ogni 100 visite.'+(O<10?' Con così pochi ordini le percentuali cambiano molto da un mese all’altro: prendile come un indizio.':'')}
['ac-v','ac-c','ac-p','ac-o'].forEach(function(i){g(i).addEventListener('input',c)})})();</script>'''
ar_scontrino = '''<figure class="ar-scon"><div><p><span>Candela al fico, 180 g</span><span>24,00 €</span></p><p class="s"><span>Spedizione</span><span>7,90 €</span></p><p class="t"><b>Totale</b><b>31,90 €</b></p></div>
<figcaption>Per chi compra, la candela è passata da 24 a quasi 32 €. Se lo scopre solo qui, sembra un aumento di un terzo. Esempio inventato.</figcaption></figure>'''
ar_motivi = '''<figure class="ar-mot"><figcaption><b>Perché lasciano il pagamento a metà</b></figcaption><ul>''' + "".join(
    f'<li style="--q:{q / 40 * 100:.0f}%"><span>{t}</span><b>{q}%</b></li>' for t, q in [("Costi in più troppo alti: spedizione, tasse, commissioni", 40), ("Consegna troppo lenta", 20), ("Poca fiducia nel lasciare i dati della carta", 19), ("Obbligo di creare un account", 18), ("Pagamento lungo o complicato", 17), ("Errori o blocchi del sito", 17), ("Condizioni di reso poco convincenti", 13), ("Totale non chiaro fin dall’inizio", 12)]) + '''</ul>
<p class="ar-nota">Fonte: <a href="https://baymard.com/lists/cart-abandonment-rate" rel="noopener">Baymard Institute</a>, consumatori negli Stati Uniti, più risposte possibili. È escluso chi stava solo guardando. In Italia le quote possono essere diverse.</p></figure>'''
ar_tazza = '''<figure class="ar-pd"><div><p class="ar-k">Prima</p><h3>TAZZA CERAMICA ARTIGIANALE FATTA A MANO BLU IDEA REGALO</h3><p>Splendida tazza in ceramica di altissima qualità, realizzata con cura e passione. Perfetta per ogni occasione, renderà unici i tuoi momenti di relax. Un must have per gli amanti del bello.</p></div>
<div class="d"><p class="ar-k">Dopo</p><h3>Tazza blu da colazione, 350 ml</h3><p>Ci sta un cappuccino abbondante, e il manico è largo abbastanza per tre dita.</p><ul><li>Alta 9 cm, larga 10</li><li>Va in lavastoviglie e in microonde</li><li>Tornita a mano: il blu cambia un po’ da una tazza all’altra</li><li>Spedizione 5,90 €, arriva in 2 o 3 giorni in una scatola rinforzata</li><li>Se arriva rotta, mandaci una foto e la sostituiamo</li></ul></div>
<figcaption>Prodotto e testi inventati.</figcaption></figure>'''
ar_grembiule = '''<figure class="ar-scon"><div>''' + "".join(f"<p><span>{t}</span><span>{c}</span></p>" for t, c in [("Grembiule in lino, IVA inclusa", "42,00 €"), ("IVA al 22%", "− 7,57 €"), ("Tessuto e cucitura", "− 13,00 €"), ("Scatola", "− 1,00 €"), ("Spedizione, la parte che paghi tu", "− 4,00 €"), ("Commissione sul pagamento", "− 1,00 €"), ("Da parte per resi e pacchi persi", "− 0,50 €")]) + '''<p class="t"><b>Resta</b><b>14,93 €</b></p></div>
<figcaption>Di 42 € ne restano quasi 15, e non sono ancora un guadagno: devono coprire le spese fisse, il tuo tempo e la pubblicità. Esempio inventato.</figcaption></figure>'''
ar_apri = '''<figure class="ar-conta">
<figcaption><b>Quanti ordini ti servono ogni mese</b><span>I numeri sono quelli dell’esempio: metti i tuoi. Restano nel tuo browser.</span></figcaption>
<div class="ar-in"><label>Ordine medio, IVA inclusa (€)<input id="ao-p" type="number" inputmode="decimal" min="0" step="any" value="42"></label><label>IVA (%), 0 se non la applichi<input id="ao-i" type="number" inputmode="decimal" min="0" step="any" value="22"></label><label>Costi per ordine (€)<input id="ao-c" type="number" inputmode="decimal" min="0" step="any" value="19.5"></label><label>Spese fisse e tempo, al mese (€)<input id="ao-f" type="number" inputmode="decimal" min="0" step="any" value="280"></label></div>
<ul class="ar-leg" aria-live="polite"><li><b id="ao-1">14,93 €</b> restano da ogni ordine</li><li class="p"><b id="ao-2">19 ordini</b> al mese per coprire spese e tempo</li><li class="c"><b id="ao-3">circa 1.500 visite</b> al mese per riceverli, con 1,3 ordini ogni 100</li></ul>
<p class="ar-nota" id="ao-n">La pubblicità non è ancora compresa.</p>
</figure>
<script>(function(){var g=function(i){return document.getElementById(i)},v=function(i){return Math.max(0,parseFloat(g(i).value)||0)},n=function(x,d){return x.toLocaleString('it-IT',{useGrouping:'always',minimumFractionDigits:d,maximumFractionDigits:d})};
function c(){var r=Math.round((v('ao-p')/(1+v('ao-i')/100)-v('ao-c'))*100)/100,ok=r>0,o=ok?Math.ceil(v('ao-f')/r):0;
g('ao-1').textContent=n(r,2)+' €';g('ao-2').textContent=ok?n(o,0)+(o===1?' ordine':' ordini'):'n.d.';g('ao-3').textContent=ok?'circa '+n(Math.ceil(o/.013/100)*100,0)+' visite':'n.d.';
g('ao-n').textContent=ok?'La pubblicità non è ancora compresa.':'Così ogni ordine è in perdita: prima di aprire conviene rivedere prezzo, costi o spedizione.'}
['ao-p','ao-i','ao-c','ao-f'].forEach(function(i){g(i).addEventListener('input',c)})})();</script>'''
ar_contati = '''<figure class="ar-mot"><figcaption><b>Gli ordini dello stesso mese</b></figcaption><ul><li style="--q:100%"><span>Ricevuti dal negozio</span><b>40</b></li><li style="--q:77.5%"><span>Visti da Analytics</span><b>31</b></li></ul>
<p class="ar-nota">Esempio inventato. La differenza cambia da un sito all’altro.</p></figure>'''
st_articoli = [
 dict(slug="shopify-visite-ma-nessuna-vendita", data="2026-12-29", data_it="29 dicembre 2026",
  titolo="Il negozio Shopify riceve visite ma non vende: cosa controllare",
  seo="Shopify: visite ma nessuna vendita, cosa controllare",
  desc="Come capire dove si fermano i visitatori del tuo negozio Shopify: quali numeri guardare, quante visite servono e cosa sistemare per primo.",
  lead="Prima di cambiare tema o spendere di più in pubblicità, conviene capire in quale punto le persone se ne vanno. I dati per farlo li hai già.",
  testo=f'''<h2>Le visite sono abbastanza per giudicare?</h2>
<p>Se il negozio ha ricevuto 80 visite e nessun ordine, può essere un problema del sito oppure solo un caso. Facciamo finta che il tuo negozio funzioni discretamente e venda a 2 visitatori su 100. Anche così, ogni tanto resteresti a zero:</p>
<table class="ar-tab"><thead><tr><th scope="col">Visite ricevute</th><th scope="col">Probabilità di zero ordini</th></tr></thead><tbody><tr><td>50</td><td>36%</td></tr><tr><td>100</td><td>13%</td></tr><tr><td>200</td><td>2%</td></tr><tr><td>300</td><td>meno dell’1%</td></tr></tbody></table>
<p class="ar-nota">Calcolo teorico, con visite indipendenti tra loro e un tasso di conversione del 2% scelto come ipotesi.</p>
<p>Sotto le 100 visite, quindi, è presto per trarre conclusioni. Dopo 300 visite di persone davvero interessate e zero ordini, è molto probabile che ci sia qualcosa da sistemare.</p>
<p>Togli dal conto le tue visite, quelle di amici e parenti e quelle che arrivano da paesi in cui non spedisci.</p>

<h2>Trova il punto in cui si fermano</h2>
<p>In Shopify apri <strong>Analisi</strong>, poi <strong>Report</strong>, e cerca <strong>Dettaglio del tasso di conversione</strong>. Trovi quattro numeri: tutte le sessioni, quelle con un’aggiunta al carrello, quelle arrivate al check-out e quelle concluse con un acquisto. Cosa conta ogni voce è spiegato nella <a href="https://help.shopify.com/it/manual/reports-and-analytics/shopify-reports/report-types/default-reports/behaviour-reports" rel="noopener">guida di Shopify ai report</a>. Scegli gli ultimi 30 giorni, o 90 se le visite sono poche, e copiali qui.</p>
{ar_conta}
<p>Che molte visite non arrivino al carrello è normale: tanti stanno solo guardando. Il confronto più utile è con il tuo mese scorso, più che con le medie trovate in rete, che mescolano negozi, prezzi e paesi molto diversi.</p>

<h2>Se quasi nessuno riempie il carrello</h2>
<p>Il problema è prima del pagamento: nella pagina prodotto, nel prezzo o nel tipo di persone che arrivano. Controlla in quest’ordine.</p>
<ol><li><strong>Chi arriva.</strong> Nel report «Sessioni per landing page» guarda da quale pagina entrano. Se un annuncio parla di un prodotto e porta alla home, chi clicca deve ricominciare a cercare.</li>
<li><strong>Il primo schermo.</strong> Apri la pagina dal telefono e non scorrere. Si capisce cos’è, quanto costa, quando arriva e dove si compra?</li>
<li><strong>La domanda più frequente.</strong> Cerca nei messaggi dei clienti quella che ti fanno sempre: misure, compatibilità, lavaggio. Se la risposta non è vicino al pulsante, chi non ti scrive se ne va con il dubbio.</li>
<li><strong>Il prezzo.</strong> Cerca lo stesso prodotto come farebbe un cliente. Se altrove costa meno, la pagina deve spiegare che cosa hai in più.</li></ol>
<p>Per riscrivere la pagina puoi partire dalla guida su <a href="/articoli/scheda-prodotto-cosa-scrivere/">cosa scrivere in una scheda prodotto</a>.</p>

<h2>Se riempiono il carrello ma non arrivano al pagamento</h2>
<p>Qui di solito stanno facendo i conti. Aggiungi un prodotto al carrello e verifica se si legge quanto costa la spedizione, quanto manca a quella gratuita e quando arriva il pacco. Se trovi solo «spese calcolate al check-out», la risposta che cercano non c’è ancora.</p>
<p>Prova anche a togliere un prodotto, cambiare la quantità e tornare indietro. Una finestra che copre il pulsante, o un’app che ne apre un’altra, sul computer si nota appena e sul telefono può bloccare tutto.</p>

<h2>Se arrivano al pagamento e si fermano lì</h2>
<p>Chi è arrivato fin qui voleva comprare, quindi è il punto da guardare con più urgenza. Le cause vanno da un costo inatteso a una carta rifiutata, e Shopify in parte te le mostra. Ne parlo in <a href="/articoli/carrelli-abbandonati-shopify/">carrelli abbandonati su Shopify</a>.</p>
<p>Se i pagamenti iniziati sono parecchi e gli ordini zero, fai subito un acquisto vero dal telefono, con la connessione dati e senza essere collegato al tuo account. Poi annullalo e rimborsati: il gestore dei pagamenti potrebbe trattenere una commissione. La <a href="https://help.shopify.com/it/manual/checkout-settings/test-orders" rel="noopener">modalità di prova</a> estesa a tutto il negozio, invece, blocca gli ordini dei clienti finché resta accesa.</p>

<h2>Da dove cominciare</h2>
<p>Scegli il passaggio in cui ne perdi di più rispetto a prima, cambia una cosa sola e segnati la data. Dopo qualche settimana, con un numero di visite simile, riguarda gli stessi quattro numeri. Se cambi tema, prezzi e annunci nello stesso giorno non saprai mai quale dei tre ha funzionato.</p>
<p>E finché non hai trovato il punto, non aumentare la pubblicità: porterebbe altre persone a fermarsi dove si fermano adesso. Per capire se conviene partire dal sito, dal margine o dalle campagne puoi usare il <a href="/check-up/">check-up gratuito</a>.</p>'''),
 dict(slug="carrelli-abbandonati-shopify", data="2026-12-29", data_it="29 dicembre 2026",
  titolo="Carrelli abbandonati su Shopify: perché succede e cosa sistemare",
  seo="Carrelli abbandonati su Shopify: cause e cosa fare",
  desc="Aggiungono al carrello ma non comprano? Dove vedere i check-out abbandonati su Shopify, come leggerli e cosa sistemare prima delle email.",
  lead="Mettono il prodotto nel carrello, magari lasciano anche l’email, e poi non concludono. Una parte è inevitabile. Il resto spesso si può leggere, e correggere.",
  testo=f'''<h2>Quanto è normale perderli</h2>
<p>La media di 50 studi raccolti dal <a href="https://baymard.com/lists/cart-abandonment-rate" rel="noopener">Baymard Institute</a> dice che circa 70 carrelli su 100 non diventano un ordine. Molti non sono clienti persi: negli Stati Uniti il 42% dice di aver lasciato un carrello perché stava solo guardando.</p>
<p>Portare l’abbandono a zero, quindi, non è un obiettivo. Lo è togliere gli ostacoli a chi aveva già deciso di comprare.</p>

<h2>Carrello e check‑out abbandonato sono due cose diverse</h2>
<p>Shopify chiama <strong>check-out abbandonato</strong> quello di chi ha già scritto l’email e dopo più di 10 minuti non ha pagato. Chi si ferma prima, nel carrello, in quell’elenco non c’è.</p>
<p>La differenza serve a capire dove lavorare. Se si fermano nel carrello, guarda costi, tempi di consegna e pagina. Se hanno già lasciato l’email, guarda pagamento, spedizione e fiducia.</p>

<h2>Leggi gli ultimi dieci, uno per uno</h2>
<p>Vai in <strong>Ordini</strong>, poi <strong>Check-out abbandonati</strong>. Aprine dieci e scorri fino alla <strong>Cronologia</strong>, dove compaiono gli eventi di pagamento. Shopify sta aggiornando questa sezione, quindi nel tuo negozio alcune voci possono avere un altro nome. Per ognuno segna tre cose:</p>
<ul><li>ha provato a pagare, e il pagamento è stato rifiutato?</li><li>dove si trova, e quanto gli costava la spedizione?</li><li>cosa c’era nel carrello, e per quale importo?</li></ul>
<p>Dieci casi non fanno una statistica, ma se sette hanno lo stesso prodotto o la stessa regione hai già una pista. Fallo ogni mese: Shopify <a href="https://help.shopify.com/it/manual/promoting-marketing/create-marketing/abandoned-checkouts" rel="noopener">elimina quelli più vecchi di tre mesi</a>.</p>

<h2>Le cause più frequenti</h2>
{ar_motivi}
<p>Al primo posto ci sono i costi che si aggiungono al prezzo, e per un piccolo negozio di solito vuol dire spedizione.</p>

<h2>La spedizione va detta prima</h2>
{ar_scontrino}
<p>Non sempre puoi abbassarla, ma puoi scriverla prima: sotto il prezzo nella pagina prodotto, e di nuovo nel carrello. Basta una riga come «Spedizione 7,90 €, gratis da 60 €. Arriva in 2 o 3 giorni».</p>
<p>C’è anche una ragione legale. Il <a href="https://www.brocardi.it/codice-del-consumo/parte-iii/titolo-iii/capo-i/sezione-ii/art49.html" rel="noopener">Codice del consumo, articolo 49</a>, chiede di informare sulle spese di consegna prima dell’acquisto, e se non lo fai il cliente non è tenuto a pagarle. Per il tuo caso specifico, chiedi a un consulente.</p>
<p>Prima di regalare la spedizione fai il conto sul margine, anche con il <a href="/check-up/">check-up gratuito</a>. Una soglia poco sopra il tuo ordine medio può avere senso, ma solo se l’ordine più grande copre davvero il costo del corriere.</p>

<h2>Poi controlla queste quattro cose</h2>
<ul><li><strong>Account obbligatorio.</strong> Nelle impostazioni del check-out verifica che si possa comprare senza doversi registrare.</li>
<li><strong>Metodi di pagamento.</strong> Prova dal telefono quelli che i tuoi clienti si aspettano, per esempio PayPal, e controlla che funzionino davvero.</li>
<li><strong>Resi e contatti.</strong> Devono essere chiari prima del pagamento, con un indirizzo email a cui risponde una persona.</li>
<li><strong>Codice sconto.</strong> Se la casella è in vista e nessuno ha un codice, qualcuno uscirà a cercarlo.</li></ul>
<p>Tieni presente che, con i piani Shopify normali, la pagina di pagamento si modifica solo in parte: logo, colori, caratteri e alcune impostazioni. Quasi tutto il lavoro si fa nelle pagine prima.</p>

<h2>L’email di recupero viene dopo</h2>
<p>Shopify può mandare da solo un’email a chi ha lasciato il check-out a metà. Funziona meglio quando risponde a un dubbio. Ecco un testo da adattare:</p>
<blockquote><p><strong>Oggetto:</strong> La tua candela è ancora qui</p><p>Ciao, hai lasciato il pagamento a metà e ti ho tenuto da parte il link per riprenderlo.</p><p>Se eri in dubbio: la spedizione costa 7,90 €, il pacco parte entro un giorno e hai 14 giorni per ripensarci. Se invece qualcosa non ha funzionato, rispondi a questa email e lo guardiamo insieme.</p></blockquote>
<p>Scrivi solo tempi e condizioni che rispetti davvero. E aspetta a mettere lo sconto nella prima email: chi compra spesso impara in fretta che basta abbandonare il carrello per riceverlo.</p>
<p>Se hai dubbi anche sul resto del percorso, parti da <a href="/articoli/shopify-visite-ma-nessuna-vendita/">visite ma nessuna vendita: cosa controllare</a>.</p>'''),
 dict(slug="scheda-prodotto-cosa-scrivere", data="2026-12-29", data_it="29 dicembre 2026",
  titolo="Scheda prodotto: cosa scrivere per far decidere chi compra",
  seo="Scheda prodotto e-commerce: cosa scrivere, con esempio",
  desc="Cosa scrivere in una scheda prodotto: un esempio prima e dopo, l’ordine delle informazioni sul telefono e uno schema da copiare.",
  lead="Chi compra online non può toccare, provare o chiedere al banco. La scheda prodotto deve rispondere al posto tuo, e deve farlo sullo schermo di un telefono.",
  testo=f'''<h2>La stessa tazza, scritta in due modi</h2>
{ar_tazza}
<p>Il primo testo potrebbe stare sotto qualunque tazza. Il secondo vale solo per questa, e chi lo legge sa se gli serve. C’è anche un difetto apparente, il colore che cambia: detto prima, diventa un’informazione invece di un reso.</p>

<h2>Parti dalle domande, prima di scrivere</h2>
<p>Apri i messaggi degli ultimi mesi, le recensioni e i motivi dei resi. Copia le domande con le parole usate dai clienti e mettile in ordine di frequenza. Le prime tre devono avere risposta vicino al pulsante di acquisto.</p>
<p>Se vendi da poco e non hai ancora domande, fai vedere la pagina a una persona che non conosce il prodotto. Chiedile di dirti quanto è grande, quando arriva e cosa succede se non va bene. Dove esita, manca qualcosa.</p>

<h2>In che ordine mettere le informazioni</h2>
<p>Sul telefono si legge dall’alto e ci si ferma presto. Questo ordine va bene per la maggior parte dei prodotti:</p>
<ol><li><strong>Nome</strong>, con le parole di chi cerca: cos’è e la caratteristica che lo distingue.</li>
<li><strong>Prezzo</strong>, con accanto spedizione e tempi di consegna.</li>
<li><strong>Una frase</strong> che dice per chi è o cosa risolve.</li>
<li><strong>Le risposte ai tre dubbi principali</strong>, in poche parole.</li>
<li><strong>Il pulsante</strong>, visibile senza dover scorrere a lungo.</li>
<li><strong>I dettagli</strong>: misure, materiali, cura, provenienza.</li>
<li><strong>Resi e garanzia</strong>, scritti in modo comprensibile.</li></ol>

<h2>Sostituisci gli aggettivi con un fatto</h2>
<p>«Alta qualità» lo scrivono tutti, quindi non aiuta nessuno a scegliere. Per ogni aggettivo chiediti da cosa si vede.</p>
<table class="ar-tab"><thead><tr><th scope="col">Invece di</th><th scope="col">Prova con</th></tr></thead><tbody><tr><td>Resistente</td><td>Tela da 340 grammi, cuciture doppie sui manici</td></tr><tr><td>Comoda</td><td>Ci sta un portatile da 15 pollici con la custodia</td></tr><tr><td>Spedizione veloce</td><td>Ordini entro le 12, parte oggi</td></tr><tr><td>Idea regalo perfetta</td><td>Arriva in una scatola, senza prezzo e con un biglietto</td></tr></tbody></table>
<p>Vale solo se è vero. Se non sai il peso della tela, chiedilo al fornitore prima di scriverlo.</p>

<h2>Le foto devono rispondere alle stesse domande</h2>
<p>Bastano spesso quattro immagini: il prodotto intero, in mano o indossato per capire la misura, un dettaglio del materiale e tutto quello che arriva nella scatola. Se una misura crea dubbi, scrivila anche nella foto.</p>

<h2>E Google?</h2>
<p>Usa nel titolo il nome con cui le persone cercano il prodotto, e scrivi una descrizione tua. Se rivendi articoli di altri, il testo del produttore compare già su molti negozi: anche <a href="https://help.shopify.com/it/manual/products/details/product-descriptions/write" rel="noopener">Shopify consiglia di non copiarlo</a>. Una scheda che risponde alle domande dei clienti contiene già buona parte delle parole che servono.</p>

<h2>Lo schema da copiare</h2>
<blockquote><p>[Cos’è] + [caratteristica che lo distingue]</p><p>[Prezzo]. Spedizione [costo], arriva [quando].</p><p>Per chi [situazione], perché [cosa risolve].</p><p>[Risposta al dubbio 1]<br>[Risposta al dubbio 2]<br>[Risposta al dubbio 3]</p><p>Misure: [altezza, larghezza, peso]. Materiale: [quale]. Si pulisce [come].</p><p>Se non va bene: [cosa fare, entro quando, chi paga il reso].</p></blockquote>
<p>Comincia dal prodotto che riceve più visite e vende poco. Riscrivi solo quello, segnati la data e guarda se cambiano le aggiunte al carrello. Per leggere quel numero c’è la guida su <a href="/articoli/shopify-visite-ma-nessuna-vendita/">visite ma nessuna vendita</a>.</p>'''),
 dict(slug="aprire-negozio-online-conti", data="2027-01-02", data_it="2 gennaio 2027", chiusura="corso",
  titolo="Aprire un negozio online: i conti da fare prima",
  seo="Aprire un negozio online: i conti da fare prima",
  desc="Quanto resta di un ordine, quanti ordini servono al mese e quante visite per riceverli: i conti da fare prima di aprire un negozio online, con un esempio.",
  lead="Prima del nome, del logo e della piattaforma ci sono tre numeri da guardare. Bastano un foglio e mezz’ora, e se non tornano è meglio saperlo adesso.",
  testo=f'''<h2>Quanto resta di un ordine</h2>
<p>Prendi il prodotto che pensi di vendere di più e togli dal prezzo tutto quello che un ordine ti costa. Facciamo finta di vendere un grembiule in lino a 42 €.</p>
{ar_grembiule}
<p>Le due voci che si dimenticano più spesso sono l’IVA, che incassi ma non è tua, e la parte di spedizione che decidi di non far pagare al cliente. Se sei in regime forfettario l’IVA non la aggiungi alle vendite, però non recuperi quella che paghi ai fornitori: i tuoi costi vanno scritti con l’IVA compresa.</p>
<p>Se di solito chi compra prende due cose insieme, fai il conto sull’ordine intero. La spedizione si paga una volta per pacco, quindi un ordine più grande spesso lascia di più.</p>

<h2>Quanti ordini servono ogni mese</h2>
<p>Alcune spese ci sono anche quando non vendi niente: la piattaforma, il dominio, gli altri strumenti. E c’è il tuo tempo, che conviene contare anche se all’inizio non te lo paghi.</p>
<p>Nell’esempio metto 40 € di strumenti e 20 ore a 12 €, in tutto 280 € al mese. Diviso 14,93 € fa 19 ordini, cioè quasi uno ogni giorno lavorativo.</p>
{ar_apri}
<p class="ar-nota">L’ipotesi di 1,3 ordini ogni 100 visite è la media dei negozi Shopify secondo Littledata, <a href="https://www.shopify.com/blog/ecommerce-benchmarks" rel="noopener">citata da Shopify</a> a novembre 2026. Un negozio appena aperto può stare anche sotto.</p>
<p>Poi c’è quello che spendi una volta sola per aprire: sito, foto, prime scorte. Con 900 € di partenza, nell’esempio, servono altri 61 ordini per recuperarli.</p>

<h2>Da dove arrivano le prime visite</h2>
<p>Un negozio nuovo non ha passanti. Le visite vanno portate, e la pubblicità è solo uno dei modi.</p>
<p>Se un clic costasse 0,50 €, con 1,3 ordini ogni 100 visite un ordine costerebbe circa 38 € di annunci. Il grembiule ne lascia 15. Con questi numeri, aprire contando solo sulla pubblicità vuol dire perdere su ogni primo ordine, e può avere senso solo se poi le persone tornano a comprare.</p>
<p>Per questo, se hai già dei clienti, partirei da loro: chi entra in negozio, chi ti scrive, chi ha già comprato a un mercatino. Ti conoscono, e per raggiungerli non devi pagare ogni visita.</p>

<h2>Se il conto non torna</h2>
<p>Non vuol dire per forza rinunciare. Di solito si prova a cambiare una di queste cose, e poi si rifà il conto:</p>
<ul><li><strong>L’ordine medio.</strong> Un set o due pezzi insieme, con la stessa spedizione.</li>
<li><strong>Il catalogo.</strong> Parti dai prodotti che lasciano di più e lascia fuori quelli che pesano molto e valgono poco.</li>
<li><strong>Il prezzo.</strong> Anche pochi euro cambiano parecchio quello che resta, se chi compra capisce il motivo.</li>
<li><strong>Il modo di vendere.</strong> Puoi iniziare raccogliendo ordini via messaggio, con ritiro o spedizione, e aprire il sito quando le richieste ci sono davvero.</li></ul>
<p>Se dopo questi passaggi i numeri restano lontani, puoi aspettare. Scrivi cosa dovrebbe cambiare per riprovarci, per esempio un costo più basso o un certo numero di richieste al mese.</p>

<h2>Il foglio da copiare</h2>
<blockquote><p>Ordine medio, IVA inclusa: [quanto]</p><p>Meno IVA, prodotto, scatola, spedizione, commissioni, resi: [quanto]</p><p><strong>Resta da ogni ordine: [A]</strong></p><p>Spese fisse e tempo in un mese: [B]</p><p><strong>Ordini che servono ogni mese: [B diviso A]</strong></p><p>Persone che posso avvisare il primo giorno: [quante]</p></blockquote>
<p>Per partita IVA, permessi e tasse parla prima con un commercialista: dipendono da cosa vendi e da come lavori già. Quando il negozio sarà aperto da qualche mese, potrai rifare il conto sui numeri veri con il <a href="/check-up/">check-up gratuito</a>.</p>'''),
 dict(slug="google-analytics-sito-cosa-misurare", data="2027-01-02", data_it="2 gennaio 2027", chiusura="sito",
  titolo="Google Analytics sul tuo sito: cosa misurare, e come capire se funziona",
  seo="Google Analytics per il tuo sito: cosa misurare",
  desc="Quali azioni registrare con Google Analytics su un e-commerce o un sito di servizi, come provarle prima di fidarti e quali numeri guardare ogni mese.",
  lead="Un sito può essere bello e non dirti niente di quello che succede dentro. Bastano poche cose, messe bene all’inizio, per sapere da dove arrivano le persone e dove si fermano.",
  testo=f'''<h2>Parti dalle domande, non dai grafici</h2>
<p>Analytics ha decine di report e all’inizio è facile perdersi. Di solito le domande utili sono quattro, e ognuna ha un posto dove guardare.</p>
<table class="ar-tab"><thead><tr><th scope="col">La domanda</th><th scope="col">Cosa serve per rispondere</th></tr></thead><tbody><tr><td>Da dove arrivano le persone?</td><td>La sorgente delle visite, con i link delle campagne scritti bene</td></tr><tr><td>Cosa guardano?</td><td>Le pagine viste, soprattutto la prima</td></tr><tr><td>Dove si fermano?</td><td>I passaggi fino all’ordine, registrati uno per uno</td></tr><tr><td>Cosa porta ordini o richieste?</td><td>L’ordine o il modulo inviato, collegato alla visita</td></tr></tbody></table>
<p>Le prime due hanno una risposta quasi subito. Per le altre Analytics deve sapere quali azioni contano per te, e questo va preparato.</p>

<h2>Le azioni da registrare</h2>
<p>In Analytics ogni azione si chiama evento. Google ha una lista di <a href="https://support.google.com/analytics/answer/9267735" rel="noopener">eventi consigliati</a> con nomi già decisi: conviene usare quelli, perché riempiono da soli i report sulle vendite e sui contatti.</p>
<p>Se vendi online, ti servono questi quattro:</p>
<ul><li><strong>view_item</strong>: ha aperto la pagina di un prodotto</li><li><strong>add_to_cart</strong>: l’ha messo nel carrello</li><li><strong>begin_checkout</strong>: ha iniziato il pagamento</li><li><strong>purchase</strong>: ha comprato, e per quale importo</li></ul>
<p>Se invece offri un servizio, parti da <strong>generate_lead</strong>, cioè il modulo inviato. Aggiungi poi i clic che valgono un contatto: il numero di telefono, WhatsApp, il pulsante per prenotare.</p>
<p>Su Shopify puoi collegare Analytics con il canale Google &amp; YouTube, che registra da solo una parte degli eventi. Nella <a href="https://help.shopify.com/it/manual/reports-and-analytics/google-analytics/google-analytics-setup" rel="noopener">guida di Shopify</a> c’è anche un dettaglio facile da dimenticare: finché il negozio è protetto da password, Analytics non registra eventi.</p>
<p>Non serve registrare tutto. Se di un’azione non sapresti cosa fare una volta visto il numero, puoi lasciarla fuori.</p>

<h2>L’account deve essere tuo</h2>
<p>Crea Analytics con un indirizzo email della tua attività, e poi <a href="https://support.google.com/analytics/answer/9305788?hl=it" rel="noopener">aggiungi come utente</a> chi ti segue il sito o la pubblicità. Se un giorno cambi collaboratore gli togli l’accesso, e lo storico resta a te.</p>
<p>Se il sito te l’ha fatto qualcun altro, controlla di avere il ruolo di amministratore. È una domanda semplice da fare oggi, un po’ meno quando il rapporto è finito.</p>

<h2>Prima di fidarti, fai una prova</h2>
<p>Un codice installato può anche non funzionare, o contare due volte. Per accorgertene bastano dieci minuti:</p>
<ol><li>Apri il sito dal telefono e accetta i cookie.</li><li>Guarda un prodotto, mettilo nel carrello e completa un ordine vero, che poi annulli. Se hai un sito di servizi, invia il modulo.</li><li>Intanto tieni aperto sul computer il report <a href="https://support.google.com/analytics/answer/9271392?hl=it" rel="noopener">In tempo reale</a> di Analytics e cerca i tuoi passaggi.</li><li>Controlla che ci siano tutti, una volta sola, e che l’importo sia giusto.</li></ol>
<p>Se l’ordine compare due volte, spesso il codice è stato inserito in due punti, per esempio da un’app e a mano nel tema. Rifai la prova ogni volta che cambi tema o modifichi il pagamento.</p>

<h2>Perché i numeri non coincidono</h2>
<p>Prima o poi noterai che Analytics vede meno ordini di quelli che hai ricevuto.</p>
{ar_contati}
<p>Di solito non è un errore. Chi rifiuta i cookie può non essere contato, e alcuni browser bloccano questi strumenti. Per sapere quanto hai venduto fa fede il negozio. Analytics serve a confrontare: una pagina con un’altra, questo mese con quello prima.</p>
<p>Se però la differenza cresce all’improvviso, o Analytics ne vede più del negozio, rifai la prova qui sopra.</p>
<p>Il banner dei cookie non è un dettaglio: se hai scelto di chiedere il consenso, statistiche e pixel devono partire solo dopo il sì. Per capire cosa è obbligatorio nel tuo caso, chiedi a un consulente privacy.</p>

<h2>Un’impostazione da cambiare subito</h2>
<p>Nelle impostazioni della proprietà cerca la conservazione dei dati. Puoi scegliere tra <a href="https://support.google.com/analytics/answer/7667196?hl=it" rel="noopener">2 e 14 mesi</a>: con 14, nelle analisi più dettagliate puoi confrontare un periodo con lo stesso dell’anno prima. I report normali non cambiano. Se scegli 14 mesi, scrivilo anche nella tua informativa privacy.</p>

<h2>Cosa guardare ogni mese</h2>
<p>Bastano dieci minuti, sempre lo stesso giorno. Puoi copiare questo schema in un foglio e aggiungere una colonna al mese.</p>
<blockquote><p>Visite: [quante], e le prime tre fonti: [quali]</p><p>Pagina da cui entrano di più: [quale]</p><p>Carrelli, pagamenti iniziati, ordini: [tre numeri]</p><p>Oppure, per un servizio: moduli e contatti ricevuti: [quanti]</p><p>Ordini secondo il negozio: [quanti]</p><p><strong>Cosa ho cambiato questo mese: [una riga]</strong></p></blockquote>
<p>L’ultima riga è quella che si dimentica più spesso, e senza è difficile spiegare perché un numero è salito o sceso. Se vedi che le visite ci sono ma gli ordini no, puoi continuare con <a href="/articoli/shopify-visite-ma-nessuna-vendita/">visite ma nessuna vendita: cosa controllare</a>.</p>'''),
]
def ar_indice(testo):
    """Dà un id a ogni h2 e restituisce testo e indice."""
    voci = []
    def h(m):
        i = _re.sub(r"[^a-z0-9]+", "-", _ud.normalize("NFD", m.group(1).lower()).encode("ascii", "ignore").decode()).strip("-")
        voci.append((i, m.group(1)))
        return f'<h2 id="{i}">{m.group(1)}</h2>'
    return _re.sub(r"<h2>(.*?)</h2>", h, testo), "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in voci)
def ar_url(a): return f"/articoli/{a['slug']}/"
for a in st_articoli:
    a["min"] = max(2, round(len(_re.sub(r"<script.*?</script>|<[^>]+>", " ", a["testo"], flags=_re.S).split()) / 200))
def ar_ld(*x): return "".join(f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", **v}, ensure_ascii=False)}</script>\n' for v in x)

# Chiusura degli articoli: l'analisi gratuita per chi vende già, il corso (chiusura="corso") per chi deve ancora aprire, il servizio siti (chiusura="sito").
ar_chiusura = '''<section class="ar-cta"><div class="wrap"><h2 class="h">Se vuoi, lo guardiamo insieme</h2>
<div><p>Aiuto i negozi Shopify a sfruttare meglio le visite che ricevono già. Provo a comprare dal telefono e ti scrivo cosa ho notato, entro due giorni lavorativi. L’analisi è gratuita.</p>
<div class="hx-btns"><a class="btn btn-ink" href="/ottimizzazione-shopify/#contatto">Fammi vedere il negozio</a><a class="btn btn-line" href="/ottimizzazione-shopify/">Formule e prezzi</a></div></div></div></section>'''
ar_chiusura_corso = f'''<section class="ar-cta"><div class="wrap"><h2 class="h">Se il conto torna, il resto è nel corso</h2>
<div><p>Il mio corso su Veda Academy va dai conti ai primi trenta giorni di apertura: dove vendere, con quale catalogo partire, cosa deve funzionare dopo l’ordine. Costa {ST_CORSO["prezzo"]}, IVA inclusa. Il primo modulo è gratuito e si legge anche senza registrarsi.</p>
<div class="hx-btns"><a class="btn btn-ink" href="{ST_CORSO["lezione"]}" target="_blank" rel="noopener">Leggi la prima lezione</a><a class="btn btn-line" href="{ST_CORSO["url"]}" target="_blank" rel="noopener">Vai al corso</a></div></div></div></section>'''
ar_chiusura_sito = '''<section class="ar-cta"><div class="wrap"><h2 class="h">Se preferisci, lo preparo io</h2>
<div><p>Quando lavoro su un sito la misura è compresa: Analytics intestato a te, le azioni importanti registrate, una prova prima della consegna e una guida di una pagina. Se il sito ce l’hai già, puoi chiedermi anche solo questa parte.</p>
<div class="hx-btns"><a class="btn btn-ink" href="/servizi/#contatto">Scrivimi</a><a class="btn btn-line" href="/servizi/#misura">Cosa è compreso</a></div></div></div></section>'''
ar_chiusure = {"analisi": ar_chiusura, "corso": ar_chiusura_corso, "sito": ar_chiusura_sito}

ar_primo, ar_altri = st_articoli[0], st_articoli[1:]
studio_page("/articoli/", "Articoli per chi ha un negozio online o vuole aprirlo | Giulia Di Lorenzo",
    "Guide pratiche per chi vende online o sta per iniziare: i conti prima di aprire, visite che non diventano vendite, Google Analytics, carrelli abbandonati, schede prodotto.",
    f'''<section class="wrap pg-testa"><h1 class="h">Articoli</h1>
<p class="lead">Guide per chi ha un negozio online, o sta pensando di aprirne uno. Puoi metterle in pratica anche da te.</p></section>
<section class="wrap ar-el">
<a class="ar-g" href="{ar_url(ar_primo)}"><div class="ar-punti" aria-hidden="true">{"".join(f'<i class="{"o" if n < 1 else "p" if n < 3 else "c" if n < 6 else ""}"></i>' for n in range(100))}</div><div><h2>{ar_primo["titolo"]}</h2><p>{ar_primo["lead"]}</p><span>{ar_primo["min"]} minuti di lettura</span></div></a>
{"".join(f'<a class="ar-p" href="{ar_url(a)}"><h2>{a["titolo"]}</h2><p>{a["lead"]}</p><span>{a["min"]} minuti di lettura</span></a>' for a in ar_altri)}
<a class="ar-p" style="grid-column:1/-1" href="{ST_CORSO["url"]}" target="_blank" rel="noopener"><h2>Il corso: aprire un negozio online, dai conti al lancio</h2><p>Se vuoi un percorso completo, l’ho preparato su Veda Academy: nove lezioni da leggere, con esercizi e un foglio di lavoro. Il primo modulo è gratuito.</p><span>Corso, {ST_CORSO["prezzo"]}</span></a>
</section>''',
    ar_ld({"@type": "Blog", "name": "Articoli di Giulia Di Lorenzo", "url": f"{STUDIO_DOMAIN}/articoli/", "inLanguage": "it",
           "blogPost": [{"@type": "BlogPosting", "headline": a["titolo"], "url": STUDIO_DOMAIN + ar_url(a), "datePublished": a["data"]} for a in st_articoli]}))
for a in st_articoli:
    testo, indice = ar_indice(a["testo"])
    img = f'{STUDIO_DOMAIN}/assets/img/studio-articoli/{a["slug"]}.png'
    altri = "".join(f'<li><a href="{ar_url(x)}">{x["titolo"]}</a></li>' for x in st_articoli if x is not a)
    studio_page(ar_url(a), f'{a["seo"]} | Giulia Di Lorenzo', a["desc"], f'''<article>
<header class="wrap ar-testa"><p class="ar-br"><a href="/articoli/">Articoli</a></p><h1 class="h">{a["titolo"]}</h1>
<p class="lead">{a["lead"]}</p><p class="ar-meta">{ST_NOME}, <time datetime="{a["data"]}">{a["data_it"]}</time>. {a["min"]} minuti di lettura.</p></header>
<div class="ar-corpo"><div class="wrap"><nav class="ar-ind" aria-label="In questo articolo"><details open><summary>In questo articolo</summary><ol>{indice}</ol></details><script>if(innerWidth<961)document.querySelector(".ar-ind details").open=false</script></nav>
<div class="ar-testo">{testo}</div></div></div>
</article>
{ar_chiusure[a.get('chiusura', 'analisi')]}
<section class="wrap ar-dopo"><h2>Continua da qui</h2><ul>{altri}</ul></section>''',
        f'<meta property="og:image" content="{img}"><meta property="og:url" content="{STUDIO_DOMAIN}{ar_url(a)}"><meta property="article:published_time" content="{a["data"]}"><meta name="twitter:card" content="summary_large_image">\n'
        + ar_ld({"@type": "BlogPosting", "headline": a["titolo"], "description": a["desc"], "image": img, "datePublished": a["data"], "dateModified": a.get("agg", a["data"]), "inLanguage": "it",
                 "author": {"@type": "Person", "name": ST_NOME, "url": f"{STUDIO_DOMAIN}/"}, "publisher": {"@type": "Person", "name": ST_NOME, "url": f"{STUDIO_DOMAIN}/"},
                 "mainEntityOfPage": STUDIO_DOMAIN + ar_url(a)},
                {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Articoli", "item": f"{STUDIO_DOMAIN}/articoli/"}, {"@type": "ListItem", "position": 2, "name": a["titolo"], "item": STUDIO_DOMAIN + ar_url(a)}]}),
        tipo="article")

# ---- Privacy e cookie del sito Marketing: descrivono solo i dati raccolti qui. ----
def st_legale(titolo, sezioni):
    return f'<section class="wrap lg"><h1 class="h">{titolo}</h1>' + "".join(f"<h2>{t}</h2><p>{x}</p>" for t, x in sezioni) + "</section>"

studio_page("/privacy/", "Informativa privacy | Giulia Di Lorenzo", "Quali dati raccoglie questo sito, perché, chi li tratta e come chiedere di vederli, correggerli o cancellarli.", st_legale("Informativa privacy", [
    ("Titolare del trattamento", f"Giulia Di Lorenzo, P. IVA 04611870983, via Solera 32, Brescia. Per qualsiasi domanda sui tuoi dati scrivi a {ST_EMAIL}."),
    ("Quali dati raccolgo", "Quelli che scrivi nei moduli: nome, email, sito e le informazioni sul tuo lavoro che decidi di raccontarmi. Con la richiesta salvo anche la pagina del modulo e, se presente nel link, la campagna da cui arrivi. Se acquisti un servizio o Creator Desk ricevo nome, email, indirizzo di fatturazione e dettagli dell’ordine. I dati della carta li gestisce Stripe e non passano da me. Solo con il tuo consenso, Google Analytics e Meta raccolgono dati di navigazione e, in caso di acquisto, Meta riceve anche i dati necessari a misurarlo, in gran parte in forma cifrata."),
    ("Perché li uso", "Per rispondere alle richieste e preparare analisi e preventivi (misure precontrattuali), consegnare e assistere gli acquisti (contratto), rispettare gli obblighi di legge. Invio email commerciali solo con il tuo consenso, e sempre con il consenso misuro le visite e le campagne pubblicitarie."),
    ("Calcolatore e Creator Desk", "Le cifre e le schede che inserisci nel calcolatore e in Creator Desk restano nel tuo browser: non le ricevo e non posso recuperarle."),
    ("Check-up dei numeri", "Il conto si fa nel tuo browser. Se chiedi il riepilogo via email, i numeri e l’indirizzo passano dal sito solo per prepararlo e inviarlo. Per evitare abusi conservo per un breve periodo un codice ricavato dall’indirizzo, non l’indirizzo stesso. Se scegli di condividere i numeri con me, li salvo insieme all’email e al sito che hai indicato, per poterne parlare con te. Puoi revocare questo consenso quando vuoi, scrivendomi."),
    ("Chi tratta i dati per mio conto", "Brevo (contatti e invio email), Cloudflare (sito e database), Google (copia di sicurezza dei contatti iscritti e, con il consenso, statistiche), Stripe (pagamenti), Meta (solo con il consenso). Alcuni di questi fornitori possono trattare dati anche fuori dall’Unione Europea, con le garanzie indicate nelle loro informative."),
    ("Per quanto tempo", "Conservo le richieste per il tempo necessario a gestirle, i dati degli ordini per il tempo previsto dalla legge e i contatti per le email fino a quando ti cancelli. Dopo la cancellazione resta solo quanto serve a non scriverti più."),
    ("I tuoi diritti", f"Puoi chiedere di vedere, correggere, cancellare o trasferire i tuoi dati, limitarne l’uso od opporti scrivendo a {ST_EMAIL}. Puoi revocare il consenso in qualsiasi momento: dalle email con il link di cancellazione, per i cookie da «Preferenze cookie» in fondo alla pagina. Puoi anche presentare un reclamo al Garante per la protezione dei dati personali."),
]))
studio_page("/cookie/", "Cookie | Giulia Di Lorenzo", "Quali cookie usa questo sito, a cosa servono e come cambiare la scelta.", st_legale("Cookie", [
    ("Tecnici", "Il sito usa la memoria del browser per ricordare la tua scelta sui cookie. Non serve il consenso."),
    ("Statistica", "Solo se accetti, carico Google Analytics 4 per sapere quante persone visitano il sito, da dove arrivano e quali pagine leggono. Le funzioni pubblicitarie di Google restano disattivate."),
    ("Marketing", "Solo se accetti, carico il pixel di Meta per misurare le campagne su Facebook e Instagram."),
    ("Caratteri e immagini", "Sono ospitati sul sito: non vengono richiesti a servizi esterni."),
    ("Cambiare idea", "Puoi modificare la scelta quando vuoi da «Preferenze cookie», in fondo a ogni pagina. Per il resto vale l’<a href=\"/privacy/\">informativa privacy</a>."),
]))

# Indirizzi sbagliati: il middleware risponde 404 con questa pagina. Non va nella sitemap.
studio_page("/404.html", "Pagina non trovata | Giulia Di Lorenzo", "Questo indirizzo non esiste, o la pagina è stata spostata.",
    '''<section class="wrap pg-testa"><h1 class="h">Questa pagina non c’è</h1>
<p class="lead">L’indirizzo è sbagliato, oppure la pagina è stata spostata. Forse cercavi una di queste.</p></section>
<section class="wrap ar-dopo" style="padding-top:0"><ul><li><a href="/">Home</a></li><li><a href="/ottimizzazione-shopify/">Ottimizzazione di negozi Shopify</a></li><li><a href="/servizi/">Servizi</a></li><li><a href="/articoli/">Articoli</a></li></ul></section>''',
    '<meta name="robots" content="noindex">\n')
STUDIO_PAGES.remove("/404.html")

# File di servizio dello Studio: il middleware serve /robots.txt e /sitemap.xml di www.dilorenzogiulia.com da questa cartella.
open(os.path.join(ROOT, "studio", "robots.txt"), "w").write(f"User-agent: *\nDisallow: /api/\nSitemap: {STUDIO_DOMAIN}/sitemap.xml\n")
open(os.path.join(ROOT, "studio", "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{STUDIO_DOMAIN}{p}</loc></url>" for p in STUDIO_PAGES) + '</urlset>\n')
