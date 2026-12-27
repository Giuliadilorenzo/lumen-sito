/* Lumen · carrello, menu mobile e popup di benvenuto.
   Il carrello vive nel browser (localStorage); al pagamento il server ricalcola tutto dai prezzi del database. */
(function () {
  var C = window.LUMEN || {};
  var KEY = 'lumen-carrello';
  var qs = new URLSearchParams(location.search);
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  if (qs.get('anteprima') === 'carrello') store('lumen-anteprima-carrello', '1');
  if (qs.get('anteprima') === 'popup') store('lumen-anteprima-popup', '1');
  var CHECKOUT = C.checkout === true || store('lumen-anteprima-carrello') === '1';
  var eur = function (cent) { return (cent / 100).toFixed(2).replace('.', ',') + ' €'; };
  var track = window.lumenTrack || function () {};

  // ---------- menu mobile ----------
  var burger = document.querySelector('[data-menu]');
  if (burger) burger.addEventListener('click', function () {
    var open = document.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // ---------- carrello ----------
  function read() { try { return JSON.parse(store(KEY) || '[]'); } catch (e) { return []; } }
  function write(items) { store(KEY, JSON.stringify(items)); render(); }
  var drawer = document.querySelector('.drawer');
  var countEls = document.querySelectorAll('[data-cart-count]');
  var cartBtn = document.querySelector('[data-cart-open]');
  if (!CHECKOUT) { if (cartBtn) cartBtn.hidden = true; }

  function open() { if (!drawer) return; drawer.hidden = false; requestAnimationFrame(function () { document.body.classList.add('cart-open'); }); var f = drawer.querySelector('.drawer-close'); if (f) f.focus(); }
  function close() { document.body.classList.remove('cart-open'); setTimeout(function () { if (drawer) drawer.hidden = true; }, 250); }

  function render() {
    var items = read();
    var n = items.reduce(function (a, i) { return a + i.qty; }, 0);
    countEls.forEach(function (el) { el.textContent = n; el.hidden = n === 0; });
    if (!drawer) return;
    var list = drawer.querySelector('.drawer-items');
    var tot = items.reduce(function (a, i) { return a + i.qty * i.price; }, 0);
    if (!items.length) {
      list.innerHTML = '<p class="drawer-empty">Il carrello è vuoto.<br><a href="/shop/">Vai allo shop</a></p>';
    } else {
      list.innerHTML = items.map(function (i) {
        return '<div class="ci" data-id="' + i.id + '"><img src="' + i.img + '" alt=""><div class="ci-body"><b>' + i.name + '</b><span>' + eur(i.price) + '</span>' +
          '<div class="qty"><button type="button" data-q="-1" aria-label="Togli uno">−</button><span aria-live="polite">' + i.qty + '</span><button type="button" data-q="1" aria-label="Aggiungi uno">+</button>' +
          '<button type="button" class="ci-rm" data-rm>Rimuovi</button></div></div></div>';
      }).join('');
    }
    drawer.querySelector('[data-subtotal]').textContent = eur(tot);
    var bar = drawer.querySelector('.free');
    var soglia = C.spedizioneGratisDa ? Math.round(C.spedizioneGratisDa * 100) : 0;
    if (bar) {
      if (soglia && items.length) {
        var manca = soglia - tot; bar.hidden = false;
        bar.querySelector('span').textContent = manca > 0 ? 'Ti mancano ' + eur(manca) + ' per la spedizione gratuita' : 'Spedizione gratuita ✦';
        bar.querySelector('i').style.width = Math.min(100, Math.round(tot / soglia * 100)) + '%';
      } else bar.hidden = true;
    }
    var go = drawer.querySelector('[data-checkout]'); if (go) go.disabled = !items.length;
  }

  function add(el) {
    var items = read(), id = el.getAttribute('data-add');
    var found = items.filter(function (i) { return i.id === id; })[0];
    if (found) found.qty = Math.min(10, found.qty + 1);
    else items.push({ id: id, name: el.getAttribute('data-name'), price: Math.round(parseFloat(el.getAttribute('data-price')) * 100), img: el.getAttribute('data-img'), qty: 1 });
    write(items); open();
    track('AddToCart', { content_ids: [id], value: parseFloat(el.getAttribute('data-price')), currency: 'EUR' });
  }

  function setup(el) {
    if (el.dataset.cartReady) return; el.dataset.cartReady = '1';
    if (CHECKOUT) {
      el.addEventListener('click', function (e) { e.preventDefault(); add(el); });
    } else {
      // pagamenti non ancora attivi: il pulsante porta all'alternativa (Amazon o lista d'attesa)
      var amz = (C.amazon || {})[el.getAttribute('data-add')];
      el.href = amz || el.getAttribute('data-fallback') || '#novita';
      el.textContent = amz ? 'Acquista' : (el.getAttribute('data-fallback-label') || 'Avvisami quando è acquistabile');
      if (amz) { el.target = '_blank'; el.rel = 'noopener'; el.setAttribute('aria-label', 'Acquista ' + el.getAttribute('data-name') + ' su Amazon (si apre in una nuova scheda)'); }
    }
  }
  document.querySelectorAll('[data-add]').forEach(setup);
  // usato da shop-live.js per i prodotti aggiunti dal backoffice
  window.LumenCart = { setup: setup, checkout: CHECKOUT };
  if (cartBtn) cartBtn.addEventListener('click', open);
  if (drawer) {
    drawer.addEventListener('click', function (e) {
      if (e.target.closest('.drawer-close') || e.target.classList.contains('drawer')) return close();
      var row = e.target.closest('.ci'); if (!row) return;
      var items = read(), id = row.getAttribute('data-id');
      if (e.target.closest('[data-rm]')) return write(items.filter(function (i) { return i.id !== id; }));
      var q = e.target.closest('[data-q]');
      if (q) { items.forEach(function (i) { if (i.id === id) i.qty = Math.max(1, Math.min(10, i.qty + Number(q.getAttribute('data-q')))); }); write(items); }
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && document.body.classList.contains('cart-open')) close(); });
    var go = drawer.querySelector('[data-checkout]');
    var msg = drawer.querySelector('.drawer-msg');
    if (go) go.addEventListener('click', function () {
      var items = read(); if (!items.length) return;
      go.disabled = true; go.textContent = 'Un attimo…'; msg.textContent = '';
      track('InitiateCheckout', { value: items.reduce(function (a, i) { return a + i.qty * i.price; }, 0) / 100, currency: 'EUR' });
      fetch('/api/checkout', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ items: items.map(function (i) { return { id: i.id, qty: i.qty }; }) }) })
        .then(function (r) { return r.json(); })
        .then(function (d) { if (d.url) location.href = d.url; else throw d; })
        .catch(function (d) { go.disabled = false; go.textContent = 'Vai al pagamento'; msg.textContent = (d && d.errore) || 'Qualcosa non ha funzionato: riprova tra poco.'; });
    });
  }
  if (qs.get('carrello') === 'aperto' && CHECKOUT) open();
  if (location.pathname.indexOf('/grazie/') === 0 && qs.get('ordine')) store(KEY, '[]');
  render();

  // ---------- categorie dello shop ----------
  // Ogni categoria ha il suo link (/shop/#digitali). shop-live.js richiama LumenCategorie() quando aggiunge schede o categorie.
  var filtri = document.querySelector('.filters');
  if (filtri) {
    var bottone = function (f) { return Array.prototype.filter.call(filtri.querySelectorAll('[data-filter]'), function (b) { return b.getAttribute('data-filter') === f; })[0]; };
    var applica = function () {
      var b = bottone(location.hash.slice(1)) || bottone(''), f = b.getAttribute('data-filter');
      filtri.querySelectorAll('[data-filter]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      var schede = Array.prototype.slice.call(document.querySelectorAll('.shop-grid .pcard'));
      var dentro = function (c, k) { return (' ' + c.getAttribute('data-cat') + ' ').indexOf(' ' + k + ' ') >= 0; };
      var attiva = function (c) { return c.getAttribute('data-off') !== '1'; };
      schede.forEach(function (c) { c.hidden = !attiva(c) || (!!f && !dentro(c, f)); });
      // quanti prodotti ci sono in ogni categoria ("Tutto" non conta quelli in arrivo)
      filtri.querySelectorAll('[data-filter]').forEach(function (x) {
        var k = x.getAttribute('data-filter'), n = x.querySelector('small');
        if (n) n.textContent = schede.filter(function (c) { return attiva(c) && !c.classList.contains('pquiz') && (k ? dentro(c, k) : !dentro(c, 'arrivo')); }).length;
      });
      var arrivi = document.querySelector('.arrivi');
      if (arrivi) arrivi.hidden = !arrivi.querySelector('.pcard:not([hidden])');
    };
    filtri.addEventListener('click', function (e) {
      var b = e.target.closest('[data-filter]'); if (!b) return;
      var f = b.getAttribute('data-filter');
      history.replaceState(null, '', location.pathname + location.search + (f ? '#' + f : ''));
      applica();
    });
    window.addEventListener('hashchange', function () {
      applica();
      if (bottone(location.hash.slice(1))) filtri.closest('section').scrollIntoView();
    });
    window.LumenCategorie = applica;
    applica();
  }

  // ---------- popup di benvenuto ----------
  var pop = document.querySelector('.welcome');
  var popOn = (C.benvenuto && C.benvenuto.attivo) || store('lumen-anteprima-popup') === '1';
  if (pop && popOn && !store('lumen-benvenuto') && !/^\/(admin|grazie|risorse|kakebo-2027\/inizia)/.test(location.pathname)) {
    var shown = false;
    var show = function () { if (shown) return; shown = true; pop.hidden = false; requestAnimationFrame(function () { pop.classList.add('show'); }); };
    setTimeout(show, (C.benvenuto && C.benvenuto.dopoSecondi || 15) * 1000);
    window.addEventListener('scroll', function () { if (window.scrollY > document.body.scrollHeight * 0.45) show(); }, { passive: true });
    pop.addEventListener('click', function (e) {
      if (e.target.closest('[data-welcome-close]') || e.target === pop) { pop.classList.remove('show'); setTimeout(function () { pop.hidden = true; }, 250); store('lumen-benvenuto', 'chiuso'); }
    });
    pop.querySelector('form').addEventListener('submit', function () { store('lumen-benvenuto', 'iscritto'); });
  }
})();
