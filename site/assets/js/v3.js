/* lumen · versione 3: interazioni "spinte".
   Tutto è decorativo: se questo file non si carica, il sito funziona uguale. */
(function () {
  var doc = document.documentElement;
  var calmo = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(pointer: fine)').matches;
  var COLORI = ['#2B4BF2', '#F7A8C8', '#D6F27E', '#141414'];
  var STELLA = 'M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z';
  doc.classList.add('v3');

  /* 1. Adesivi trascinabili (hero e foglio adesivi) */
  var z = 10;
  document.querySelectorAll('[data-drag]').forEach(function (el) {
    var sx, sy, ox = 0, oy = 0, attivo = false;
    el.style.touchAction = 'none';
    el.addEventListener('pointerdown', function (e) {
      if (e.button !== 0) return;
      attivo = true; sx = e.clientX - ox; sy = e.clientY - oy;
      el.setPointerCapture(e.pointerId);
      el.classList.add('is-drag'); el.style.zIndex = ++z;
      var hint = document.querySelector('.drag-hint'); if (hint) hint.classList.add('gone');
    });
    el.addEventListener('pointermove', function (e) {
      if (!attivo) return;
      ox = e.clientX - sx; oy = e.clientY - sy;
      el.style.setProperty('--dx', ox + 'px'); el.style.setProperty('--dy', oy + 'px');
    });
    function fine_() { if (!attivo) return; attivo = false; el.classList.remove('is-drag'); if (!calmo) burst(el.getBoundingClientRect(), 6); }
    el.addEventListener('pointerup', fine_); el.addEventListener('pointercancel', fine_);
    el._reset = function () { ox = oy = 0; el.style.setProperty('--dx', '0px'); el.style.setProperty('--dy', '0px'); };
  });
  var reset = document.querySelector('[data-sheet-reset]');
  if (reset) reset.addEventListener('click', function () {
    document.querySelectorAll('[data-sheet] [data-drag]').forEach(function (el) { el._reset && el._reset(); });
  });

  /* 2. Esplosione di stelline */
  function burst(r, n) {
    var cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    for (var i = 0; i < n; i++) {
      var s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      s.setAttribute('viewBox', '0 0 100 100'); s.setAttribute('class', 'spark-fx'); s.setAttribute('aria-hidden', 'true');
      s.innerHTML = '<path d="' + STELLA + '" fill="' + COLORI[i % COLORI.length] + '"/>';
      var a = (Math.PI * 2 * i) / n + Math.random() * .6, d = 40 + Math.random() * 50, sz = 10 + Math.random() * 14;
      s.style.cssText = 'left:' + cx + 'px;top:' + cy + 'px;width:' + sz + 'px;height:' + sz + 'px;--tx:' + Math.cos(a) * d + 'px;--ty:' + Math.sin(a) * d + 'px';
      document.body.appendChild(s);
      setTimeout(s.remove.bind(s), 750);
    }
  }
  if (!calmo) document.addEventListener('click', function (e) {
    var t = e.target.closest('.btn, .pcard .pimg, .cats-nav a, .bollino, .logo');
    if (t) burst({ left: e.clientX, top: e.clientY, width: 0, height: 0 }, 8);
  });

  /* 3. Inclinazione 3D di copertine e card (solo con il mouse) */
  if (fine && !calmo) document.querySelectorAll('.pcard .pimg, .feature, .cats-nav a, .pillar').forEach(function (el) {
    el.addEventListener('pointermove', function (e) {
      var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      el.style.transform = 'perspective(700px) rotateX(' + (-y * 10) + 'deg) rotateY(' + (x * 12) + 'deg) translateY(-4px)';
    });
    el.addEventListener('pointerleave', function () { el.style.transform = ''; });
  });

  /* 4. Il libro in apertura segue il mouse */
  var hero = document.querySelector('.hero3'), book = hero && hero.querySelector('.book');
  if (hero && book && fine && !calmo) {
    hero.addEventListener('pointermove', function (e) {
      var x = e.clientX / window.innerWidth - .5, y = e.clientY / window.innerHeight - .5;
      book.style.transform = 'rotate(' + (3 + x * 6) + 'deg) translate(' + x * 18 + 'px,' + y * 14 + 'px)';
    });
  }

  /* 5. I bollini girano mentre scorri */
  if (!calmo) {
    var tick = false;
    window.addEventListener('scroll', function () {
      if (tick) return; tick = true;
      requestAnimationFrame(function () { doc.style.setProperty('--sy', window.scrollY); tick = false; });
    }, { passive: true });
  }

  /* 6. Comparsa allo scroll */
  if ('IntersectionObserver' in window && !calmo) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('main section h2, .cats-nav > a, .promise > div, .steps-mini li, .sheet, .photo, .mosaic > *').forEach(function (el, i) {
      el.classList.add('rv'); el.style.setProperty('--d', (i % 6) * 70 + 'ms'); io.observe(el);
    });
  }
})();

/* Quiz della home "Che anno sarà il tuo 2027?"
   Vince la risposta più scelta, a pari merito l'ultima. Chi vuole giocare ("g") in una delle prime due domande
   sceglie il libro nella terza: quella risposta decide da sola, tranne "altro" che torna all'altra preferenza. */
(function () {
  var box = document.querySelector('[data-quiz]'); if (!box) return;
  var qs = box.querySelectorAll('.qz-q:not([data-giochi])'), giochi = box.querySelector('[data-giochi]');
  var altro = giochi.querySelector('[data-v="altro"]'), voti = [], amazon = (window.LUMEN || {}).amazon || {};
  box.querySelectorAll('[data-se-amazon]').forEach(function (o) { if (!amazon[o.getAttribute('data-se-amazon')]) o.remove(); });
  function mostra(q) { box.querySelectorAll('.qz-q').forEach(function (x) { x.classList.toggle('on', x === q); }); }
  function domanda() {
    var i = voti.length, g = voti.filter(function (v) { return v === 'g'; }).length;
    if (i === 2 && g) { altro.hidden = g === 2; return giochi; }
    return qs[i];
  }
  function vincitore() {
    var ultimo = voti[2];
    if (ultimo === 'altro') return voti[0] === 'g' ? voti[1] : voti[0];
    if (voti.indexOf('g') > -1) return ultimo;
    return voti[0] === voti[1] ? voti[0] : ultimo;
  }
  function fine() {
    var best = vincitore();
    mostra(null);
    box.querySelectorAll('.qz-res').forEach(function (r) { r.hidden = r.getAttribute('data-res') !== best; });
    if (window.gtag) try { window.gtag('event', 'quiz_home', { risultato: best }); } catch (e) {}
  }
  box.addEventListener('click', function (e) {
    var o = e.target.closest('.qz-o');
    if (o) { voti.push(o.getAttribute('data-v')); if (voti.length < 3) mostra(domanda()); else fine(); return; }
    if (e.target.closest('[data-qz-reset]')) {
      voti = []; box.querySelectorAll('.qz-res').forEach(function (r) { r.hidden = true; }); mostra(qs[0]);
    }
  });
  mostra(qs[0]);
})();

/* Open call illustratori: la copertina bianca su cui si disegna davvero */
(function () {
  var box = document.querySelector('[data-disegna]');
  if (!box) return;
  var cv = box.querySelector('canvas'), ctx = cv.getContext('2d'), colore = '#2B4BF2', ultimo = null;
  ctx.lineWidth = 9; ctx.lineCap = ctx.lineJoin = 'round';
  // offsetX/offsetY tengono conto della rotazione della copertina
  function punto(e) { return { x: e.offsetX * cv.width / cv.offsetWidth, y: e.offsetY * cv.height / cv.offsetHeight }; }
  function tratto(a, b) { ctx.strokeStyle = colore; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); }
  cv.addEventListener('pointerdown', function (e) {
    if (e.button) return;
    cv.setPointerCapture(e.pointerId); box.classList.add('via'); ultimo = punto(e); tratto(ultimo, ultimo);
  });
  cv.addEventListener('pointermove', function (e) { if (!ultimo) return; var p = punto(e); tratto(ultimo, p); ultimo = p; });
  ['pointerup', 'pointercancel'].forEach(function (t) { cv.addEventListener(t, function () { ultimo = null; }); });
  box.querySelectorAll('[data-colore]').forEach(function (b) {
    b.addEventListener('click', function () {
      colore = b.dataset.colore;
      box.querySelectorAll('[data-colore]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
    });
  });
  box.querySelector('[data-pulisci]').addEventListener('click', function () { ctx.clearRect(0, 0, cv.width, cv.height); box.classList.remove('via'); });
})();
