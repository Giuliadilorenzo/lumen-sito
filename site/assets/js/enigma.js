/* Lumen · i casi da giocare sulla pagina (Visualizzato alle 23:47, Caso Chiuso) e le pagine del libro da ingrandire. */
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
    var ora = document.createElement('small'); ora.textContent = lista.getAttribute('data-firma') || '23:47 · visualizzato'; esito.appendChild(ora);
  });
})();
(function () {
  var zoom = document.querySelector('.cc-zoom'); if (!zoom || !zoom.showModal) return;
  var img = zoom.querySelector('img');
  document.querySelectorAll('.cc-apri').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      img.src = a.getAttribute('href'); img.alt = a.querySelector('img').alt;
      zoom.showModal(); zoom.scrollTop = 0;
    });
  });
  zoom.addEventListener('click', function (e) { if (e.target !== img) zoom.close(); });
})();
