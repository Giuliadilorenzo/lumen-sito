/* lumen · funzioni del sito: consenso cookie, pixel, acquisti, moduli */
(function () {
  var C = window.LUMEN || {};
  var KEY = "lumen-consenso";

  // ---------- consenso e Meta Pixel ----------
  function getConsent() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setConsent(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function loadPixel() {
    if (!C.metaPixelId || window.fbq) return;
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('init', C.metaPixelId);
    fbq('track', 'PageView');
  }
  // Google Analytics 4: si carica SOLO dopo il consenso (Consent Mode v2: pubblicità negata, solo statistiche).
  function loadGA() {
    if (!C.ga4Id || window.gtag) return;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag('consent', 'default', { analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
    gtag('js', new Date());
    gtag('config', C.ga4Id);
    var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + C.ga4Id;
    document.head.appendChild(s);
  }
  function loadAll() { loadGA(); loadPixel(); document.dispatchEvent(new Event('lumen:pixel')); }
  // Stessi eventi del pixel, con i nomi standard di GA4.
  var GA_EVENTS = { InitiateCheckout: 'begin_checkout', ViewContent: 'view_item', Purchase: 'purchase', Lead: 'generate_lead', CompleteRegistration: 'sign_up', AddToCart: 'add_to_cart' };
  function track(ev, data, opz) {
    data = data || {};
    if (window.fbq) { if (opz) fbq('track', ev, data, opz); else fbq('track', ev, data); }
    if (window.gtag && GA_EVENTS[ev]) {
      var g = { currency: data.currency, value: data.value };
      if (data.content_ids) g.items = data.content_ids.map(function (id) { return { item_id: id }; });
      if (data.content_name) g.form = data.content_name;
      gtag('event', GA_EVENTS[ev], g);
    }
  }
  window.lumenTrack = track;

  var banner = document.querySelector('.cookie');
  if (banner) {
    var c = getConsent();
    if (c === 'si') loadAll();
    else if (c !== 'no' && (C.metaPixelId || C.ga4Id)) banner.classList.add('show');
    banner.addEventListener('click', function (e) {
      var b = e.target.closest('[data-consent]'); if (!b) return;
      var v = b.getAttribute('data-consent'); setConsent(v);
      banner.classList.remove('show');
      if (v === 'si') loadAll();
    });
  }
  document.querySelectorAll('[data-open-cookie]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); if (banner) banner.classList.add('show'); });
  });

  // ---------- pulsanti di acquisto ----------
  document.querySelectorAll('[data-buy]').forEach(function (btn) {
    var id = btn.getAttribute('data-buy');
    var link = (C.stripe || {})[id];
    if (link) {
      btn.href = link;
      if (btn.hasAttribute('data-buy-fallback')) btn.textContent = 'Acquista Caso Chiuso';
      btn.removeAttribute('aria-disabled');
      btn.addEventListener('click', function () {
        track('InitiateCheckout', { content_ids: [id], value: parseFloat(btn.dataset.price || 0), currency: 'EUR' });
      });
    } else if (btn.hasAttribute('data-buy-fallback')) {
      var fallback = (C.amazon || {})[id];
      btn.href = fallback || btn.getAttribute('data-buy-fallback');
      if (fallback) { btn.textContent = 'Acquista'; btn.target = '_blank'; btn.rel = 'noopener'; }
    } else {
      btn.setAttribute('aria-disabled', 'true');
      btn.textContent = 'Disponibile a breve';
    }
  });
  document.querySelectorAll('[data-amazon]').forEach(function (a) {
    var link = (C.amazon || {})[a.getAttribute('data-amazon')];
    var direct = (C.stripe || {})[a.getAttribute('data-amazon')];
    if (link && direct) { a.href = link; a.hidden = false; }
  });
  // Liste d'attesa delle nuove uscite: spariscono quando in config.js c'è il link Amazon del prodotto.
  document.querySelectorAll('[data-finche-amazon]').forEach(function (el) {
    if ((C.amazon || {})[el.getAttribute('data-finche-amazon')]) el.hidden = true;
  });
  // ---------- uscite verso Amazon ----------
  // Landing ads: il pulsante usa il tag Amazon Attribution se c'è.
  document.querySelectorAll('[data-amz-go]').forEach(function (a) {
    var id = a.getAttribute('data-amz-go');
    var tag = (C.amazonAds || {})[id], link = (C.amazon || {})[id];
    if (tag || link) a.href = tag || link;
  });
  // Ogni clic verso Amazon manda al pixel InitiateCheckout (ascoltato una volta sola, per tutto il sito).
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href]'); if (!a) return;
    var h = a.getAttribute('href') || '';
    if (!/(amazon\.[a-z.]+|amzn\.eu)\//i.test(h)) return;
    var id = a.getAttribute('data-amz-go') || a.getAttribute('data-add') || a.getAttribute('data-buy') || (h.indexOf('B0HWFBJ1S6') > -1 ? 'kakebo-2027' : h.indexOf('B0HW9FXXVY') > -1 ? 'caso-chiuso' : '');
    var price = parseFloat(a.getAttribute('data-price') || ({ 'kakebo-2027': 16.9, 'caso-chiuso': 13.99 })[id] || 0);
    track('InitiateCheckout', { content_ids: id ? [id] : [], content_type: 'product', value: price, currency: 'EUR' });
  }, true);
  var vc = document.querySelector('[data-view-content]');
  if (vc) {
    var send = function () { track('ViewContent', { content_ids: [vc.dataset.viewContent], value: parseFloat(vc.dataset.price || 0), currency: 'EUR' }); };
    if (window.fbq || window.gtag) send(); else document.addEventListener('lumen:pixel', send, { once: true });
  }
  // Checkout diretto (es. Creator Desk): InitiateCheckout e, solo con il consenso, i dati per l'acquisto lato server.
  document.querySelectorAll('form[data-checkout]').forEach(function (f) {
    f.addEventListener('submit', function () {
      track('InitiateCheckout', { content_ids: [f.getAttribute('data-checkout')], content_type: 'product', value: parseFloat(f.dataset.price || 0), currency: 'EUR' });
      if (getConsent() !== 'si') return;
      var ck = function (n) { var m = document.cookie.match('(?:^|; )' + n + '=([^;]*)'); return m ? decodeURIComponent(m[1]) : ''; };
      [['mk', 'si'], ['fbp', ck('_fbp')], ['fbc', ck('_fbc')]].forEach(function (kv) {
        if (!kv[1]) return;
        var i = f.querySelector('input[name="' + kv[0] + '"]');
        if (!i) { i = document.createElement('input'); i.type = 'hidden'; i.name = kv[0]; f.appendChild(i); }
        i.value = kv[1];
      });
    });
  });
  if (document.body.dataset.page === 'grazie') {
    var p = new URLSearchParams(location.search).get('p');
    var price = { 'caso-chiuso': 13.99 }[p];
    var buy = function () { track('Purchase', { content_ids: [p], value: price || 0, currency: 'EUR' }); };
    if (window.fbq || window.gtag) buy(); else document.addEventListener('lumen:pixel', buy, { once: true });
  }

  // ---------- contatti nel footer ----------
  document.querySelectorAll('[data-email]').forEach(function (a) {
    if (C.email) { a.href = 'mailto:' + C.email; a.textContent = C.email; } else a.closest('li') && a.closest('li').remove();
  });
  document.querySelectorAll('[data-social]').forEach(function (a) {
    var u = C[a.getAttribute('data-social')];
    if (u) a.href = u; else a.closest('li') && a.closest('li').remove();
  });
  document.querySelectorAll('[data-piva]').forEach(function (s) { s.textContent = C.piva ? 'P.IVA ' + C.piva : ''; });

  // ---------- risorse da sbloccare con l'email (es. sfondi) ----------
  function unlock(id) {
    try { localStorage.setItem('lumen-unlock-' + id, '1'); } catch (e) {}
    document.querySelectorAll('[data-locked="' + id + '"]').forEach(function (box) {
      box.classList.remove('is-locked');
      box.querySelectorAll('a[data-href]').forEach(function (a) {
        a.href = a.getAttribute('data-href'); a.setAttribute('download', ''); a.removeAttribute('aria-disabled');
      });
    });
  }
  document.querySelectorAll('[data-locked]').forEach(function (box) {
    var id = box.getAttribute('data-locked'), done = false;
    try { done = localStorage.getItem('lumen-unlock-' + id) === '1'; } catch (e) {}
    if (done) unlock(id);
  });

  // ---------- moduli ----------
  document.querySelectorAll('form[data-form]').forEach(function (form) {
    var kind = form.getAttribute('data-form');
    var msg = form.querySelector('.form-msg');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      // Il completamento automatico può riempire il campo nascosto: qui si svuota, resta utile contro gli invii senza browser.
      var trappola = form.elements.lumen_vuoto; if (trappola) trappola.value = '';
      var data = new FormData(form);
      var endpoint = (C.forms || {})[kind];
      var ok = function (result) {
        form.reset();
        if (msg) {
          msg.textContent = kind === 'newsletter' && result && result.brevo_ok === false
            ? 'Abbiamo ricevuto la tua email. L’iscrizione è in attesa di sincronizzazione.'
            : (form.dataset.ok || 'Grazie! Ti rispondiamo presto.');
        }
        var dl = form.dataset.download;
        if (dl && msg) {
          var a = document.createElement('a'); a.href = dl; a.className = 'btn btn-ink'; a.textContent = form.dataset.downloadLabel || 'Scarica il PDF'; if (form.hasAttribute('data-no-autodownload')) a.target = '_blank'; else a.setAttribute('download', '');
          a.style.marginTop = '12px'; msg.appendChild(document.createElement('br')); msg.appendChild(a);
          if (!form.hasAttribute('data-no-autodownload')) { var f = document.createElement('a'); f.href = dl; f.setAttribute('download', ''); document.body.appendChild(f); f.click(); f.remove(); }
        }
        if (form.dataset.unlock) unlock(form.dataset.unlock);
        track(form.dataset.evento || (kind === 'newsletter' ? 'CompleteRegistration' : 'Lead'), { content_name: kind });
      };
      if (endpoint) {
        fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
          .then(function (r) { if (!r.ok) throw 0; return r.json(); })
          .then(function (result) { if (result.ok) ok(result); else throw 0; })
          .catch(function () { if (msg) msg.textContent = 'Qualcosa non ha funzionato: riprova o scrivici direttamente.'; });
      } else if (C.email) {
        var lines = []; data.forEach(function (v, k) { if (k !== 'privacy') lines.push(k + ': ' + v); });
        location.href = 'mailto:' + C.email + '?subject=' + encodeURIComponent('Richiesta ' + kind + ' dal sito') + '&body=' + encodeURIComponent(lines.join('\n'));
        ok();
      } else {
        if (msg) msg.textContent = 'Il modulo non è ancora collegato: torna tra poco!';
      }
    });
  });
})();

// ---------- prossimi drop: gira l'agenda e scegli l'edizione ----------
(function () {
  var card = document.querySelector('.drop-ab'); if (!card) return;
  var flip = card.querySelector('[data-flip]'), a = card.querySelector('.flip-a'), b = card.querySelector('.flip-b');
  function gira() { flip.classList.toggle('girata'); }
  flip.addEventListener('click', gira);
  var btn = card.querySelector('[data-flip-btn]'); if (btn) btn.addEventListener('click', gira);
  card.querySelectorAll('[data-ed]').forEach(function (t) {
    t.addEventListener('click', function () {
      var e = t.getAttribute('data-ed'), nome = t.textContent.trim();
      a.src = '/assets/img/drop/agenda-lato-' + e + '-a.jpg'; a.alt = 'Agenda Lato A, edizione ' + nome + ': le cose da fare';
      b.src = '/assets/img/drop/agenda-lato-' + e + '-b.jpg'; b.alt = 'Agenda Lato B, edizione ' + nome + ': le cose da vivere';
      card.querySelectorAll('[data-ed]').forEach(function (x) { x.classList.toggle('on', x === t); x.setAttribute('aria-pressed', x === t ? 'true' : 'false'); });
    });
  });
  ['vinile', 'cassetta', 'biglietto', 'carta', 'lettera'].forEach(function (e) { ['a', 'b'].forEach(function (s) { var i = new Image(); i.src = '/assets/img/drop/agenda-lato-' + e + '-' + s + '.jpg'; }); });
})();
