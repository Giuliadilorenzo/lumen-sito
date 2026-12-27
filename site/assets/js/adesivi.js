/* Lumen · pagina adesivi: quiz «Che adesivo sei?» e prova degli adesivi sulla copertina. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var D = JSON.parse($('#dati-adesivi').textContent), DIR = '/assets/img/adesivi/fogli/';
  var calmo = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var evento = function (n, p) { if (window.gtag) try { window.gtag('event', n, p); } catch (e) {} };

  /* ---------- foglio scelto: vale per cassetto, modulo e link ---------- */
  var foglio = 'lato-b', libro = 'lato';
  function scegliFoglio(k, iniziale) {
    if (!D.fogli[k]) return;
    foglio = k;
    $$('[data-tab-foglio]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.tabFoglio === k)); });
    var box = $('[data-pezzi]'); box.textContent = '';
    D.fogli[k].pezzi.forEach(function (p) {
      var b = document.createElement('button'), im = new Image();
      b.type = 'button'; b.setAttribute('aria-label', 'Metti in copertina: ' + p[1]);
      im.src = DIR + p[0]; im.alt = ''; im.style.width = Math.max(26, p[2] * 1.9) + 'px';
      b.appendChild(im); b.addEventListener('click', function () { metti(p); });
      box.appendChild(b);
    });
    if (iniziale) return; // finché non si sceglie, l'avviso vale per tutti i fogli
    var f = $('#avvisami input[name=fonte]'); if (f) f.value = 'foglio-' + k;
    var n = $('[data-nome-foglio]'); if (n) n.textContent = 'quando il foglio ' + D.fogli[k].nome + ' è disponibile';
  }
  $$('[data-tab-foglio]').forEach(function (b) { b.addEventListener('click', function () { scegliFoglio(b.dataset.tabFoglio); }); });
  $$('a[data-foglio]').forEach(function (a) {
    a.addEventListener('click', function () { scegliFoglio(a.dataset.foglio); if (!messi.length) scegliLibro(D.fogli[a.dataset.foglio].libro); });
    // sulla pagina stessa basta l'ancora, senza ricaricare
    a.setAttribute('href', a.hash);
  });

  /* ---------- copertina ---------- */
  var piano = $('[data-libro-box]'), cop = $('[data-copertina]'), stato = $('[data-stato]'), messi = [], giro = 0;
  var POSTI = [[50, 78], [28, 20], [72, 32], [34, 56], [70, 62], [30, 86], [74, 12], [50, 42]];
  function scegliLibro(k) {
    var L = D.libri[k]; if (!L) return; libro = k;
    cop.src = L.img; cop.alt = 'Copertina di ' + L.nome; cop.width = L.w; cop.height = L.h;
    $$('[data-libro]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.libro === k)); });
    messi.forEach(misura);
  }
  $$('[data-libro]').forEach(function (b) { b.addEventListener('click', function () { scegliLibro(b.dataset.libro); }); });
  function misura(m) { m.el.style.width = m.p[2] / D.libri[libro].mm * 100 + '%'; }
  function posa(m) { m.el.style.left = m.x + '%'; m.el.style.top = m.y + '%'; m.el.style.rotate = m.r + 'deg'; }
  function aggiorna() { ['salva', 'togli', 'svuota'].forEach(function (k) { $('[data-' + k + ']').disabled = !messi.length; }); }
  function togli(m) { messi = messi.filter(function (x) { return x !== m; }); m.el.remove(); aggiorna(); }
  function limita(v) { return Math.max(0, Math.min(100, v)); }
  function metti(p) {
    var q = POSTI[giro++ % POSTI.length], el = document.createElement('button'), im = new Image();
    var m = { p: p, x: q[0], y: q[1], r: Math.round((Math.random() * 16 - 8) * 10) / 10, el: el };
    el.type = 'button'; el.className = 'ad-messo'; el.setAttribute('aria-label', p[1] + ': sposta con le frecce, Canc per togliere');
    im.src = DIR + p[0]; im.alt = ''; im.draggable = false; el.appendChild(im);
    if (!calmo) el.classList.add('pop');
    misura(m); posa(m); piano.appendChild(el); messi.push(m); aggiorna();
    stato.textContent = '“' + p[1] + '” è in copertina.';
    var via = null;
    el.addEventListener('pointerdown', function (e) {
      if (e.button) return;
      el.setPointerCapture(e.pointerId); via = { cx: e.clientX, cy: e.clientY, x: m.x, y: m.y };
      piano.appendChild(el); messi.push(messi.splice(messi.indexOf(m), 1)[0]);
    });
    el.addEventListener('pointermove', function (e) {
      if (!via) return; var r = piano.getBoundingClientRect();
      m.x = limita(via.x + (e.clientX - via.cx) / r.width * 100); m.y = limita(via.y + (e.clientY - via.cy) / r.height * 100); posa(m);
    });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (t) { el.addEventListener(t, function () { via = null; }); });
    el.addEventListener('keydown', function (e) {
      var d = { ArrowLeft: [-2, 0], ArrowRight: [2, 0], ArrowUp: [0, -2], ArrowDown: [0, 2] }[e.key];
      if (d) { e.preventDefault(); m.x = limita(m.x + d[0]); m.y = limita(m.y + d[1]); posa(m); }
      else if (e.key === 'Delete' || e.key === 'Backspace') { e.preventDefault(); togli(m); }
    });
  }
  $('[data-togli]').addEventListener('click', function () { if (messi.length) togli(messi[messi.length - 1]); stato.textContent = ''; });
  $('[data-svuota]').addEventListener('click', function () { messi.slice().forEach(togli); giro = 0; stato.textContent = ''; });

  /* ---------- immagine 9:16 da condividere ---------- */
  function carica(src) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = src; }); }
  $('[data-salva]').addEventListener('click', function () {
    var b = this, L = D.libri[libro]; b.disabled = true; stato.textContent = 'Preparo l’immagine…';
    Promise.all([carica(L.img), document.fonts.load('800 84px Gabarito'), document.fonts.load('600 46px Figtree')].concat(messi.map(function (m) { return carica(DIR + m.p[0]); }))).then(function (r) {
      var c = document.createElement('canvas'), x = c.getContext('2d'); c.width = 1080; c.height = 1920;
      x.fillStyle = '#E6EBFC'; x.fillRect(0, 0, 1080, 1920);
      var h = 1240, w = h * L.w / L.h, ox = (1080 - w) / 2, oy = 380;
      x.fillStyle = '#1E2140'; x.textAlign = 'center'; x.font = '800 84px Gabarito'; x.fillText('La mia agenda, vestita.', 540, 270);
      x.font = '600 46px Figtree'; x.fillText('ehilumen.com', 540, 1770);
      x.save(); x.shadowColor = 'rgba(30,33,64,.28)'; x.shadowBlur = 50; x.shadowOffsetY = 24; x.drawImage(r[0], ox, oy, w, h); x.restore();
      messi.forEach(function (m, i) {
        var im = r[i + 3], sw = m.p[2] / L.mm * w, sh = sw * im.height / im.width;
        x.save(); x.translate(ox + m.x / 100 * w, oy + m.y / 100 * h); x.rotate(m.r * Math.PI / 180);
        x.shadowColor = 'rgba(20,20,20,.2)'; x.shadowBlur = 10; x.shadowOffsetY = 4; x.drawImage(im, -sw / 2, -sh / 2, sw, sh); x.restore();
      });
      return new Promise(function (ok, no) { c.toBlob(function (f) { f ? ok(f) : no(); }, 'image/png'); });
    }).then(function (f) {
      var a = document.createElement('a'); a.href = URL.createObjectURL(f); a.download = 'la-mia-agenda-lumen.png'; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 10000);
      stato.textContent = 'Fatto: è un’immagine verticale, pronta per le storie.'; evento('adesivi_salva', { foglio: foglio, libro: libro });
    }).catch(function () { stato.textContent = 'Non siamo riusciti a preparare l’immagine. Riprova.'; }).then(function () { b.disabled = !messi.length; });
  });

  /* ---------- quiz ---------- */
  var box = $('[data-quiz-adesivi]'), qs = $$('.qz-q', box), voti = [];
  function mostra(n) { qs.forEach(function (q, j) { q.classList.toggle('on', j === n); }); }
  function esito(k, fuoco) {
    mostra(-1);
    $$('.qz-res', box).forEach(function (r) { r.hidden = r.dataset.res !== k; if (!r.hidden && fuoco) r.focus({ preventScroll: true }); });
    scegliFoglio(k); if (!messi.length) scegliLibro(D.fogli[k].libro);
  }
  box.addEventListener('click', function (e) {
    var o = e.target.closest('.qz-o'), s = e.target.closest('[data-condividi]');
    if (o) {
      voti.push(o.dataset.v);
      if (voti.length < qs.length) { mostra(voti.length); var p = $('.qz-o', qs[voti.length]); if (p && e.detail === 0) p.focus(); return; }
      // a pari merito vince la risposta più recente
      var c = {}, best = null; voti.forEach(function (v) { c[v] = (c[v] || 0) + 1; });
      voti.slice().reverse().forEach(function (v) { if (best === null || c[v] > c[best]) best = v; });
      esito(best, true); evento('quiz_adesivi', { risultato: best });
      if (box.getBoundingClientRect().top < 0) box.scrollIntoView();
    } else if (s) {
      var k = s.dataset.condividi, url = location.origin + location.pathname + '?sei=' + k, msg = $('[data-condiviso]', s.closest('.qz-res'));
      var testo = 'Il mio foglio adesivi è ' + D.fogli[k].nome + '. E il tuo?';
      if (navigator.share) navigator.share({ text: testo, url: url }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(testo + ' ' + url).then(function () { msg.textContent = 'Link copiato.'; }, function () { msg.textContent = url; });
      else msg.textContent = url;
    } else if (e.target.closest('[data-qz-reset]')) {
      voti = []; $$('.qz-res', box).forEach(function (r) { r.hidden = true; }); mostra(0);
    }
  });

  var q = new URLSearchParams(location.search);
  mostra(0); scegliFoglio('lato-b', true); aggiorna();
  if (D.fogli[q.get('sei')]) esito(q.get('sei'), false);
  else if (D.fogli[q.get('foglio')]) { scegliFoglio(q.get('foglio')); scegliLibro(D.fogli[q.get('foglio')].libro); }
})();
