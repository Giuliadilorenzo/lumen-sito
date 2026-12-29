/* Lumen · foglio adesivi Vita vera: allinea prezzo e disponibilità al back office e mostra gli avvisi del pagamento. */
(function () {
  var eur = function (x) { return x.toFixed(2).replace('.', ',') + ' €'; };
  var msg = document.querySelector('[data-foglio-avviso]');
  var AVVISI = {
    occupato: 'Qualcuno lo sta acquistando proprio adesso. Se non completa il pagamento, torna disponibile entro 45 minuti.',
    esaurito: 'Il foglio è appena stato venduto.',
    pausa: 'Il pagamento non è disponibile in questo momento: riprova tra poco o scrivi a ciao@ehilumen.com.'
  };
  var a = new URLSearchParams(location.search).get('avviso');
  if (msg && AVVISI[a]) msg.textContent = AVVISI[a];
  fetch('/api/foglio-vita-vera', { headers: { accept: 'application/json' } }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
    if (d.prezzo) document.querySelectorAll('[data-foglio-prezzo]').forEach(function (el) { el.textContent = eur(d.prezzo); });
    if (d.prezzo) document.querySelectorAll('form[data-checkout="foglio-vita-vera"]').forEach(function (f) { f.dataset.price = d.prezzo.toFixed(2); });
    document.querySelectorAll('[data-foglio-scorte]').forEach(function (el) {
      el.textContent = d.scorte < 1 ? 'Esaurito' : d.scorte === 1 ? 'Quasi esauriti · 1 disponibile' : d.scorte + ' disponibili';
    });
    if (d.scorte > 0) return;
    document.querySelectorAll('[data-foglio-compra]').forEach(function (el) { el.outerHTML = '<span class="btn btn-line ' + (el.classList.contains('pbtn') ? 'pbtn' : '') + '" aria-disabled="true">Esaurito</span>'; });
    document.querySelectorAll('[data-foglio-bollino],[data-foglio-vendita]').forEach(function (el) { el.hidden = true; });
    document.querySelectorAll('[data-foglio-finito]').forEach(function (el) { el.hidden = false; });
  }).catch(function () {});
})();
