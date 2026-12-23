/* Lumen · carrello laterale di Kakebo in due.
   Ogni link con data-due apre il pannello. Il pagamento Stripe si carica dentro il pannello;
   se non è possibile (chiave pubblica mancante, script bloccato) si passa alla pagina di Stripe. */
(function () {
  var box = document.getElementById('due-carrello');
  if (!box || !box.showModal) return;
  var form = box.querySelector('form'), btn = form.querySelector('button[type=submit]'), msg = box.querySelector('.due-msg');
  var paga = box.querySelector('.due-paga'), titolo = box.querySelector('h2');
  var track = window.lumenTrack || function () {};
  var etichetta = btn.textContent, checkout = null, script = null;
  var PREZZO = parseFloat(form.dataset.price);

  function passo(n) { box.dataset.passo = n; box.scrollTop = 0; }
  function smonta() { if (checkout) { checkout.destroy(); checkout = null; } }
  function stripeJs() {
    if (window.Stripe) return Promise.resolve();
    if (!script) script = new Promise(function (ok, no) {
      var s = document.createElement('script'); s.src = 'https://js.stripe.com/endive/stripe.js';
      s.onload = ok; s.onerror = function () { script = null; s.remove(); no(new Error('stripe')); };
      document.head.appendChild(s);
    });
    return script;
  }
  function apri(e) {
    e.preventDefault();
    if (box.dataset.passo !== '1') { smonta(); titolo.textContent = 'Il tuo carrello'; passo('1'); }
    msg.textContent = '';
    box.showModal();
    track('AddToCart', { content_ids: ['kakebo-in-due'], content_type: 'product', value: PREZZO, currency: 'EUR' });
  }
  document.querySelectorAll('[data-due]').forEach(function (a) { a.addEventListener('click', apri); });
  box.querySelector('.drawer-close').addEventListener('click', function () { box.close(); });
  box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
  box.querySelector('[data-indietro]').addEventListener('click', function () { smonta(); titolo.textContent = 'Il tuo carrello'; passo('1'); });

  function manda(extra) {
    var d = new FormData(form); d.append('modo', extra);
    return fetch(form.action, { method: 'POST', body: d }).then(function (r) { return r.json(); });
  }
  function vaiAStripe() { return manda('pagina').then(function (d) { if (!d.url) throw d; location.href = d.url; }); }
  function libera() { btn.disabled = false; btn.textContent = etichetta; }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    btn.disabled = true; btn.textContent = 'Un attimo…'; msg.textContent = '';
    manda('pannello').then(function (d) {
      if (d.url) { location.href = d.url; return; }
      if (!d.segreto) throw d;
      return stripeJs().then(function () {
        var stripe = window.Stripe(d.chiave);
        var crea = stripe.createEmbeddedCheckoutPage || stripe.initEmbeddedCheckout;
        return crea.call(stripe, { clientSecret: d.segreto, onComplete: function () { fatto(d.id); } });
      }).then(function (c) {
        if (!box.open) { c.destroy(); libera(); return; }
        checkout = c; titolo.textContent = 'Pagamento'; passo('2'); c.mount(paga); libera();
      }, vaiAStripe);
    }).catch(function (d) { libera(); msg.textContent = (d && d.errore) || 'Qualcosa non ha funzionato: riprova tra poco.'; });
  });

  function fatto(id) {
    smonta(); titolo.textContent = 'Fatto. È vostro.'; passo('3');
    track('Purchase', { content_ids: ['kakebo-in-due'], content_type: 'product', value: PREZZO, currency: 'EUR' }, { eventID: id });
    var link = box.querySelector('[data-copia]'), attesa = box.querySelector('[data-attesa]'), giri = 0;
    (function chiedi() {
      fetch('/api/kakebo-in-due?stato=' + encodeURIComponent(id)).then(function (r) { return r.json(); }).catch(function () { return {}; }).then(function (d) {
        if (d.link) { link.href = d.link; link.hidden = false; attesa.hidden = true; return; }
        if (++giri < 8) return setTimeout(chiedi, 1500);
        attesa.textContent = 'Il link arriva via email tra poco. Se non lo vedi, scrivi a ciao@ehilumen.com: non pagare di nuovo.';
      });
    })();
  }
})();
