/* lumen · backoffice
   Piccola app a pagina singola: ogni sezione ha il suo indirizzo (#/ordini, #/prodotti/caso-chiuso…).
   Tutti i dati passano da /api/admin/*, protetto da Cloudflare Access. */
(function () {
  'use strict';
  var main = document.getElementById('main');
  var C = window.LUMEN || {};
  // Stessa app per due back office separati: /admin/ (Lumen) e /admin/marketing/.
  var MKT = document.documentElement.dataset.ambito === 'marketing';
  function url(path) { return '/api/admin/' + path + (MKT ? (path.indexOf('?') > -1 ? '&' : '?') + 'ambito=marketing' : ''); }

  // ---------- utilità ----------
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function eur(c) { return (Number(c || 0) / 100).toLocaleString('it-IT', { style: 'currency', currency: 'EUR' }); }
  function toDate(d) { if (!d) return null; if (typeof d === 'number') return new Date(d * 1000); return new Date(String(d).replace(' ', 'T') + (String(d).length <= 10 ? 'T00:00:00' : '') + (/Z|[+-]\d\d:?\d\d$/.test(d) ? '' : 'Z')); }
  function giorno(d) { var x = toDate(d); return x ? x.toLocaleDateString('it-IT', { day: 'numeric', month: 'short', year: 'numeric' }) : ''; }
  function quando(d) {
    var x = toDate(d); if (!x) return '';
    var oggi = new Date(); var ieri = new Date(Date.now() - 864e5);
    var ora = x.toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit' });
    if (x.toDateString() === oggi.toDateString()) return 'Oggi alle ' + ora;
    if (x.toDateString() === ieri.toDateString()) return 'Ieri alle ' + ora;
    return x.toLocaleDateString('it-IT', { day: 'numeric', month: 'short' }) + ' alle ' + ora;
  }
  function centFromInput(v) { v = String(v || '').trim().replace(/\./g, '').replace(',', '.'); if (v === '') return null; var n = Math.round(parseFloat(v) * 100); return isFinite(n) ? n : null; }
  function inputFromCent(c) { return c == null || c === '' ? '' : (c / 100).toFixed(2).replace('.', ','); }
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  var toastT;
  function toast(t, err) { var el = $('#toast'); el.textContent = t; el.className = 'toast show' + (err ? ' err' : ''); clearTimeout(toastT); toastT = setTimeout(function () { el.className = 'toast'; }, 2800); }

  function api(path, opt) {
    return fetch(url(path), Object.assign({ credentials: 'same-origin', headers: { 'content-type': 'application/json' } }, opt || {}))
      .then(function (r) {
        if (r.status === 401) { main.innerHTML = emptyBox('Accesso scaduto', 'Ricarica la pagina per entrare di nuovo.'); throw new Error('401'); }
        return r.json().then(function (d) { if (!r.ok && d && d.errore) throw new Error(d.errore); return d; });
      });
  }
  function send(path, method, body) { return api(path, { method: method, body: JSON.stringify(body) }); }

  var STATI_O = {
    ricevuto: ['Da evadere', 'giallo'], in_lavorazione: ['In preparazione', 'blu'], spedito: ['Spedito', 'verde'],
    consegnato: ['Consegnato', 'grigio'], annullato: ['Annullato', 'rosso'], rimborsato: ['Rimborsato', 'grigio'],
  };
  var STATI_P = { attivo: ['Attivo', 'verde'], in_arrivo: ['In arrivo', 'rosa'], nascosto: ['Nascosto', 'grigio'] };
  var STATI_R = { nuova: ['Nuova', 'giallo'], in_corso: ['In corso', 'blu'], chiusa: ['Chiusa', 'grigio'] };
  var FASI = { nuovo: ['Nuovo', 'giallo'], analisi: ['Analisi inviata', 'blu'], preventivo: ['Preventivo', 'rosa'], cliente: ['Cliente', 'verde'], perso: ['Perso', 'grigio'] };
  function pill(map, k) { var s = map[k] || [k, 'grigio']; return '<span class="pill ' + s[1] + '">' + esc(s[0]) + '</span>'; }
  function pagamento(o) { return o.stato === 'rimborsato' ? '<span class="pill grigio">Rimborsato</span>' : o.stato === 'annullato' ? '<span class="pill grigio">Annullato</span>' : '<span class="pill verde">Pagato</span>'; }
  function opts(map, val) { return Object.keys(map).map(function (k) { return '<option value="' + k + '"' + (k === val ? ' selected' : '') + '>' + esc(map[k][0]) + '</option>'; }).join(''); }
  function emptyBox(t, s, art) { return '<div class="empty"><div class="empty-art">' + (art || '<svg width="40" height="40" viewBox="0 0 100 100" aria-hidden="true"><path d="M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z" fill="#2B4BF2"/></svg>') + '</div><b>' + esc(t) + '</b>' + (s ? '<span>' + s + '</span>' : '') + '</div>'; }
  function articoli(o) { return (o.righe || []).map(function (r) { return r.qty + '× ' + r.nome; }).join(', '); }
  function nArticoli(o) { return (o.righe || []).reduce(function (a, r) { return a + r.qty; }, 0); }
  function indirizzo(j, sep) {
    var a = {}; try { a = typeof j === 'string' ? JSON.parse(j || '{}') : (j || {}); } catch (e) {}
    return [a.line1, a.line2, [a.postal_code, a.city, a.state].filter(Boolean).join(' '), a.country === 'IT' ? 'Italia' : a.country].filter(Boolean).map(esc).join(sep || '<br>');
  }
  function thumb(src) { return '<span class="thumb">' + (src ? '<img src="' + esc(src) + '" alt="" loading="lazy">' : '<svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2.5 17 6v8l-7 3.5L3 14V6z" fill="none" stroke="#B8AFA3" stroke-width="1.5"/></svg>') + '</span>'; }
  function header(title, acts, back) {
    return '<div class="ph"><h1>' + (back ? '<a class="back" href="' + back + '" aria-label="Indietro"><svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M12 4 6 10l6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></a>' : '') + title + '</h1>' + (acts ? '<div class="acts">' + acts + '</div>' : '') + '</div>';
  }

  // ---------- conteggi nel menu ----------
  var R = null;
  function riepilogo() {
    return api('riepilogo').then(function (r) {
      R = r;
      $('#utente').textContent = r.utente || '';
      $('#avatar').textContent = (r.utente || 'L').charAt(0).toUpperCase();
      var bo = $('#b-ordini'); bo.textContent = r.daSpedire; bo.hidden = !r.daSpedire;
      var br = $('#b-richieste'); if (br) br.textContent = r.richiesteNuove; if (br) br.hidden = !r.richiesteNuove;
      var bs = $('#b-studio'); if (bs) bs.textContent = r.studioNuovi; if (bs) bs.hidden = !r.studioNuovi;
      return r;
    });
  }

  // =====================================================================
  // HOME
  // =====================================================================
  function vHome() {
    return Promise.all([riepilogo(), api('ordini'), api('prodotti')]).then(function (res) {
      var r = res[0], ordini = res[1].ordini, prodotti = res[2].prodotti;
      var h = new Date().getHours();
      var saluto = h < 13 ? 'Buongiorno' : h < 18 ? 'Buon pomeriggio' : 'Buonasera';
      var esauriti = prodotti.filter(function (p) { return p.stato === 'attivo' && p.scorte !== null && p.scorte <= 0; });
      var bassi = prodotti.filter(function (p) { return p.stato === 'attivo' && p.scorte !== null && p.scorte > 0 && p.scorte <= 5; });
      var todo = [];
      if (r.ordiniNuovi) todo.push(['#/ordini?f=ricevuto', 'var(--lime)', r.ordiniNuovi, r.ordiniNuovi === 1 ? 'ordine da evadere' : 'ordini da evadere']);
      var prep = r.daSpedire - r.ordiniNuovi; if (prep > 0) todo.push(['#/ordini?f=in_lavorazione', 'var(--cobalto-soft)', prep, prep === 1 ? 'ordine in preparazione da spedire' : 'ordini in preparazione da spedire']);
      if (MKT && r.studioNuovi) todo.push(['#/studio?f=nuovo', 'var(--lime)', r.studioNuovi, r.studioNuovi === 1 ? 'nuovo contatto per lo Studio' : 'nuovi contatti per lo Studio']);
      if (MKT && r.studioDaRicontattare) todo.push(['#/studio?f=ricontattare', 'var(--mand-soft)', r.studioDaRicontattare, r.studioDaRicontattare === 1 ? 'contatto dello Studio da risentire' : 'contatti dello Studio da risentire']);
      if (!MKT && r.richiesteNuove) todo.push(['#/richieste', 'var(--gomma-soft)', r.richiesteNuove, r.richiesteNuove === 1 ? 'richiesta nuova a cui rispondere' : 'richieste nuove a cui rispondere']);
      esauriti.forEach(function (p) { todo.push(['#/prodotti/' + encodeURIComponent(p.id), 'var(--mand-soft)', '!', esc(p.nome) + ' è esaurito']); });
      bassi.forEach(function (p) { todo.push(['#/prodotti/' + encodeURIComponent(p.id), '#FFF1C2', p.scorte, 'pezzi rimasti di ' + esc(p.nome)]); });

      var html = '<div class="welcome" style="margin-bottom:18px"><h1>' + saluto + ' <i>✦</i></h1><div class="periodi" role="group" aria-label="Periodo">' +
        ['oggi', '7 giorni', 'mese', 'sempre'].map(function (p, i) { return '<button type="button" data-periodo="' + i + '" aria-pressed="' + (i === 2) + '">' + (p.charAt(0).toUpperCase() + p.slice(1)) + '</button>'; }).join('') + '</div></div>' +
        '<div class="kpis" id="kpis"></div>' +
        '<div class="grid2"><div>' +
        '<div class="card"><div class="card-h"><h2>Vendite degli ultimi 30 giorni</h2><span class="muted small" id="tot30"></span></div><div class="chart" style="position:relative" id="chart"></div></div>' +
        '<div class="card"><div class="card-h" style="padding-bottom:12px"><h2>Ultimi ordini</h2><a class="small" href="#/ordini">Vedi tutti</a></div>' + tabellaOrdini(ordini.slice(0, 6), true) + '</div>' +
        '</div><div>' +
        '<div class="card"><div class="card-h" style="padding-bottom:6px"><h2>Da fare</h2></div><div class="todo">' +
        (todo.length ? todo.map(function (t) { return '<a href="' + t[0] + '"><span class="ic" style="background:' + t[1] + '">' + esc(t[2]) + '</span><span>' + t[3] + '</span><span class="go">›</span></a>'; }).join('') : '<p class="muted" style="padding:6px 18px 16px;margin:0">Tutto in ordine. Nessun ordine da evadere ✦</p>') +
        '</div></div>' +
        (MKT ? '<div class="card card-b"><h2>I contatti</h2>' +
        '<div class="kv"><span class="muted small">Nuovi dal modulo</span><b>' + r.studioNuovi + '</b></div>' +
        '<div class="kv"><span class="muted small">Contatti email</span><b>' + r.iscritti + '</b></div>' +
        '<hr class="hr"><a class="btn" href="#/studio">Apri i contatti</a></div>' :
        '<div class="card card-b"><h2>Il negozio</h2>' +
        '<div class="kv"><span class="muted small">Prodotti in vendita</span><b>' + prodotti.filter(function (p) { return p.stato === 'attivo'; }).length + ' attivi · ' + prodotti.filter(function (p) { return p.stato === 'in_arrivo'; }).length + ' in arrivo</b></div>' +
        '<div class="kv"><span class="muted small">Iscritti alla newsletter</span><b>' + r.iscritti + '</b></div>' +
        '<div class="kv"><span class="muted small">Carrello e pagamenti sul sito</span><b>' + (C.checkout === true ? '<span class="pill verde">Attivi</span>' : '<span class="pill giallo">Spenti</span> <span class="muted small">i pulsanti portano ad Amazon</span>') + '</b></div>' +
        '<hr class="hr"><a class="btn" href="#/prodotti/nuovo">Aggiungi un prodotto</a></div>') +
        '</div></div>';
      main.innerHTML = html;

      var periodi = [
        ['Vendite di oggi', r.oggiCent, r.ordiniOggi],
        ['Vendite degli ultimi 7 giorni', r.settimanaCent, r.ordiniSettimana],
        ['Vendite del mese', r.incassoMeseCent, r.ordiniMese],
        ['Vendite totali', r.totaleCent, r.ordiniTotali],
      ];
      function kpi(i) {
        var p = periodi[i];
        $('#kpis').innerHTML =
          '<div class="kpi"><span>' + p[0] + '</span><b>' + eur(p[1]) + '</b></div>' +
          '<div class="kpi"><span>Ordini</span><b>' + p[2] + '</b></div>' +
          '<div class="kpi"><span>Valore medio ordine</span><b>' + (p[2] ? eur(p[1] / p[2]) : '–') + '</b></div>' +
          '<div class="kpi"><span>Clienti</span><b>' + r.clienti + '</b><small>' + r.iscritti + (r.iscritti === 1 ? ' iscritto' : ' iscritti') + (MKT ? ' via email' : ' alla newsletter') + '</small></div>';
      }
      kpi(2);
      $('.periodi').addEventListener('click', function (e) { var b = e.target.closest('[data-periodo]'); if (!b) return; $$('[data-periodo]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); kpi(Number(b.dataset.periodo)); });
      grafico($('#chart'), r.serie || []);
    });
  }

  function grafico(el, serie) {
    var by = {}; serie.forEach(function (s) { by[s.giorno] = s; });
    var giorni = []; for (var i = 29; i >= 0; i--) { var d = new Date(Date.now() - i * 864e5); var k = d.toISOString().slice(0, 10); giorni.push({ k: k, d: d, v: by[k] ? by[k].cent : 0, n: by[k] ? by[k].ordini : 0 }); }
    var tot = giorni.reduce(function (a, g) { return a + g.v; }, 0);
    $('#tot30').textContent = eur(tot);
    var W = 640, H = 220, pl = 44, pr = 8, pt = 10, pb = 26;
    var max = Math.max.apply(null, giorni.map(function (g) { return g.v; }));
    var step = niceStep(max / 100); var top = Math.max(step * 4, Math.ceil(max / 100 / step) * step) * 100;
    var x = function (i) { return pl + i * (W - pl - pr) / 29; }, y = function (v) { return pt + (H - pt - pb) * (1 - v / top); };
    var pts = giorni.map(function (g, i) { return [x(i), y(g.v)]; });
    var path = pts.map(function (p, i) { return (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1); }).join(' ');
    var area = path + ' L' + x(29) + ' ' + y(0) + ' L' + x(0) + ' ' + y(0) + ' Z';
    var grid = ''; for (var g = 0; g <= 4; g++) { var v = top * g / 4; grid += '<line class="gl" x1="' + pl + '" x2="' + (W - pr) + '" y1="' + y(v) + '" y2="' + y(v) + '"/><text class="ax" x="' + (pl - 8) + '" y="' + (y(v) + 4) + '" text-anchor="end">' + Math.round(v / 100) + ' €</text>'; }
    var lab = [0, 7, 14, 21, 29].map(function (i) { return '<text class="ax" x="' + x(i) + '" y="' + (H - 6) + '" text-anchor="middle">' + giorni[i].d.toLocaleDateString('it-IT', { day: 'numeric', month: 'short' }) + '</text>'; }).join('');
    el.innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="none" role="img" aria-label="Vendite giornaliere degli ultimi 30 giorni, totale ' + eur(tot) + '">' +
      '<defs><linearGradient id="gA" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2B4BF2" stop-opacity=".22"/><stop offset="1" stop-color="#2B4BF2" stop-opacity="0"/></linearGradient></defs>' +
      grid + lab + '<path d="' + area + '" fill="url(#gA)"/><path d="' + path + '" fill="none" stroke="#2B4BF2" stroke-width="2.2" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>' +
      '<line id="cx" y1="' + pt + '" y2="' + (H - pb) + '" stroke="#141414" stroke-opacity=".25" style="display:none"/><circle id="cd" r="4.5" fill="#2B4BF2" stroke="#fff" stroke-width="2" style="display:none"/>' +
      '<rect x="' + pl + '" y="0" width="' + (W - pl - pr) + '" height="' + H + '" fill="transparent" id="hit"/></svg><div class="chart-tip" id="tip"></div>';
    var svg = el.querySelector('svg'), tip = el.querySelector('#tip');
    svg.addEventListener('mousemove', function (e) {
      var b = svg.getBoundingClientRect(); var sx = (e.clientX - b.left) / b.width * W;
      var i = Math.max(0, Math.min(29, Math.round((sx - pl) / ((W - pl - pr) / 29)))); var p = pts[i], gg = giorni[i];
      var cx = svg.querySelector('#cx'), cd = svg.querySelector('#cd');
      cx.setAttribute('x1', p[0]); cx.setAttribute('x2', p[0]); cx.style.display = ''; cd.setAttribute('cx', p[0]); cd.setAttribute('cy', p[1]); cd.style.display = '';
      tip.style.display = 'block'; tip.style.left = (p[0] / W * b.width + 18) + 'px'; tip.style.top = (p[1] / H * b.height + 8) + 'px';
      tip.textContent = gg.d.toLocaleDateString('it-IT', { weekday: 'short', day: 'numeric', month: 'short' }) + ' · ' + eur(gg.v) + ' · ' + gg.n + (gg.n === 1 ? ' ordine' : ' ordini');
    });
    svg.addEventListener('mouseleave', function () { tip.style.display = 'none'; svg.querySelector('#cx').style.display = 'none'; svg.querySelector('#cd').style.display = 'none'; });
  }
  function niceStep(v) { var s = [5, 10, 20, 25, 50, 100, 200, 250, 500, 1000]; for (var i = 0; i < s.length; i++) if (v / 4 <= s[i]) return s[i]; return 2000; }

  // =====================================================================
  // ORDINI
  // =====================================================================
  function tabellaOrdini(list, compatta) {
    if (!list.length) return emptyBox('Ancora nessun ordine', MKT ? 'Appena qualcuno compra Creator Desk, l’ordine compare qui.' : 'Appena qualcuno compra dallo shop, l’ordine compare qui.');
    return '<div class="tbl-wrap"><table class="t"><thead><tr><th>Ordine</th><th>Data</th><th>Cliente</th><th class="num">Totale</th><th>Pagamento</th><th>Evasione</th>' + (compatta ? '' : '<th>Articoli</th>') + '</tr></thead><tbody>' +
      list.map(function (o) {
        return '<tr data-href="#/ordini/' + o.id + '"><td class="strong"><a href="#/ordini/' + o.id + '">#' + (1000 + o.id) + '</a></td><td class="muted">' + quando(o.creato_il) + '</td><td>' + esc(o.cliente_nome || o.cliente_email || '–') + '</td>' +
          '<td class="num">' + eur(o.importo_cent) + '</td><td>' + pagamento(o) + '</td><td>' + pill(STATI_O, o.stato) + '</td>' +
          (compatta ? '' : '<td class="muted small">' + nArticoli(o) + (nArticoli(o) === 1 ? ' articolo' : ' articoli') + '<br>' + esc(articoli(o)) + '</td>') + '</tr>';
      }).join('') + '</tbody></table></div>';
  }

  function vOrdini(q) {
    return api('ordini').then(function (r) {
      var all = r.ordini, f = q.f || '', cerca = q.q || '';
      var tabs = [['', 'Tutti'], ['ricevuto', 'Da evadere'], ['in_lavorazione', 'In preparazione'], ['spedito', 'Spediti'], ['consegnato', 'Consegnati'], ['annullato', 'Annullati']];
      var count = function (k) { return k ? all.filter(function (o) { return o.stato === k; }).length : all.length; };
      main.innerHTML = header('Ordini', '<a class="btn" href="' + url('ordini?formato=csv') + '">Esporta CSV</a>') +
        '<div class="card"><div class="tabs" role="group" aria-label="Filtra per stato">' + tabs.map(function (t) { var n = count(t[0]); return '<button type="button" data-f="' + t[0] + '" aria-pressed="' + (t[0] === f) + '">' + t[1] + (n && t[0] ? '<span class="n">' + n + '</span>' : '') + '</button>'; }).join('') + '</div>' +
        '<div class="filterbar"><input type="search" id="q" placeholder="Cerca per numero, cliente, email o prodotto" value="' + esc(cerca) + '" aria-label="Cerca negli ordini"></div><div id="lista"></div></div>';
      function draw() {
        var t = $('#q').value.trim().toLowerCase();
        var list = all.filter(function (o) {
          if (f && o.stato !== f) return false;
          if (!t) return true;
          return ('#' + (1000 + o.id) + ' ' + (o.cliente_nome || '') + ' ' + (o.cliente_email || '') + ' ' + articoli(o) + ' ' + (o.tracking || '')).toLowerCase().indexOf(t) > -1;
        });
        $('#lista').innerHTML = tabellaOrdini(list);
      }
      $('.tabs').addEventListener('click', function (e) { var b = e.target.closest('[data-f]'); if (!b) return; f = b.dataset.f; $$('[data-f]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); draw(); });
      $('#q').addEventListener('input', draw);
      draw();
    });
  }

  function vOrdine(id) {
    return api('ordini?id=' + encodeURIComponent(id)).then(function (r) {
      var o = r.ordine;
      var tl = [['Ordine effettuato e pagato con Stripe', o.creato_il, true]];
      if (o.aggiornato_il && o.stato !== 'ricevuto') tl.unshift(['Stato cambiato in «' + STATI_O[o.stato][0] + '»' + (o.tracking ? ', tracking ' + o.tracking : ''), o.aggiornato_il, true]);
      var foto = o.righe.length === 1 ? o.prodotto_foto : '';
      var digitale = o.prodotto_linea === 'digitale';
      main.className = 'main narrow';
      main.innerHTML = header('#' + (1000 + o.id) + ' ' + pagamento(o) + ' ' + pill(STATI_O, o.stato), '<a class="btn" href="#/ordini/' + o.id + '" data-print>Stampa</a>', '#/ordini') +
        '<p class="sub">' + quando(o.creato_il) + (MKT ? (o.prodotto_id === 'servizi' ? ' · link di pagamento</p>' : ' · Creator Desk</p>') : ' · dallo shop online</p>') +
        '<div class="grid2"><div>' +
        '<div class="card card-b"><h2>' + pill(STATI_O, o.stato) + '</h2>' +
        o.righe.map(function (l) { return '<div class="line">' + thumb(foto) + '<div><b>' + esc(l.nome) + '</b></div><span class="q">× ' + l.qty + '</span></div>'; }).join('') +
        '<hr class="hr"><div class="row"><div class="f"><label for="o-stato">Stato dell’ordine</label><select class="in" id="o-stato">' + opts(STATI_O, o.stato) + '</select></div>' +
        '<div class="f"' + (digitale ? ' hidden' : '') + '><label for="o-track">Codice di tracking</label><input class="in" id="o-track" value="' + esc(o.tracking) + '" placeholder="Es. 3UW1234567890"></div></div>' +
        '<div style="display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap">' +
        (!digitale && (o.stato === 'ricevuto' || o.stato === 'in_lavorazione') ? '<button class="btn btn-p" type="button" data-spedisci>Segna come spedito</button>' : '') +
        '<button class="btn" type="button" data-salva>Salva</button></div>' +
        '<p class="muted small" style="margin:10px 0 0">' + (digitale ? 'Prodotto digitale: il link arriva al cliente via email dopo il pagamento. Non c’è nulla da spedire.' : 'Quando l’ordine passa a «Spedito» il cliente riceve un’email con il tracking.') + '</p></div>' +
        '<div class="card card-b"><h2>Pagamento</h2><div class="sum"><span class="muted">' + nArticoli(o) + (nArticoli(o) === 1 ? ' articolo' : ' articoli') + '</span><span class="muted">spedizione e sconti inclusi</span>' +
        '<span class="tot">Totale pagato</span><span class="tot">' + eur(o.importo_cent) + '</span></div>' +
        (o.stripe_session ? '<p class="small" style="margin:12px 0 0"><a href="https://dashboard.stripe.com/search?query=' + encodeURIComponent(o.stripe_session) + '" target="_blank" rel="noopener">Apri il pagamento su Stripe ↗</a> · rimborsi e ricevute si gestiscono lì</p>' : '') + '</div>' +
        '<div class="card card-b"><h2>Cronologia</h2><ul class="timeline">' + tl.map(function (t) { return '<li class="on"><b>' + esc(t[0]) + '</b><br><span class="muted small">' + quando(t[1]) + '</span></li>'; }).join('') + '</ul></div>' +
        '</div><div>' +
        '<div class="card card-b"><h2>Note</h2><textarea class="in" id="o-nota" style="min-height:90px" placeholder="Solo per te: es. regalo, biglietto da aggiungere…">' + esc(o.nota_interna) + '</textarea><div style="text-align:right;margin-top:8px"><button class="btn btn-s" type="button" data-nota>Salva nota</button></div></div>' +
        '<div class="card card-b"><h2>Cliente</h2>' +
        '<div class="kv"><a href="#/clienti/' + encodeURIComponent((o.cliente_email || '').toLowerCase()) + '"><b>' + esc(o.cliente_nome || 'Cliente') + '</b></a><span class="muted small">' + o.ordiniCliente + (o.ordiniCliente === 1 ? ' ordine' : ' ordini') + '</span></div>' +
        '<div class="kv"><span class="lab">Contatti</span>' + (o.cliente_email ? '<a href="mailto:' + esc(o.cliente_email) + '">' + esc(o.cliente_email) + '</a>' : '') + (o.telefono ? '<span>' + esc(o.telefono) + '</span>' : '<span class="muted">Nessun telefono</span>') + '</div>' +
        '<div class="kv"><span class="lab">Indirizzo di spedizione</span><span>' + (esc(o.cliente_nome) + '<br>' + indirizzo(o.indirizzo) || '<span class="muted">Nessun indirizzo</span>') + '</span><button class="link copy" type="button" data-copia>Copia indirizzo</button></div>' +
        '</div></div></div>';

      function salva(extra) {
        var body = Object.assign({ stato: $('#o-stato').value, tracking: $('#o-track').value }, extra || {});
        return send('ordini/' + o.id, 'PATCH', body).then(function (x) { toast(x.emailInviata ? 'Salvato. Email di spedizione inviata al cliente' : 'Ordine salvato'); riepilogo(); route(); }).catch(function (e) { toast(e.message || 'Non salvato', true); });
      }
      main.addEventListener('click', function h(e) {
        if (e.target.closest('[data-salva]')) salva();
        if (e.target.closest('[data-spedisci]')) { $('#o-stato').value = 'spedito'; if (!$('#o-track').value.trim() && !confirmInline(e.target, 'Nessun tracking: confermi?')) return; salva(); }
        if (e.target.closest('[data-nota]')) send('ordini/' + o.id, 'PATCH', { nota_interna: $('#o-nota').value }).then(function () { toast('Nota salvata'); });
        if (e.target.closest('[data-copia]')) { var t = [o.cliente_nome, indirizzo(o.indirizzo, '\n').replace(/&amp;/g, '&').replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>'), o.telefono].filter(Boolean).join('\n'); (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { toast('Indirizzo copiato'); }, function () { toast('Copia non riuscita', true); }); }
        if (e.target.closest('[data-print]')) { e.preventDefault(); window.print(); }
      });
    });
  }
  // Conferma senza finestre di dialogo: il primo clic cambia il testo del pulsante, il secondo conferma.
  function confirmInline(btn, label) {
    if (btn.dataset.armed === '1') { btn.dataset.armed = ''; return true; }
    var old = btn.textContent; btn.dataset.armed = '1'; btn.textContent = label;
    setTimeout(function () { if (btn.dataset.armed === '1') { btn.dataset.armed = ''; btn.textContent = old; } }, 4000);
    return false;
  }

  // =====================================================================
  // PRODOTTI
  // =====================================================================
  function scorteTxt(p) { return p.scorte === null || p.scorte === undefined ? '<span class="muted">Illimitate</span>' : p.scorte <= 0 ? '<span style="color:#B42318;font-weight:700">Esaurito</span>' : p.scorte + ' disponibili'; }
  function vProdotti(q) {
    return api('prodotti').then(function (r) {
      var all = r.prodotti, f = q.f || '';
      var tabs = [['', 'Tutti'], ['attivo', 'Attivi'], ['in_arrivo', 'In arrivo'], ['nascosto', 'Nascosti']];
      main.innerHTML = header('Prodotti', '<a class="btn btn-p" href="#/prodotti/nuovo">Aggiungi prodotto</a>') +
        '<div class="card"><div class="tabs" role="group" aria-label="Filtra per stato">' + tabs.map(function (t) { return '<button type="button" data-f="' + t[0] + '" aria-pressed="' + (t[0] === f) + '">' + t[1] + '</button>'; }).join('') + '</div>' +
        '<div class="filterbar"><input type="search" id="q" placeholder="Cerca prodotti" aria-label="Cerca prodotti" value="' + esc(q.q || '') + '"></div><div id="lista"></div></div>' +
        '<p class="muted small">L’ordine nello shop segue il numero «Posizione» di ogni prodotto. I prodotti «In arrivo» si vedono nello shop con il pulsante per la lista d’attesa.</p>';
      function draw() {
        var t = $('#q').value.trim().toLowerCase();
        var list = all.filter(function (p) { return (!f || p.stato === f) && (!t || (p.nome + ' ' + p.linea + ' ' + (p.sku || '')).toLowerCase().indexOf(t) > -1); });
        $('#lista').innerHTML = !list.length ? emptyBox('Nessun prodotto qui', '<a href="#/prodotti/nuovo">Aggiungi il primo prodotto</a>') :
          '<div class="tbl-wrap"><table class="t"><thead><tr><th>Prodotto</th><th>Stato</th><th>Magazzino</th><th>Linea</th><th class="num">Prezzo</th><th class="num">Ordini</th></tr></thead><tbody>' +
          list.map(function (p) {
            return '<tr data-href="#/prodotti/' + encodeURIComponent(p.id) + '"><td><div class="pname">' + thumb(p.foto) + '<div><a class="strong" href="#/prodotti/' + encodeURIComponent(p.id) + '" style="color:inherit;text-decoration:none"><b>' + esc(p.nome) + '</b></a><br><span class="muted small">' + esc(p.sottotitolo || p.descrizione || '') + '</span></div></div></td>' +
              '<td>' + pill(STATI_P, p.stato) + '</td><td>' + scorteTxt(p) + '</td><td class="muted">' + esc(p.linea) + '</td><td class="num">' + eur(p.prezzo_cent) + (p.prezzo_barrato_cent ? '<br><s class="muted small">' + eur(p.prezzo_barrato_cent) + '</s>' : '') + '</td><td class="num">' + (p.venduti_ordini || 0) + '</td></tr>';
          }).join('') + '</tbody></table></div>';
      }
      $('.tabs').addEventListener('click', function (e) { var b = e.target.closest('[data-f]'); if (!b) return; f = b.dataset.f; $$('[data-f]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); draw(); });
      $('#q').addEventListener('input', draw);
      draw();
    });
  }

  var LINEE = ['agende', 'giochi', 'adesivi', 'diari', 'matrimonio', 'altro'];
  function vProdotto(id) {
    var nuovo = id === 'nuovo';
    return (nuovo ? Promise.resolve({ prodotto: { nome: '', linea: 'agende', stato: 'nascosto', prezzo_cent: null, scorte: null, galleria: '[]', ordine: 10 } }) : api('prodotti?id=' + encodeURIComponent(id))).then(function (r) {
      var p = r.prodotto;
      var foto = [p.foto].concat(JSON.parse(p.galleria || '[]')).filter(Boolean);
      var limitate = p.scorte !== null && p.scorte !== undefined;
      var url = p.pagina || ('/p/' + (p.id || '') + '/');
      main.className = 'main narrow';
      main.innerHTML = '<div class="savebar" id="savebar" hidden><b>' + (nuovo ? 'Nuovo prodotto' : 'Modifiche non salvate') + '</b><div style="display:flex;gap:8px"><button class="btn" type="button" data-annulla>Annulla</button><button class="btn btn-blu" type="button" data-salva>Salva</button></div></div>' +
        header(nuovo ? 'Aggiungi prodotto' : esc(p.nome) + ' ' + pill(STATI_P, p.stato), nuovo ? '' : '<a class="btn" href="' + esc(url) + '" target="_blank" rel="noopener">Vedi nel sito ↗</a>', '#/prodotti') +
        '<form id="pf" class="grid2" autocomplete="off"><div>' +
        '<div class="card card-b"><div class="f"><label for="p-nome">Nome</label><input class="in" id="p-nome" name="nome" required value="' + esc(p.nome) + '" placeholder="Es. Foglio adesivi Vita vera"></div>' +
        '<div class="f"><label for="p-sotto">Frase breve</label><input class="in" id="p-sotto" name="sottotitolo" value="' + esc(p.sottotitolo || p.descrizione || '') + '" placeholder="Es. 13 adesivi per pc, agenda e borraccia"><span class="hint">Compare sotto il nome nelle schede dello shop.</span></div>' +
        '<div class="f"><label for="p-testo">Descrizione</label><textarea class="in" id="p-testo" name="testo" placeholder="Racconta il prodotto: per chi è, com’è fatto, formato, materiali. Lascia una riga vuota per andare a capo con un nuovo paragrafo.">' + esc(p.testo || '') + '</textarea></div></div>' +
        '<div class="card card-b"><h2>Foto</h2><div class="media" id="media"></div><input type="file" id="p-file" accept="image/*" multiple hidden><p class="muted small" style="margin:10px 0 0">La prima foto è la copertina nello shop. Le foto vengono ridimensionate in automatico.</p></div>' +
        '<div class="card card-b"><h2>Prezzo</h2><div class="row"><div class="f"><label for="p-prezzo">Prezzo</label><div class="pref"><input class="in" id="p-prezzo" name="prezzo" inputmode="decimal" required value="' + inputFromCent(p.prezzo_cent) + '" placeholder="0,00"></div></div>' +
        '<div class="f"><label for="p-barrato">Prezzo di confronto</label><div class="pref"><input class="in" id="p-barrato" name="barrato" inputmode="decimal" value="' + inputFromCent(p.prezzo_barrato_cent) + '" placeholder="0,00"></div><span class="hint">Facoltativo: compare barrato accanto al prezzo, per i saldi.</span></div></div>' +
        (nuovo || p.pagina ? '' : '') + '</div>' +
        '<div class="card card-b"><h2>Magazzino</h2><label class="check"><input type="checkbox" id="p-lim"' + (limitate ? ' checked' : '') + '> Scorte limitate</label>' +
        '<p class="muted small" style="margin:6px 0 12px">Lascia spento per i prodotti stampati su richiesta (KDP, Printful). Acceso: il sito smette di vendere quando le scorte finiscono.</p>' +
        '<div class="row"><div class="f" id="f-scorte"' + (limitate ? '' : ' hidden') + '><label for="p-scorte">Quantità disponibile</label><input class="in" id="p-scorte" name="scorte" type="number" min="0" step="1" value="' + (limitate ? p.scorte : '') + '"></div>' +
        '<div class="f"><label for="p-sku">Codice articolo (SKU)</label><input class="in" id="p-sku" name="sku" value="' + esc(p.sku || '') + '" placeholder="Facoltativo"></div></div></div>' +
        '</div><div>' +
        '<div class="card card-b"><h2>Stato</h2><select class="in" id="p-stato" name="stato">' + opts(STATI_P, p.stato) + '</select>' +
        '<p class="muted small" style="margin:8px 0 0" id="p-stato-hint"></p></div>' +
        '<div class="card card-b"><h2>Organizzazione</h2><div class="f"><label for="p-linea">Linea</label><input class="in" id="p-linea" name="linea" list="linee" value="' + esc(p.linea) + '"><datalist id="linee">' + LINEE.map(function (l) { return '<option value="' + l + '">'; }).join('') + '</datalist><span class="hint">Serve per i filtri dello shop.</span></div>' +
        '<div class="f"><label for="p-ordine">Posizione nello shop</label><input class="in" id="p-ordine" name="ordine" type="number" min="0" value="' + (p.ordine || 0) + '"><span class="hint">Numeri più bassi vengono prima.</span></div></div>' +
        (nuovo ? '' : '<div class="card card-b"><h2>Pagina nel sito</h2><a href="' + esc(url) + '" target="_blank" rel="noopener" style="word-break:break-all">ehilumen.com' + esc(url) + '</a>' +
          (p.pagina ? '<p class="muted small" style="margin:8px 0 0">Questo prodotto ha una pagina disegnata a mano: da qui cambi prezzo, stato e scorte, i testi della pagina li aggiorno io.</p>' : '<p class="muted small" style="margin:8px 0 0">La pagina si crea da sola con nome, foto e descrizione.</p>') + '</div>') +
        '<details class="card card-b"><summary class="lab" style="cursor:pointer">Avanzate: link Stripe</summary><div style="margin-top:12px"><div class="f"><label for="p-sl">Payment Link</label><input class="in" id="p-sl" name="stripe_link" value="' + esc(p.stripe_link || '') + '" placeholder="https://buy.stripe.com/…"></div>' +
        '<div class="f"><label for="p-sli">ID Payment Link</label><input class="in" id="p-sli" name="stripe_link_id" value="' + esc(p.stripe_link_id || '') + '" placeholder="plink_…"></div><p class="muted small" style="margin:0">Non serve per il carrello: solo se vendi anche con un link Stripe diretto.</p></div></details>' +
        (nuovo || p.pagina ? '' : '<div style="text-align:right"><button class="btn btn-danger" type="button" data-elimina>Elimina prodotto</button></div>') +
        '</div></form>';

      var dirty = nuovo;
      var bar = $('#savebar'); bar.hidden = !nuovo;
      function setDirty() { dirty = true; bar.hidden = false; }
      function hint() {
        var s = $('#p-stato').value;
        $('#p-stato-hint').textContent = s === 'attivo' ? 'Visibile nello shop e acquistabile.' : s === 'in_arrivo' ? 'Visibile nello shop con «Avvisami all’uscita», non acquistabile.' : 'Non compare nel sito. Utile per le bozze.';
      }
      hint();
      function drawMedia() {
        $('#media').innerHTML = foto.map(function (f, i) { return '<div class="m"><img src="' + esc(f) + '" alt="">' + (i === 0 ? '<span class="main-lab">Copertina</span>' : '<button type="button" class="btn-s" data-cover="' + i + '" style="right:38px;width:auto;padding:0 6px;font-size:11px" title="Usa come copertina">★</button>') + '<button type="button" data-rm="' + i + '" aria-label="Togli questa foto">×</button></div>'; }).join('') +
          '<button type="button" class="drop" id="drop">+ Aggiungi foto<br><span class="small">o trascinale qui</span></button>';
      }
      drawMedia();
      var form = $('#pf');
      form.addEventListener('input', setDirty);
      form.addEventListener('change', function (e) { setDirty(); if (e.target.id === 'p-stato') hint(); if (e.target.id === 'p-lim') { $('#f-scorte').hidden = !e.target.checked; if (e.target.checked && !$('#p-scorte').value) $('#p-scorte').value = '0'; } });
      $('#media').addEventListener('click', function (e) {
        var rm = e.target.closest('[data-rm]'), cv = e.target.closest('[data-cover]');
        if (rm) { foto.splice(Number(rm.dataset.rm), 1); drawMedia(); setDirty(); }
        else if (cv) { var i = Number(cv.dataset.cover); foto.unshift(foto.splice(i, 1)[0]); drawMedia(); setDirty(); }
        else if (e.target.closest('#drop')) $('#p-file').click();
      });
      $('#media').addEventListener('dragover', function (e) { e.preventDefault(); var d = $('#drop'); if (d) d.classList.add('over'); });
      $('#media').addEventListener('dragleave', function () { var d = $('#drop'); if (d) d.classList.remove('over'); });
      $('#media').addEventListener('drop', function (e) { e.preventDefault(); carica(e.dataTransfer.files); });
      $('#p-file').addEventListener('change', function (e) { carica(e.target.files); e.target.value = ''; });
      function carica(files) {
        files = Array.prototype.slice.call(files || []).filter(function (f) { return /^image\//.test(f.type); });
        if (!files.length) return;
        var d = $('#drop'); if (d) { d.disabled = true; d.textContent = 'Carico ' + files.length + (files.length === 1 ? ' foto…' : ' foto…'); }
        files.reduce(function (pr, f) {
          return pr.then(function () { return ridimensiona(f).then(function (blob) { return upload(blob, f.name); }).then(function (u) { foto.push(u); setDirty(); }); });
        }, Promise.resolve()).catch(function (e) { toast(e.message || 'Caricamento non riuscito', true); }).then(drawMedia);
      }

      function salva() {
        var prezzo = centFromInput($('#p-prezzo').value);
        if (!$('#p-nome').value.trim()) { toast('Scrivi il nome del prodotto', true); $('#p-nome').focus(); return; }
        if (prezzo == null) { toast('Indica il prezzo', true); $('#p-prezzo').focus(); return; }
        var body = {
          id: p.id, nome: $('#p-nome').value, sottotitolo: $('#p-sotto').value, descrizione: $('#p-sotto').value, testo: $('#p-testo').value,
          prezzo_cent: prezzo, prezzo_barrato_cent: centFromInput($('#p-barrato').value), scorte: $('#p-lim').checked ? Number($('#p-scorte').value || 0) : null,
          sku: $('#p-sku').value, stato: $('#p-stato').value, linea: $('#p-linea').value, ordine: Number($('#p-ordine').value || 0),
          foto: foto[0] || '', galleria: foto.slice(1), stripe_link: $('#p-sl').value, stripe_link_id: $('#p-sli').value,
        };
        var b = $('[data-salva]'); b.disabled = true;
        send('prodotti', nuovo ? 'POST' : 'PATCH', body).then(function (x) {
          dirty = false; toast(nuovo ? 'Prodotto creato' : 'Prodotto salvato');
          if (nuovo) location.hash = '#/prodotti/' + encodeURIComponent(x.id); else route();
        }).catch(function (e) { b.disabled = false; toast(e.message || 'Non salvato', true); });
      }
      bar.addEventListener('click', function (e) {
        if (e.target.closest('[data-salva]')) salva();
        if (e.target.closest('[data-annulla]')) { dirty = false; if (nuovo) location.hash = '#/prodotti'; else route(); }
      });
      form.addEventListener('submit', function (e) { e.preventDefault(); salva(); });
      var del = $('[data-elimina]');
      if (del) del.addEventListener('click', function () {
        if (!confirmInline(del, 'Clicca di nuovo per eliminare')) return;
        api('prodotti?id=' + encodeURIComponent(p.id), { method: 'DELETE' }).then(function () { toast('Prodotto eliminato'); location.hash = '#/prodotti'; }).catch(function (e) { toast(e.message, true); });
      });
      leaveGuard = function () { return dirty; };
    });
  }

  function ridimensiona(file) {
    return new Promise(function (ok, ko) {
      var img = new Image(), url = URL.createObjectURL(file);
      img.onload = function () {
        var max = 1600, s = Math.min(1, max / Math.max(img.width, img.height));
        var c = document.createElement('canvas'); c.width = Math.round(img.width * s); c.height = Math.round(img.height * s);
        c.getContext('2d').drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(url);
        c.toBlob(function (b) {
          if (b && b.type === 'image/webp') return ok(b);
          c.toBlob(function (j) { j ? ok(j) : ko(new Error('Foto non leggibile')); }, 'image/jpeg', 0.86);
        }, 'image/webp', 0.86);
      };
      img.onerror = function () { URL.revokeObjectURL(url); ko(new Error('Foto non leggibile (usa JPG, PNG o WebP)')); };
      img.src = url;
    });
  }
  function upload(blob, name) {
    return fetch('/api/admin/media', { method: 'POST', credentials: 'same-origin', headers: { 'content-type': blob.type, 'x-nome-file': encodeURIComponent(name || '').slice(0, 120) }, body: blob })
      .then(function (r) { return r.json(); }).then(function (d) { if (!d.ok) throw new Error(d.errore || 'Caricamento non riuscito'); return d.url; });
  }

  // =====================================================================
  // CLIENTI
  // =====================================================================
  function vClienti(q) {
    return api('clienti').then(function (r) {
      var all = r.clienti;
      main.innerHTML = header('Clienti') +
        '<div class="card"><div class="filterbar"><input type="search" id="q" placeholder="Cerca per nome o email" aria-label="Cerca clienti" value="' + esc(q.q || '') + '"></div><div id="lista"></div></div>';
      function draw() {
        var t = $('#q').value.trim().toLowerCase();
        var list = all.filter(function (c) { return !t || ((c.nome || '') + ' ' + c.email).toLowerCase().indexOf(t) > -1; });
        $('#lista').innerHTML = !list.length ? emptyBox('Ancora nessun cliente', 'I clienti compaiono qui dopo il primo ordine.') :
          '<div class="tbl-wrap"><table class="t"><thead><tr><th>Cliente</th><th>Newsletter</th><th>Località</th><th class="num">Ordini</th><th class="num">Speso</th><th>Ultimo ordine</th></tr></thead><tbody>' +
          list.map(function (c) {
            var a = {}; try { a = JSON.parse(c.indirizzo || '{}'); } catch (e) {}
            return '<tr data-href="#/clienti/' + encodeURIComponent(c.email) + '"><td><b>' + esc(c.nome || '–') + '</b><br><span class="muted small">' + esc(c.email) + '</span></td><td>' + (c.iscritto ? '<span class="pill lime">Iscritta/o</span>' : '<span class="muted small">No</span>') + '</td>' +
              '<td class="muted">' + esc([a.city, a.state].filter(Boolean).join(', ')) + '</td><td class="num">' + c.ordini + '</td><td class="num">' + eur(c.speso_cent) + '</td><td class="muted">' + giorno(c.ultimo) + '</td></tr>';
          }).join('') + '</tbody></table></div>';
      }
      $('#q').addEventListener('input', draw); draw();
    });
  }
  function vCliente(email) {
    return Promise.all([api('clienti'), api('ordini?email=' + encodeURIComponent(email))]).then(function (res) {
      var c = res[0].clienti.filter(function (x) { return x.email === email; })[0];
      if (!c) { main.innerHTML = header('Cliente', '', '#/clienti') + '<div class="card">' + emptyBox('Cliente non trovato', '') + '</div>'; return; }
      main.className = 'main narrow';
      main.innerHTML = header(esc(c.nome || c.email), '', '#/clienti') + '<p class="sub">Cliente dal ' + giorno(c.primo) + '</p>' +
        '<div class="kpis" style="grid-template-columns:repeat(3,1fr)"><div class="kpi"><span>Speso in totale</span><b>' + eur(c.speso_cent) + '</b></div><div class="kpi"><span>Ordini</span><b>' + c.ordini + '</b></div><div class="kpi"><span>Valore medio</span><b>' + eur(c.speso_cent / Math.max(1, c.ordini)) + '</b></div></div>' +
        '<div class="grid2"><div><div class="card"><div class="card-h" style="padding-bottom:12px"><h2>Ordini</h2></div>' + tabellaOrdini(res[1].ordini, true) + '</div></div>' +
        '<div><div class="card card-b"><h2>Contatti</h2><div class="kv"><a href="mailto:' + esc(c.email) + '">' + esc(c.email) + '</a>' + (c.telefono ? '<span>' + esc(c.telefono) + '</span>' : '') + '</div>' +
        '<div class="kv"><span class="lab">Newsletter</span>' + (c.iscritto ? '<span class="pill lime">Iscritta/o</span>' : '<span class="muted">Non iscritta/o</span>') + '</div>' +
        '<div class="kv"><span class="lab">Ultimo indirizzo</span><span>' + (indirizzo(c.indirizzo) || '<span class="muted">–</span>') + '</span></div></div></div></div>';
    });
  }

  // =====================================================================
  // SCONTI (Stripe)
  // =====================================================================
  function vSconti() {
    return api('sconti').then(function (r) {
      var head = header('Sconti', r.stripe ? '<button class="btn btn-p" type="button" data-nuovo>Crea codice sconto</button>' : '');
      if (!r.stripe) {
        main.innerHTML = head + '<div class="card card-b">' + emptyBox('Collega Stripe per creare i codici sconto', 'I codici si creano qui e valgono al pagamento del carrello. Serve la chiave segreta di Stripe nelle impostazioni del sito su Cloudflare (la aggiungiamo insieme quando attivi i pagamenti).',
          '<svg width="40" height="40" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 3h7l7 7-7 7-7-7z" fill="none" stroke="#141414" stroke-width="1.5"/><circle cx="7" cy="7" r="1.4" fill="#141414"/></svg>') + '</div>';
        return;
      }
      var now = Date.now() / 1000;
      var stato = function (s) { return !s.attivo ? '<span class="pill grigio">Disattivato</span>' : s.scade && s.scade < now ? '<span class="pill grigio">Scaduto</span>' : s.maxUsi && s.usi >= s.maxUsi ? '<span class="pill grigio">Esaurito</span>' : '<span class="pill verde">Attivo</span>'; };
      main.innerHTML = head + '<div id="nuovo"></div>' +
        '<div class="card">' + (!r.sconti.length ? emptyBox('Nessun codice sconto', 'Crea il primo: per esempio BENVENUTA10 per chi si iscrive alla newsletter.') :
          '<div class="tbl-wrap"><table class="t"><thead><tr><th>Codice</th><th>Sconto</th><th>Stato</th><th class="num">Usato</th><th>Scadenza</th><th></th></tr></thead><tbody>' +
          r.sconti.map(function (s) {
            var cond = [s.minimoCent ? 'ordine minimo ' + eur(s.minimoCent) : '', s.primoOrdine ? 'solo primo ordine' : ''].filter(Boolean).join(' · ');
            return '<tr data-id="' + esc(s.id) + '"><td><b style="font-family:ui-monospace,monospace;letter-spacing:.04em">' + esc(s.codice) + '</b>' + (cond ? '<br><span class="muted small">' + esc(cond) + '</span>' : '') + '</td><td>' + (s.percentuale ? s.percentuale + '%' : eur(s.importoCent)) + ' di sconto</td><td>' + stato(s) + '</td>' +
              '<td class="num">' + s.usi + (s.maxUsi ? ' / ' + s.maxUsi : '') + '</td><td class="muted">' + (s.scade ? giorno(s.scade) : 'Nessuna') + '</td><td style="text-align:right"><button class="btn btn-s" type="button" data-toggle="' + (s.attivo ? '0' : '1') + '">' + (s.attivo ? 'Disattiva' : 'Riattiva') + '</button></td></tr>';
          }).join('') + '</tbody></table></div>') + '</div><p class="muted small">I clienti inseriscono il codice nella pagina di pagamento di Stripe.</p>';
      main.addEventListener('click', function (e) {
        var t = e.target.closest('[data-toggle]');
        if (t) send('sconti', 'PATCH', { id: t.closest('tr').dataset.id, attivo: t.dataset.toggle === '1' }).then(function () { toast('Codice aggiornato'); route(); }).catch(function (x) { toast(x.message, true); });
        if (e.target.closest('[data-nuovo]')) formSconto();
      });
    });
  }
  function formSconto() {
    var box = $('#nuovo'); if (box.innerHTML) return;
    box.innerHTML = '<form class="card card-b" id="sf"><h2>Nuovo codice sconto</h2>' +
      '<div class="f"><label for="s-cod">Codice</label><div style="display:flex;gap:8px"><input class="in" id="s-cod" required placeholder="ES. BENVENUTA10" style="text-transform:uppercase;font-family:ui-monospace,monospace"><button class="btn" type="button" data-genera>Genera</button></div><span class="hint">Lettere e numeri, senza spazi. È quello che il cliente scrive al pagamento.</span></div>' +
      '<div class="row"><div class="f"><label for="s-tipo">Tipo</label><select class="in" id="s-tipo"><option value="percentuale">Percentuale</option><option value="importo">Importo fisso</option></select></div><div class="f"><label for="s-val">Valore</label><input class="in" id="s-val" inputmode="decimal" required placeholder="10"><span class="hint" id="s-val-h">In percentuale, da 1 a 100.</span></div></div>' +
      '<div class="row"><div class="f"><label for="s-min">Ordine minimo (facoltativo)</label><div class="pref"><input class="in" id="s-min" inputmode="decimal" placeholder="0,00"></div></div><div class="f"><label for="s-max">Quante volte si può usare (facoltativo)</label><input class="in" id="s-max" type="number" min="1" placeholder="Illimitato"></div></div>' +
      '<div class="row"><div class="f"><label for="s-scade">Scade il (facoltativo)</label><input class="in" id="s-scade" type="date"></div><div class="f" style="justify-content:flex-end"><label class="check"><input type="checkbox" id="s-primo"> Solo per il primo ordine</label></div></div>' +
      '<div style="display:flex;gap:8px;justify-content:flex-end"><button class="btn" type="button" data-chiudi>Annulla</button><button class="btn btn-p" type="submit">Crea codice</button></div></form>';
    var f = $('#sf');
    f.addEventListener('change', function () { $('#s-val-h').textContent = $('#s-tipo').value === 'importo' ? 'In euro, es. 5 o 3,50.' : 'In percentuale, da 1 a 100.'; });
    f.addEventListener('click', function (e) {
      if (e.target.closest('[data-genera]')) { var a = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', s = 'LUMEN'; for (var i = 0; i < 5; i++) s += a.charAt(Math.floor(Math.random() * a.length)); $('#s-cod').value = s; }
      if (e.target.closest('[data-chiudi]')) box.innerHTML = '';
    });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var tipo = $('#s-tipo').value, v = $('#s-val').value;
      var btn = f.querySelector('[type=submit]'); btn.disabled = true;
      send('sconti', 'POST', { codice: $('#s-cod').value, tipo: tipo, percentuale: tipo === 'percentuale' ? Number(String(v).replace(',', '.')) : null, importoCent: tipo === 'importo' ? centFromInput(v) : null,
        minimoCent: centFromInput($('#s-min').value), maxUsi: $('#s-max').value, scade: $('#s-scade').value, primoOrdine: $('#s-primo').checked })
        .then(function () { toast('Codice creato'); route(); }).catch(function (x) { btn.disabled = false; toast(x.message, true); });
    });
    $('#s-cod').focus();
  }

  // =====================================================================
  // RICHIESTE E NEWSLETTER
  // =====================================================================
  function elimina(path, body, testo, dopo) {
    return send(path, 'DELETE', body).then(function () { toast(testo); riepilogo(); if (dopo) location.hash = dopo; else route(); }).catch(function (e) { toast(e.message || 'Non eliminato', true); });
  }
  function vRichieste() {
    return api('richieste').then(function (r) {
      main.innerHTML = header('Richieste') + '<p class="sub">Moduli dal sito: ambassador, illustratori, sposi.</p><div class="card">' +
        (!r.richieste.length ? emptyBox('Nessuna richiesta per ora', 'Qui arrivano i moduli compilati sul sito.') :
          '<div class="tbl-wrap"><table class="t"><thead><tr><th>Data</th><th>Tipo</th><th>Chi</th><th>Dettagli</th><th>Brevo</th><th>Stato</th></tr></thead><tbody>' +
          r.richieste.map(function (q) {
            var d = {}; try { d = JSON.parse(q.dati || '{}'); } catch (e) {}
            var det = Object.keys(d).filter(function (k) { return ['nome', 'nomi', 'email', 'consenso_marketing', 'consenso_marketing_data', 'consenso_marketing_testo', 'brevo_ok'].indexOf(k) < 0 && d[k]; }).map(function (k) { return '<b>' + esc(k) + '</b>: ' + esc(d[k]); }).join('<br>');
            return '<tr data-id="' + q.id + '"><td class="muted" style="white-space:nowrap">' + quando(q.creato_il) + '</td><td><span class="pill rosa">' + esc(q.tipo) + '</span></td><td><b>' + esc(q.nome) + '</b><br><a class="small" href="mailto:' + esc(q.email) + '">' + esc(q.email) + '</a><br><span class="muted small">Marketing: ' + (d.consenso_marketing === 'si' ? 'sì' : d.consenso_marketing === 'no' ? 'no' : 'non raccolto') + '</span></td><td class="small" style="max-width:420px">' + det + '</td>' +
              '<td>' + (d.brevo_ok === true ? '<span class="pill verde">Ok</span>' : '<button class="btn btn-s" type="button" data-sync-richiesta>Riprova</button>') + '</td>' +
              '<td><select class="in" style="min-width:130px" aria-label="Stato richiesta" data-stato-richiesta>' + opts(STATI_R, q.stato) + '</select><br><button class="link small" type="button" style="margin-top:6px" data-elimina-richiesta>Elimina</button></td></tr>';
          }).join('') + '</tbody></table></div>') + '</div>';
      main.addEventListener('change', function (e) {
        if (e.target.matches('[data-stato-richiesta]')) send('richieste', 'PATCH', { id: e.target.closest('tr').dataset.id, stato: e.target.value }).then(function () { toast('Richiesta aggiornata'); riepilogo(); });
      });
      main.addEventListener('click', function (e) {
        var x = e.target.closest('[data-elimina-richiesta]');
        if (x) { if (confirmInline(x, 'Elimina per sempre?')) elimina('richieste', { id: Number(x.closest('tr').dataset.id) }, 'Richiesta eliminata'); return; }
        var b = e.target.closest('[data-sync-richiesta]'); if (!b) return; b.disabled = true;
        send('richieste', 'POST', { id: Number(b.closest('tr').dataset.id) }).then(function (x) { toast(x.ok ? 'Sincronizzato con Brevo' : 'Sincronizzazione non riuscita', !x.ok); route(); }).catch(function () { b.disabled = false; toast('Sincronizzazione non riuscita', true); });
      });
    });
  }
  var LISTE = { 3: 'Newsletter', 4: 'Un mese di kakebo', 11: 'Sfondi telefono', 12: 'Challenge gennaio', 13: 'Calcolatore Reel', 17: 'Avvisami Lato A / Lato B', 18: 'Avvisami Corea', 19: 'Avvisami adesivi', 20: 'Avvisami diari', 22: 'Email Lumen Studio' };
  function nomiListe(i) { return (i.liste || (i.newsletter ? '3' : '')).split(',').filter(Boolean).map(function (n) { return '<span class="pill' + (n === '3' ? ' lime' : '') + '">' + esc(LISTE[n] || 'Lista ' + n) + '</span>'; }).join(' '); }
  function vIscritti() {
    return api('iscritti').then(function (r) {
      main.innerHTML = header(MKT ? 'Contatti email' : 'Newsletter', '<a class="btn" href="' + url('iscritti?formato=csv') + '">Scarica CSV</a>') + '<p class="sub">' + (MKT ? r.iscritti.length + ' contatti tra calcolatore ed email di Lumen Studio.' : r.iscritti.filter(function (i) { return i.newsletter; }).length + ' iscritti alla newsletter, ' + r.iscritti.length + ' contatti in tutto con liste d’attesa e challenge.') + ' Le email partono da Brevo.</p><div class="card">' +
        (!r.iscritti.length ? emptyBox('Nessun iscritto ancora', '') :
          '<div class="filterbar"><input type="search" id="q" placeholder="Cerca email" aria-label="Cerca iscritti"></div><div class="tbl-wrap"><table class="t"><thead><tr><th>Email</th><th>Da pagina</th><th>Liste</th><th>Brevo</th><th>Data</th><th></th></tr></thead><tbody>' +
          r.iscritti.map(function (i) { return '<tr data-e="' + esc(i.email) + '"><td><b>' + esc(i.email) + '</b></td><td class="muted small">' + esc((i.fonte || '').replace(/^https?:\/\/[^/]+/, '')) + '</td><td>' + nomiListe(i) + '</td><td>' + (i.brevo_ok ? '<span class="pill verde">Ok</span>' : '<button class="btn btn-s" type="button" data-sync-iscritto="' + esc(i.email) + '">Riprova</button>') + '</td><td class="muted">' + giorno(i.creato_il) + '</td><td style="text-align:right"><button class="link small" type="button" data-elimina-iscritto>Elimina</button></td></tr>'; }).join('') + '</tbody></table></div>') + '</div>';
      var q = $('#q'); if (q) q.addEventListener('input', function () { var t = q.value.trim().toLowerCase(); $$('tr[data-e]').forEach(function (tr) { tr.hidden = !!t && tr.dataset.e.indexOf(t) < 0; }); });
      main.addEventListener('click', function (e) {
        var x = e.target.closest('[data-elimina-iscritto]');
        if (x) { if (confirmInline(x, 'Elimina per sempre?')) elimina('iscritti', { email: x.closest('tr').dataset.e }, 'Contatto eliminato'); return; }
        var b = e.target.closest('[data-sync-iscritto]'); if (!b) return; b.disabled = true;
        send('iscritti', 'POST', { email: b.dataset.syncIscritto }).then(function (x) { toast(x.ok ? 'Sincronizzato con Brevo' : 'Sincronizzazione non riuscita', !x.ok); route(); }).catch(function () { b.disabled = false; toast('Sincronizzazione non riuscita', true); });
      });
    });
  }

  // =====================================================================
  // PAGAMENTI DEI SERVIZI (solo marketing)
  // =====================================================================
  var STATI_PAG = { aperto: ['Da pagare', 'giallo'], pagato: ['Pagato', 'verde'], annullato: ['Annullato', 'grigio'] };
  function vPagamenti(q) {
    return Promise.all([api('pagamenti'), q.contatto ? api('studio?id=' + encodeURIComponent(q.contatto)) : null]).then(function (res) {
      var servizi = res[0].servizi, lista = res[0].pagamenti, c = res[1] ? res[1].contatto : null;
      var tot = function (k) { return lista.reduce(function (a, p) { return a + (p.stato === k ? p.importo_cent : 0); }, 0); };
      main.innerHTML = header('Pagamenti') + '<p class="sub">Crea un link, mandalo al cliente e quando paga lo trovi qui.</p>' +
        '<div class="grid2"><div><div class="card"><div class="card-h" style="padding-bottom:12px"><h2>Link creati</h2><span class="muted small">' + eur(tot('aperto')) + ' da incassare, ' + eur(tot('pagato')) + ' incassati</span></div>' +
        (!lista.length ? emptyBox('Ancora nessun link', 'Creane uno dal modulo qui accanto.') : '<div class="tbl-wrap"><table class="t" style="min-width:0"><thead><tr><th>Cliente</th><th>Stato</th><th class="num">Importo</th></tr></thead><tbody>' +
          lista.map(function (p) {
            var f = {}; try { f = JSON.parse(p.fattura || '{}'); } catch (e) {}
            return '<tr><td><b>' + esc(p.cliente_nome || p.cliente_email) + '</b><br><span class="muted small">' + esc(p.titolo) + '</span>' +
              (f.codice ? '<br><span class="muted small">Fattura: ' + [f.intestazione, f.codice, f.recapito].filter(Boolean).map(esc).concat(indirizzo(f.indirizzo, ', ') || []).join(', ') + '</span>' : '') +
              (p.stato === 'aperto' ? '<div style="display:flex;gap:6px;margin-top:10px"><button class="btn btn-s" type="button" data-copia="' + esc(p.link) + '">Copia link</button> <button class="btn btn-s" type="button" data-annulla="' + p.id + '">Annulla</button></div>' : '') +
              '</td><td>' + pill(STATI_PAG, p.stato) + '<br><span class="muted small">' + giorno(p.pagato_il || p.creato_il) + '</span></td><td class="num">' + eur(p.importo_cent) + '</td></tr>';
          }).join('') + '</tbody></table></div>') + '</div></div><div>' +
        '<form class="card card-b" id="pf"><h2>Nuovo link</h2>' +
        '<div class="f"><label for="g-serv">Servizio</label><select class="in" id="g-serv">' + servizi.map(function (s) { return '<option value="' + s.id + '">' + esc(s.nome) + '</option>'; }).join('') + '</select></div>' +
        '<div class="f"><label for="g-quota">Cosa incassi con questo link</label><select class="in" id="g-quota"><option value="">Tutto</option><option value="acconto">Metà, acconto</option><option value="saldo">Metà, saldo</option></select></div>' +
        '<div class="f"><label for="g-tit">Cosa legge il cliente</label><input class="in" id="g-tit" maxlength="150" required><span class="hint">Per le campagne il mese è già scritto: cambialo se serve.</span></div>' +
        '<div class="f"><label for="g-det">Cosa comprende</label><textarea class="in" id="g-det" maxlength="2000"></textarea></div>' +
        '<div class="f"><label for="g-imp">Importo</label><div class="pref"><input class="in" id="g-imp" inputmode="decimal" placeholder="0,00" required></div><span class="hint" id="g-aiuto"></span></div>' +
        '<div class="f"><label for="g-nome">Nome del cliente</label><input class="in" id="g-nome" value="' + esc(c ? c.nome : '') + '"></div>' +
        '<div class="f"><label for="g-mail">Email del cliente</label><input class="in" id="g-mail" type="email" required value="' + esc(c ? c.email : '') + '"></div>' +
        '<div style="text-align:right"><button class="btn btn-p" type="submit">Crea link</button></div></form></div></div>';
      var riempi = function () {
        var s = servizi.filter(function (x) { return x.id === $('#g-serv').value; })[0];
        var quota = $('#g-quota').value, tot = (s.mensile && c && c.valore_cent) || s.cent || (c && c.valore_cent);
        // Con un totale dispari il centesimo in più va nell'acconto.
        var imp = tot && quota ? (quota === 'acconto' ? Math.ceil(tot / 2) : Math.floor(tot / 2)) : tot;
        $('#g-tit').value = (s.id === 'altro' ? '' : s.nome + (s.mensile ? ', ' + new Date().toLocaleDateString('it-IT', { month: 'long', year: 'numeric' }) : '')) + (quota && s.id !== 'altro' ? ', ' + quota : '');
        $('#g-det').value = s.dettagli; $('#g-imp').value = inputFromCent(imp);
        $('#g-aiuto').textContent = s.mensile ? 'Al mese. Il tuo minimo è ' + eur(s.cent) + '.' : quota && !tot ? 'Scrivi la metà del preventivo.' : '';
      };
      $('#g-serv').addEventListener('change', function () { var s = servizi.filter(function (x) { return x.id === $('#g-serv').value; })[0]; $('#g-quota').value = s.meta ? 'acconto' : ''; riempi(); });
      $('#g-quota').addEventListener('change', riempi);
      if (c && c.valore_cent) { var uguale = servizi.filter(function (s) { return s.cent === c.valore_cent; })[0]; $('#g-serv').value = uguale ? uguale.id : 'altro'; if (uguale && uguale.meta) $('#g-quota').value = 'acconto'; }
      riempi();
      var copia = function (t) { return navigator.clipboard.writeText(t).then(function () { toast('Link copiato'); }, function () { toast(t); }); };
      $('#pf').addEventListener('submit', function (e) {
        e.preventDefault(); var b = $('#pf [type=submit]'); b.disabled = true;
        send('pagamenti', 'POST', { servizio: $('#g-serv').value, titolo: $('#g-tit').value, dettagli: $('#g-det').value, importo_cent: centFromInput($('#g-imp').value), cliente_nome: $('#g-nome').value, cliente_email: $('#g-mail').value, richiesta_id: c ? c.id : null })
          .then(function () { toast('Link creato: copialo dall’elenco'); route(); }).catch(function (x) { b.disabled = false; toast(x.message || 'Link non creato', true); });
      });
      main.addEventListener('click', function (e) {
        var k = e.target.closest('[data-copia]'); if (k) copia(k.dataset.copia);
        var a = e.target.closest('[data-annulla]');
        if (a && confirmInline(a, 'Confermi?')) send('pagamenti', 'PATCH', { id: Number(a.dataset.annulla) }).then(function () { toast('Link annullato'); route(); }).catch(function (x) { toast(x.message || 'Non annullato', true); route(); });
      });
    });
  }

  // =====================================================================
  // CLIENTI STUDIO
  // =====================================================================
  function oggiISO() { var d = new Date(); return new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); }
  function daRisentire(c) { return !!c.ricontatta_il && c.fase !== 'perso' && c.ricontatta_il <= oggiISO(); }
  function dataBreve(s) { return new Date(s + 'T12:00:00').toLocaleDateString('it-IT', { day: 'numeric', month: 'short', year: 'numeric' }); }
  function datiDi(c) { try { return JSON.parse(c.dati || '{}'); } catch (e) { return {}; } }
  function vStudio(q) {
    return api('studio').then(function (r) {
      var all = r.contatti, f = q.f || '';
      var in_ = function (k) { return all.filter(function (c) { return !k || (k === 'ricontattare' ? daRisentire(c) : c.fase === k); }); };
      var somma = function (l) { return l.reduce(function (a, c) { return a + (c.valore_cent || 0); }, 0); };
      var aperti = in_('analisi').concat(in_('preventivo')), clienti = in_('cliente');
      var tabs = [['', 'Tutti'], ['ricontattare', 'Da risentire']].concat(Object.keys(FASI).map(function (k) { return [k, FASI[k][0]]; }));
      main.innerHTML = header('Clienti Studio') + '<p class="sub">Chi ha scritto dal modulo di www.dilorenzogiulia.com, dal primo contatto al preventivo.</p>' +
        '<div class="kpis"><div class="kpi"><span>Nuovi</span><b>' + in_('nuovo').length + '</b><small>a cui rispondere</small></div>' +
        '<div class="kpi"><span>Da risentire</span><b>' + in_('ricontattare').length + '</b><small>entro oggi</small></div>' +
        '<div class="kpi"><span>In trattativa</span><b>' + aperti.length + '</b><small>' + eur(somma(aperti)) + ' di preventivi</small></div>' +
        '<div class="kpi"><span>Clienti</span><b>' + clienti.length + '</b><small>' + eur(somma(clienti)) + ' di preventivi accettati</small></div></div>' +
        '<div class="card"><div class="tabs" role="group" aria-label="Filtra per fase">' + tabs.map(function (t) { var n = in_(t[0]).length; return '<button type="button" data-f="' + t[0] + '" aria-pressed="' + (t[0] === f) + '">' + t[1] + (n && t[0] ? '<span class="n">' + n + '</span>' : '') + '</button>'; }).join('') + '</div>' +
        '<div class="filterbar"><input type="search" id="q" placeholder="Cerca per nome, email o sito" aria-label="Cerca nei contatti dello Studio"></div><div id="lista"></div></div>';
      function draw() {
        var t = $('#q').value.trim().toLowerCase();
        var list = in_(f).filter(function (c) { return !t || ((c.nome || '') + ' ' + c.email + ' ' + (datiDi(c).sito || '')).toLowerCase().indexOf(t) > -1; });
        $('#lista').innerHTML = !list.length ? emptyBox(all.length ? 'Nessun contatto qui' : 'Ancora nessun contatto', all.length ? '' : 'Le richieste dal modulo dello Studio arrivano qui.') :
          '<div class="tbl-wrap"><table class="t"><thead><tr><th>Contatto</th><th>Fase</th><th>Da risentire</th><th class="num">Preventivo</th><th>Provenienza</th><th>Arrivato</th></tr></thead><tbody>' +
          list.map(function (c) {
            var d = datiDi(c), h = '#/studio/' + c.id;
            return '<tr data-href="' + h + '"><td><a class="strong" href="' + h + '" style="color:inherit;text-decoration:none"><b>' + esc(c.nome || c.email) + '</b></a><br><span class="muted small">' + esc(d.sito || c.email) + '</span></td><td>' + pill(FASI, c.fase) + '</td>' +
              '<td>' + (c.ricontatta_il ? (daRisentire(c) ? '<b style="color:#B42318">' + dataBreve(c.ricontatta_il) + '</b>' : dataBreve(c.ricontatta_il)) : '<span class="muted">–</span>') + '</td><td class="num">' + (c.valore_cent == null ? '<span class="muted">–</span>' : eur(c.valore_cent)) + '</td>' +
              '<td class="muted small">' + esc(d.provenienza || 'Non rilevata') + '</td><td class="muted" style="white-space:nowrap">' + quando(c.creato_il) + '</td></tr>';
          }).join('') + '</tbody></table></div>';
      }
      $('.tabs').addEventListener('click', function (e) { var b = e.target.closest('[data-f]'); if (!b) return; f = b.dataset.f; $$('[data-f]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); draw(); });
      $('#q').addEventListener('input', draw);
      draw();
    });
  }
  function vContatto(id) {
    return api('studio?id=' + encodeURIComponent(id)).then(function (r) {
      var c = r.contatto, d = datiDi(c);
      var campi = [['acquisto', 'Ha acquistato'], ['vendi', 'Cosa vende, e a chi'], ['chiarire', 'Cosa vorrebbe chiarire o migliorare'], ['orari', 'Quando potrebbe'], ['settore', 'Cosa vende'], ['servizio', 'Dove pensa che sia il nodo'], ['budget', 'Budget pubblicitario al mese']];
      var noti = ['nome', 'email', 'sito', 'note', 'pagina', 'provenienza', 'risposta_automatica', 'risposte_il', 'consenso_marketing', 'consenso_marketing_data', 'consenso_marketing_testo', 'brevo_ok'].concat(campi.map(function (x) { return x[0]; }));
      Object.keys(d).forEach(function (k) { if (noti.indexOf(k) < 0) campi.push([k, k]); });
      var kv = function (l, v) { return '<div class="kv"><span class="lab">' + esc(l) + '</span><span>' + v + '</span></div>'; };
      var link = /^https?:\/\//i.test(d.sito || '') ? d.sito : /^[\w-]+(\.[\w-]+)+(\/\S*)?$/.test(d.sito || '') ? 'https://' + d.sito : '';
      main.className = 'main narrow';
      main.innerHTML = header(esc(c.nome || c.email) + ' ' + pill(FASI, c.fase), '<a class="btn" href="mailto:' + esc(c.email) + '">Scrivi un’email</a><a class="btn" href="#/pagamenti?contatto=' + c.id + '">Crea link di pagamento</a>', '#/studio') +
        '<p class="sub">Ha scritto: ' + quando(c.creato_il) + '</p><div class="grid2"><div>' +
        '<form class="card card-b" id="tf"><h2>Trattativa</h2><div class="row"><div class="f"><label for="t-fase">Fase</label><select class="in" id="t-fase">' + opts(FASI, c.fase) + '</select></div>' +
        '<div class="f"><label for="t-val">Valore del preventivo</label><div class="pref"><input class="in" id="t-val" inputmode="decimal" placeholder="0,00" value="' + inputFromCent(c.valore_cent) + '"></div></div></div>' +
        '<div class="f"><label for="t-data">Da risentire il</label><input class="in" id="t-data" type="date" value="' + esc(c.ricontatta_il) + '"><span class="hint">Da quel giorno compare tra le cose da fare nella Home.</span></div>' +
        '<div class="f"><label for="t-nota">Note</label><textarea class="in" id="t-nota" placeholder="Solo per te: cosa vi siete detti, prossimo passo">' + esc(c.nota_interna) + '</textarea></div>' +
        '<div style="text-align:right"><button class="btn btn-p" type="submit">Salva</button></div></form>' +
        '<div class="card card-b"><h2>Cosa ha scritto</h2>' + (d.note ? '<p style="margin:0 0 14px;white-space:pre-wrap">' + esc(d.note) + '</p>' : '<p class="muted" style="margin-top:0">Nessun messaggio.</p>') +
        campi.filter(function (x) { return d[x[0]]; }).map(function (x) { return kv(x[1], esc(d[x[0]])); }).join('') + '</div></div><div>' +
        '<div class="card card-b"><h2>Contatto</h2>' + kv('Email', '<a href="mailto:' + esc(c.email) + '">' + esc(c.email) + '</a>') +
        (d.sito ? kv('Sito', link ? '<a href="' + esc(link) + '" target="_blank" rel="noopener noreferrer">' + esc(d.sito) + '</a>' : esc(d.sito)) : '') +
        kv('Provenienza', esc(d.provenienza || 'Non rilevata')) + (d.pagina ? kv('Pagina del modulo', esc(d.pagina)) : '') +
        kv('Email promozionali', d.consenso_marketing === 'si' ? 'Ha dato il consenso' : 'Nessun consenso') +
        (d.risposta_automatica ? kv('Risposta automatica', esc(d.risposta_automatica)) : '') +
        '<div class="kv"><span class="lab">Brevo</span>' + (d.brevo_ok === true ? '<span class="pill verde" style="width:max-content">Ok</span>' : '<button class="btn btn-s" type="button" data-sync style="width:max-content">Riprova</button>') + '</div></div>' +
        '<div class="card card-b"><h2>Elimina</h2><p class="muted small" style="margin-top:0">Toglie il contatto dal back office per sempre. Da Brevo va tolto a parte.</p><button class="btn btn-danger" type="button" data-elimina>Elimina contatto</button></div></div></div>';
      var leggi = function () { return JSON.stringify([$('#t-fase').value, $('#t-val').value, $('#t-data').value, $('#t-nota').value]); };
      var prima = leggi();
      leaveGuard = function () { return !!$('#tf') && leggi() !== prima; };
      $('#tf').addEventListener('submit', function (e) {
        e.preventDefault();
        var v = $('#t-val').value.trim(), cent = centFromInput(v);
        if (v && (cent === null || cent < 0)) { toast('Controlla il valore del preventivo', true); return; }
        send('studio', 'PATCH', { id: c.id, fase: $('#t-fase').value, valore_cent: cent, ricontatta_il: $('#t-data').value, nota_interna: $('#t-nota').value })
          .then(function () { toast('Contatto salvato'); riepilogo(); route(); }).catch(function (x) { toast(x.message || 'Non salvato', true); });
      });
      main.addEventListener('click', function (e) {
        var x = e.target.closest('[data-elimina]');
        if (x && confirmInline(x, 'Elimina per sempre?')) { leaveGuard = null; elimina('richieste', { id: c.id }, 'Contatto eliminato', '#/studio'); }
        var b = e.target.closest('[data-sync]'); if (!b) return; b.disabled = true;
        send('richieste', 'POST', { id: c.id }).then(function (y) { b.disabled = false; toast(y.ok ? 'Sincronizzato con Brevo' : 'Sincronizzazione non riuscita', !y.ok); if (y.ok) b.outerHTML = '<span class="pill verde" style="width:max-content">Ok</span>'; }).catch(function () { b.disabled = false; toast('Sincronizzazione non riuscita', true); });
      });
    });
  }

  // =====================================================================
  // IMPOSTAZIONI
  // =====================================================================
  function vImpostazioni() {
    return api('diagnostica').then(function (d) {
      var v = d.variabili || {};
      var riga = function (ok, nome, desc) { return '<div class="line"><span class="pill ' + (ok ? 'verde' : 'giallo') + '">' + (ok ? 'Collegato' : 'Da collegare') + '</span><div><b>' + nome + '</b><br><span class="muted small">' + desc + '</span></div></div>'; };
      main.className = 'main narrow';
      main.innerHTML = header('Impostazioni') +
        '<div class="card card-b"><h2>Collegamenti</h2>' +
        riga(v.DB, 'Database', 'Ordini, prodotti, clienti e foto.') +
        riga(v.STRIPE_SECRET_KEY, 'Stripe, pagamenti', 'Serve per il carrello e per i codici sconto.') +
        riga(v.STRIPE_WEBHOOK_SECRET, 'Stripe, ricezione ordini', 'Salva gli ordini qui appena qualcuno paga.') +
        riga(d.brevo && d.brevo.ok, 'Brevo, email', 'Conferme d’ordine, email di spedizione, newsletter.') +
        riga(!!v.NOTIFICHE_EMAIL, 'Avviso nuovi ordini', v.NOTIFICHE_EMAIL ? 'Arriva a ' + esc(v.NOTIFICHE_EMAIL) : 'Indirizzo a cui avvisarti a ogni ordine.') +
        (MKT ? '' : riga(C.checkout === true, 'Carrello sul sito', C.checkout === true ? 'I clienti pagano direttamente sul sito.' : 'Spento: i pulsanti portano ad Amazon. Lo accendo io quando Stripe è pronto.')) +
        '</div><div class="card card-b"><h2>Prova le email</h2><p class="muted" style="margin-top:0">Manda un’email di prova all’indirizzo degli avvisi.</p><button class="btn" type="button" data-prova>Invia email di prova</button></div>';
      $('[data-prova]').addEventListener('click', function (e) { e.target.disabled = true; send('diagnostica', 'POST', {}).then(function (x) { toast(x.ok ? 'Email inviata' : 'Invio non riuscito', !x.ok); e.target.disabled = false; }).catch(function () { toast('Invio non riuscito', true); e.target.disabled = false; }); });
    });
  }

  // =====================================================================
  // RICERCA GLOBALE
  // =====================================================================
  function vCerca(q) {
    var t = (q.q || '').toLowerCase();
    return Promise.all([api('ordini'), MKT ? api('studio') : api('prodotti'), api('clienti')]).then(function (res) {
      var o = res[0].ordini.filter(function (x) { return ('#' + (1000 + x.id) + ' ' + x.cliente_nome + ' ' + x.cliente_email + ' ' + articoli(x)).toLowerCase().indexOf(t) > -1; }).slice(0, 10);
      var s = (res[1].contatti || []).filter(function (x) { return ((x.nome || '') + ' ' + x.email + ' ' + (datiDi(x).sito || '')).toLowerCase().indexOf(t) > -1; });
      var p = (res[1].prodotti || []).filter(function (x) { return (x.nome + ' ' + x.linea).toLowerCase().indexOf(t) > -1; });
      var c = res[2].clienti.filter(function (x) { return ((x.nome || '') + ' ' + x.email).toLowerCase().indexOf(t) > -1; }).slice(0, 10);
      main.innerHTML = header('Risultati per «' + esc(q.q || '') + '»') +
        '<div class="card"><div class="card-h" style="padding-bottom:12px"><h2>Ordini</h2></div>' + tabellaOrdini(o, true) + '</div>' +
        (MKT ? '<div class="card card-b"><h2>Clienti Studio</h2>' + (s.length ? s.map(function (x) { return '<a class="line" style="text-decoration:none;color:inherit" href="#/studio/' + x.id + '"><b>' + esc(x.nome || x.email) + '</b><span class="q">' + pill(FASI, x.fase) + '</span></a>'; }).join('') : '<span class="muted">Nessuno</span>') + '</div>' :
        '<div class="card card-b"><h2>Prodotti</h2>' + (p.length ? p.map(function (x) { return '<a class="line" style="text-decoration:none;color:inherit" href="#/prodotti/' + encodeURIComponent(x.id) + '">' + thumb(x.foto) + '<b>' + esc(x.nome) + '</b><span class="q">' + pill(STATI_P, x.stato) + '</span></a>'; }).join('') : '<span class="muted">Nessuno</span>') + '</div>') +
        '<div class="card card-b"><h2>Clienti</h2>' + (c.length ? c.map(function (x) { return '<a class="line" style="text-decoration:none;color:inherit" href="#/clienti/' + encodeURIComponent(x.email) + '"><b>' + esc(x.nome || x.email) + '</b><span class="q">' + esc(x.email) + '</span></a>'; }).join('') : '<span class="muted">Nessuno</span>') + '</div>';
    });
  }

  // =====================================================================
  // ROUTER
  // =====================================================================
  var leaveGuard = null;
  function parse() {
    var h = location.hash.replace(/^#\/?/, ''); var parts = h.split('?'); var q = {};
    (parts[1] || '').split('&').forEach(function (kv) { if (!kv) return; var a = kv.split('='); q[decodeURIComponent(a[0])] = decodeURIComponent((a[1] || '').replace(/\+/g, ' ')); });
    return { seg: parts[0].split('/').filter(Boolean).map(decodeURIComponent), q: q };
  }
  function route() {
    var r = parse(), s = r.seg;
    // Vecchi link ai contatti del marketing: ora hanno il loro back office.
    if (!MKT && s[0] === 'studio') { location.replace('/admin/marketing/' + location.hash); return; }
    if (MKT && ['prodotti', 'sconti', 'richieste'].indexOf(s[0]) > -1) s = [];
    leaveGuard = null;
    var nav = s[0] || 'home';
    if (nav === 'cerca') nav = '';
    $$('[data-nav]').forEach(function (a) { if (a.dataset.nav === nav) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    document.body.classList.remove('nav-open');
    // ogni vista riparte da un <main> pulito, senza vecchi ascoltatori
    var fresh = main.cloneNode(false); main.parentNode.replaceChild(fresh, main); main = fresh;
    main.className = 'main'; main.innerHTML = '<p class="empty">Caricamento…</p>';
    var v = !s[0] ? vHome() :
      s[0] === 'ordini' ? (s[1] ? vOrdine(s[1]) : vOrdini(r.q)) :
      s[0] === 'prodotti' ? (s[1] ? vProdotto(s[1]) : vProdotti(r.q)) :
      s[0] === 'clienti' ? (s[1] ? vCliente(s[1]) : vClienti(r.q)) :
      s[0] === 'sconti' ? vSconti() : s[0] === 'richieste' ? vRichieste() : s[0] === 'iscritti' ? vIscritti() :
      s[0] === 'studio' ? (s[1] ? vContatto(s[1]) : vStudio(r.q)) :
      MKT && s[0] === 'pagamenti' ? vPagamenti(r.q) :
      s[0] === 'impostazioni' ? vImpostazioni() : s[0] === 'cerca' ? vCerca(r.q) : vHome();
    v.then(function () {
      main.addEventListener('click', function (e) { var tr = e.target.closest('tr[data-href]'); if (tr && !e.target.closest('a,button,input,select')) location.hash = tr.dataset.href; });
      var t = { '': 'Home', ordini: 'Ordini', prodotti: 'Prodotti', clienti: 'Clienti', sconti: 'Sconti', richieste: 'Richieste', iscritti: MKT ? 'Contatti email' : 'Newsletter', studio: 'Clienti Studio', pagamenti: 'Pagamenti', impostazioni: 'Impostazioni', cerca: 'Cerca' }[s[0] || ''];
      document.title = (t || 'Backoffice') + (MKT ? ' · marketing' : ' · lumen');
      window.scrollTo(0, 0);
    }).catch(function (e) { if (e && e.message !== '401') main.innerHTML = '<div class="card">' + emptyBox('Qualcosa non ha funzionato', esc(e.message || 'Riprova tra poco.')) + '</div>'; });
  }
  var lastHash = location.hash;
  window.addEventListener('hashchange', function () {
    if (leaveGuard && leaveGuard()) {
      // modifiche non salvate: resta sulla pagina e avvisa
      history.replaceState(null, '', lastHash); toast('Hai modifiche non salvate: salva o annulla prima di uscire', true); return;
    }
    lastHash = location.hash; route();
  });
  window.addEventListener('beforeunload', function (e) { if (leaveGuard && leaveGuard()) { e.preventDefault(); e.returnValue = ''; } });
  $('[data-nav-toggle]').addEventListener('click', function () { document.body.classList.toggle('nav-open'); });
  $('#cerca').addEventListener('keydown', function (e) { if (e.key === 'Enter' && this.value.trim()) location.hash = '#/cerca?q=' + encodeURIComponent(this.value.trim()); });

  function start() { riepilogo().catch(function () {}); route(); }
  start();
})();
