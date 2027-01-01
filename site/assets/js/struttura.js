/* lumen · struttura a riquadri: frecce dei binari, voci a scomparsa, barra d'acquisto nelle schede prodotto. */
(function () {
  document.querySelectorAll('.scorre').forEach(function (s) {
    var b = s.querySelector('.binario'), f = s.querySelectorAll('[data-scorri]');
    function stato() {
      f[0].disabled = b.scrollLeft < 4;
      f[1].disabled = b.scrollLeft + b.clientWidth > b.scrollWidth - 4;
    }
    f.forEach(function (x) { x.addEventListener('click', function () {
      b.scrollBy({ left: x.dataset.scorri * (b.firstElementChild.offsetWidth + 12), behavior: 'smooth' });
    }); });
    b.addEventListener('scroll', stato, { passive: true }); window.addEventListener('resize', stato); stato();
  });

  var voci = document.querySelectorAll('.voce button');
  voci.forEach(function (v) { v.addEventListener('click', function () {
    voci.forEach(function (x) { var si = x === v; x.setAttribute('aria-expanded', si); document.getElementById(x.getAttribute('aria-controls')).hidden = !si; });
  }); });

  /* Barra d'acquisto: appare quando il pulsante principale esce dallo schermo e sparisce sul piè di pagina. Il clic passa dal pulsante vero. */
  var buy = document.querySelector('.r .product-intro .buy'), vero = buy && buy.querySelector('.purchase a.btn, .purchase button.btn');
  if (!vero || !('IntersectionObserver' in window)) return;
  var bar = document.createElement('div'), img = document.querySelector('.product-cover img'), prezzo = buy.querySelector('.price');
  bar.className = 'compra-bar';
  if (img) { var i = new Image(); i.src = img.currentSrc || img.src; i.alt = ''; bar.appendChild(i); }
  var n = document.createElement('b'); n.textContent = buy.querySelector('h1').textContent.replace(/\.$/, ''); bar.appendChild(n);
  var b = document.createElement('button'); b.type = 'button'; b.className = 'btn'; bar.appendChild(b);
  b.addEventListener('click', function () {
    if (vero.closest('form')) { buy.scrollIntoView({ behavior: 'smooth' }); return; }
    vero.click();
  });
  document.body.appendChild(bar);
  var su = false, fondo = false;
  function mostra() {
    var t = vero.textContent.trim().split(' · ')[0], p = prezzo ? prezzo.firstChild.textContent.trim() : '';
    b.textContent = p && t.length < 22 ? t + ' · ' + p : t;
    bar.classList.toggle('on', su && !fondo);
  }
  new IntersectionObserver(function (e) { su = !e[0].isIntersecting && e[0].boundingClientRect.top < 0; mostra(); }).observe(vero);
  new IntersectionObserver(function (e) { fondo = e[0].isIntersecting; mostra(); }).observe(document.querySelector('.foot'));
})();

/* In home il menu sta sopra la foto: prende il fondo appena si scorre oltre. */
(function () {
  var apre = document.querySelector('.r .apre'); if (!apre || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (e) { document.body.classList.toggle('giu', !e[0].isIntersecting); }, { rootMargin: '-90px 0px 0px 0px' }).observe(apre);
})();
