/* Lumen · lo shop legge i prodotti dal backoffice.
   - aggiorna prezzo e stato delle schede già presenti (Kakebo, Caso Chiuso…)
   - aggiunge le schede dei prodotti creati dal backoffice
   Se l'API non risponde, la pagina resta com'è. */
(function () {
  var grids = document.querySelectorAll('.shop-grid');
  var buttons = document.querySelectorAll('[data-add]');
  if (!grids.length && !buttons.length) return;
  var eur = function (x) { return x.toFixed(2).replace('.', ',') + ' €'; };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var LINEE = { agende: 'Agende e planner', giochi: 'Giochi', adesivi: 'Adesivi', diari: 'Diari e scrapbook', matrimonio: 'Matrimonio', digitali: 'Prodotti digitali', 'per-i-soldi': 'Per i soldi' };
  var linea = function (l) { return LINEE[l] || (l ? l.charAt(0).toUpperCase() + l.slice(1) : ''); };

  fetch('/api/prodotti', { headers: { accept: 'application/json' } })
    .then(function (r) { if (!r.ok) throw new Error(); return r.json(); })
    .then(function (d) { applica(d.prodotti || []); })
    .catch(function () {});

  function applica(lista) {
    var byId = {}; lista.forEach(function (p) { byId[p.id] = p; });

    // pulsanti carrello in tutto il sito: prezzo aggiornato
    document.querySelectorAll('[data-add]').forEach(function (b) {
      var p = byId[b.getAttribute('data-add')]; if (!p) return;
      b.setAttribute('data-price', p.prezzo.toFixed(2));
      if (/·\s*[\d.,]+\s*€/.test(b.textContent)) b.textContent = b.textContent.replace(/[\d.,]+\s*€/, eur(p.prezzo));
    });

    grids.forEach(function (grid, gi) {
      var presenti = {};
      grid.querySelectorAll('.pcard[data-pid]').forEach(function (card) {
        var id = card.getAttribute('data-pid'); presenti[id] = true;
        var p = byId[id];
        if (!p) { card.hidden = true; card.setAttribute('data-off', '1'); return; } // nascosto dal backoffice
        var price = card.querySelector('.pprice'); if (price) price.innerHTML = prezzo(p);
        if (p.stato === 'in_arrivo' || p.esaurito) {
          var btn = card.querySelector('.pbtn');
          if (btn && btn.hasAttribute('data-add')) btn.outerHTML = p.esaurito ? '<span class="btn btn-line pbtn" aria-disabled="true">Esaurito</span>' : '<a class="btn btn-line pbtn" href="' + esc(p.url) + '#acquista">Avvisami all’uscita</a>';
        }
      });
      // i prodotti nuovi vanno in fondo alla griglia, prima del riquadro del quiz; nelle pagine di linea solo quelli della linea
      var dopo = grid.querySelector('.pquiz'), soloLinea = grid.getAttribute('data-linea');
      lista.forEach(function (p) {
        if (presenti[p.id] || p.url.indexOf('/p/') !== 0 || (soloLinea && p.linea !== soloLinea)) return;
        var el = document.createElement('div'); el.innerHTML = scheda(p); var card = el.firstChild;
        grid.insertBefore(card, dopo);
        var b = card.querySelector('[data-add]'); if (b && window.LumenCart) window.LumenCart.setup(b);
      });
    });

    // filtri dello shop: aggiunge le linee nuove
    var filtri = document.querySelector('.filters');
    if (filtri) {
      var ci = {}; filtri.querySelectorAll('[data-filter]').forEach(function (b) { ci[b.getAttribute('data-filter')] = b; });
      var arrivo = ci.arrivo;
      lista.forEach(function (p) {
        if (ci[p.linea] || !p.linea) return;
        var b = document.createElement('button'); b.type = 'button'; b.setAttribute('data-filter', p.linea); b.setAttribute('aria-pressed', 'false'); b.textContent = linea(p.linea); b.appendChild(document.createElement('small'));
        filtri.insertBefore(b, arrivo || null); ci[p.linea] = b;
      });
    }
    if (window.LumenCategorie) window.LumenCategorie();
  }

  function prezzo(p) { return eur(p.prezzo) + (p.prezzoBarrato ? ' <s class="pold">' + eur(p.prezzoBarrato) + '</s>' : ''); }

  function scheda(p) {
    var live = p.stato === 'attivo';
    var btn = !live ? '<a class="btn btn-line pbtn" href="' + esc(p.url) + '#acquista">Avvisami all’uscita</a>'
      : p.esaurito ? '<span class="btn btn-line pbtn" aria-disabled="true">Esaurito</span>'
      : '<a class="btn btn-ink pbtn" href="' + esc(p.url) + '" data-add="' + esc(p.id) + '" data-name="' + esc(p.nome) + '" data-price="' + p.prezzo.toFixed(2) + '" data-img="' + esc(p.foto) + '" data-fallback="' + esc(p.url) + '#acquista" data-fallback-label="Scopri di più">Aggiungi al carrello</a>';
    return '<article class="pcard" data-pid="' + esc(p.id) + '" data-cat="' + esc(p.linea) + (live ? '' : ' arrivo') + '">' +
      '<a class="pimg pimg-b" href="' + esc(p.url) + '" tabindex="-1">' + (p.foto ? '<img src="' + esc(p.foto) + '" alt="' + esc(p.nome) + '" loading="lazy">' : '') + '</a>' +
      '<p class="lab">' + esc(linea(p.linea)) + (live ? '' : ' · in arrivo') + '</p>' +
      '<h3 class="h h-s"><a href="' + esc(p.url) + '">' + esc(p.nome) + '</a></h3>' +
      (p.sottotitolo ? '<p>' + esc(p.sottotitolo) + '</p>' : '') +
      '<div class="prow"><b class="pprice">' + prezzo(p) + '</b>' + btn + '</div></article>';
  }
})();
