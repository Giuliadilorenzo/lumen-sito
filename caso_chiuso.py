# Interno di "Caso Chiuso": pagine vere del libro e caso n. 5 giocabile. Eseguito da build.py prima della scheda prodotto.
def cc_img(f, alt, w=1000, h=1294):
    return f'<a class="cc-apri" href="/assets/img/caso-chiuso/{f}.webp" aria-label="Ingrandisci: {alt}"><img src="/assets/img/caso-chiuso/{f}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy"></a>'

CC_GIOCHI = [("delitto", "Delitto in pianta", "Metti ognuno nella sua stanza e scopri chi era solo con la vittima.", "Caso 25: la piantina delle terme con stanze, mobili e indizi sui sospettati"),
             ("interrogatorio", "L’interrogatorio", "Incroci le dichiarazioni nella tabella: chi, dove, con quale arma.", "Caso 153: otto dichiarazioni e una tabella per incrociare sospettati, armi, luoghi e orari"),
             ("cassaforte", "La cassaforte", "Un sudoku che, una volta risolto, ti dà la combinazione.", "Caso 1: un sudoku sei per sei con tre caselle per la combinazione"),
             ("cifrato", "Messaggio cifrato", "A ogni numero corrisponde una lettera. Trovi quale.", "Caso 24: un messaggio con numeri al posto delle lettere e la tabella del cifrario"),
             ("crucipuzzle", "Crucipuzzle", "Armi, veleni e moventi nascosti nella griglia.", "Caso 141: una griglia di lettere con quindici veleni da trovare"),
             ("fuga-1", "La fuga", "Segui il ladro dall’entrata all’uscita.", "Caso 7: un labirinto, il ladro scappa dalla biblioteca"),
             ("anagrammi", "Gli anagrammi dell’ispettore", "Lettere rimescolate, parole da commissariato.", "Caso 3: dodici parole con le lettere rimescolate"),
             ("codici", "I codici del notaio", "Trovi la regola e scrivi il numero che manca.", "Caso 15: otto serie di numeri da completare")]
cc_giochi = "".join(f"<figure>{cc_img(f, a)}<figcaption><b>{n}</b>{t}</figcaption></figure>" for f, n, t, a in CC_GIOCHI)
CC_LIVELLI = [("fuga-1", "Primo fascicolo", "Casi semplici", "Un labirinto facile, caso 7"),
              ("fuga-2", "Secondo fascicolo", "Casi intricati", "Un labirinto medio, dal secondo fascicolo"),
              ("fuga-3", "Terzo fascicolo", "Casi da commissario", "Un labirinto difficile, caso 144")]
cc_livelli = "".join(f"<figure>{cc_img(f, a)}<figcaption><b>{n}</b>{t}</figcaption></figure>" for f, n, t, a in CC_LIVELLI)

# nome, chi è, indizi, risposta quando lo scegli, colpevole
CC_SOSPETTI = [
    ("Bice", "la cuoca", "Era alla reception.", "Non torna. La reception è una casella sola: con Bice non poteva esserci nessun altro. Riprova.", False),
    ("Luigi", "l’avvocato", "Era nella colonna 1. Era nel solarium.", "Non torna. Luigi occupa la riga E, quindi nel solarium non c’era posto per la vittima. Riprova.", False),
    ("Ugo", "il pianista", "Era nella sala massaggi.", "Non torna. La riga E è di Luigi, quindi Ugo era in D5. Agli altri restano le righe A e B, lontane dalla sala massaggi. Riprova.", False),
    ("Rosa", "la vedova", "Era nella riga B.", "È stata Rosa. Le restano le colonne 2 e 4, ma in B4 c’è un tavolo: era sulla sedia, in B2. Al cavaliere resta solo A4. Stessa stanza, la sauna, e nessun altro.", True)]
cc_sosp = "".join(f'<button type="button" class="v47-s" aria-pressed="false" data-esito="{r}"{" data-si" if si else ""}><b>{n}</b> <small>{chi}</small><span>{d}</span></button>'
                  for n, chi, d, r, si in CC_SOSPETTI)

cc_dentro = f'''<section class="wrap cc-dentro" id="dentro" aria-labelledby="t-giochi">
<h2 class="h h-l" id="t-giochi">Otto giochi diversi, un caso per pagina.</h2>
<p class="lead">Queste sono pagine vere del libro. Toccale per vederle in grande.</p>
<div class="cc-giochi">{cc_giochi}</div>
</section>
<section class="cc-prova" id="prova" aria-labelledby="t-prova"><div class="wrap">
<div class="v47-testa"><h2 class="h h-l" id="t-prova">Prova il caso n. 5.</h2>
<p class="lead">Il cavalier Vincenzo è stato ucciso alle terme. Ogni riga e ogni colonna ospitava una sola persona. Il colpevole è l’unica persona rimasta da sola con la vittima nella stessa stanza.</p></div>
<div class="v47-gioco">
<figure class="cc-pianta"><img src="/assets/img/caso-chiuso/caso-005.webp" alt="Piantina delle terme, righe da A a E e colonne da 1 a 5. Sauna: A3, A4, A5 e la riga B da 2 a 5, con una sedia in B2 e un tavolo in B4. Reception: C3. Giardino: C4, C5, D3, D4. Massaggi: D5, E4, E5. Solarium: E1, E2, E3." width="1200" height="1204" loading="lazy"><figcaption>Su tavoli, armadi e piante non può stare nessuno. Sedie e tappeti si possono occupare.</figcaption></figure>
<div class="v47-indizi">
<p class="v47-regola">Chi era solo con il cavaliere?</p>
<p class="v47-istr" id="cc-istr">Leggi gli indizi, poi tocca il colpevole.</p>
<div class="v47-lista" data-firma="Caso chiuso." role="group" aria-labelledby="cc-istr">{cc_sosp}</div>
<div class="v47-esito" role="status" aria-live="polite"></div>
<noscript><p>Nel libro la soluzione di questo caso è a pagina 221.</p></noscript>
</div>
</div>
</div></section>
<section class="wrap cc-dentro" aria-labelledby="t-livelli">
<h2 class="h h-l" id="t-livelli">Si comincia piano, poi si complica.</h2>
<p class="lead">I casi sono divisi in tre fascicoli. Lo stesso gioco, dal primo all’ultimo, cambia così.</p>
<div class="cc-livelli">{cc_livelli}</div>
</section>
<section class="wrap cc-dentro" aria-labelledby="t-villa">
<h2 class="h h-l" id="t-villa">E alla fine, Villa Ferri.</h2>
<p class="lead">Un commendatore trovato senza vita, cinque ospiti che non possono andarsene. Lungo il libro, 18 casi portano il timbro “Indizio sigillato”: le loro soluzioni ti servono qui, per chiudere il caso finale.</p>
<figure class="cc-villa">{cc_img("villa-ferri", "La doppia pagina del caso finale: a sinistra le buste sigillate con gli indizi, a destra la piantina di Villa Ferri e i sospettati", 2000, 1294)}</figure>
</section>
<dialog class="cc-zoom" aria-label="Pagina ingrandita"><button type="button" class="cc-chiudi">Chiudi</button><img alt=""></dialog>
<script src="/assets/js/enigma.js?v={ver("assets/js/enigma.js")}" defer></script>
'''
