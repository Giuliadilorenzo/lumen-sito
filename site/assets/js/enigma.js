/* Lumen · il primo caso di "Visualizzato alle 23:47" da giocare sulla pagina. */
(function () {
  var lista = document.querySelector('.v47-lista'); if (!lista) return;
  var esito = document.querySelector('.v47-esito');
  lista.addEventListener('click', function (e) {
    var b = e.target.closest('.v47-s'); if (!b || lista.hasAttribute('data-risolto')) return;
    var si = b.hasAttribute('data-si');
    lista.querySelectorAll('.v47-s').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    b.classList.add(si ? 'si' : 'no');
    esito.className = 'v47-esito ' + (si ? 'si' : 'no');
    esito.textContent = b.getAttribute('data-esito');
    if (!si) return;
    lista.setAttribute('data-risolto', '');
    var ora = document.createElement('small'); ora.textContent = '23:47 · visualizzato'; esito.appendChild(ora);
  });
})();
