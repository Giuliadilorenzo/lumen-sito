/* Lumen · il primo processo di "Vostro Onore, è stata lei" da giocare sulla pagina. */
(function () {
  var verb = document.querySelector('.vo-verb'); if (!verb) return;
  var voci = verb.querySelectorAll('input[data-punti]'), tot = document.getElementById('vo-tot');
  var esito = document.getElementById('vo-esito'), pene = document.getElementById('vo-pene');
  var istr = document.getElementById('vo-istr'), testo = pene.querySelector('.vo-pena'), numeri = pene.querySelectorAll('.vo-num');
  function somma() { var s = 0; voci.forEach(function (v) { if (v.checked) s += Number(v.dataset.punti); }); return s; }
  function azzera() {
    tot.textContent = String(somma()).replace('-', '−');
    esito.textContent = ''; esito.className = 'vo-esito'; pene.hidden = true; testo.textContent = '';
    numeri.forEach(function (n) { n.setAttribute('aria-pressed', 'false'); });
  }
  voci.forEach(function (v) { v.addEventListener('change', azzera); });
  document.getElementById('vo-sentenza').addEventListener('click', function () {
    azzera();
    var s = somma(), assolta = s <= 0, b = document.createElement('b');
    b.textContent = assolta ? 'assolta' : 'colpevole';
    esito.className = 'vo-esito ' + (assolta ? 'no' : 'si');
    esito.append(b, document.createTextNode(assolta ? 'La pena tocca all’accusa. La prossima volta servono prove migliori.' : s < 6 ? 'Le tocca una pena.' : 'Le toccano due pene. Se le è cercate.'));
    istr.textContent = assolta ? 'Fai dire un numero all’accusa.' : s < 6 ? 'Fai dire un numero all’imputata.' : 'Fai dire due numeri all’imputata, uno alla volta.';
    pene.hidden = false;
  });
  pene.addEventListener('click', function (e) {
    var n = e.target.closest('.vo-num'); if (!n) return;
    numeri.forEach(function (x) { x.setAttribute('aria-pressed', x === n ? 'true' : 'false'); });
    testo.textContent = n.dataset.pena;
  });
  azzera();
})();
