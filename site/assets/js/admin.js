/* lumen · backoffice */
(function () {
  var panel = document.getElementById('panel');
  var tab = 'ordini';
  var STATI_O = [['ricevuto', 'Ricevuto'], ['in_lavorazione', 'In lavorazione'], ['spedito', 'Spedito'], ['consegnato', 'Consegnato'], ['annullato', 'Annullato'], ['rimborsato', 'Rimborsato']];
  var STATI_R = [['nuova', 'Nuova'], ['in_corso', 'In corso'], ['chiusa', 'Chiusa']];
  var STATI_P = [['attivo', 'Attivo'], ['in_arrivo', 'In arrivo'], ['nascosto', 'Nascosto']];

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function eur(c) { return (Number(c || 0) / 100).toLocaleString('it-IT', { style: 'currency', currency: 'EUR' }); }
  function data(d) { if (!d) return ''; var x = new Date(d.replace(' ', 'T') + 'Z'); return x.toLocaleDateString('it-IT', { day: '2-digit', month: 'short' }) + ' ' + x.toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit' }); }
  function opts(list, val) { return list.map(function (o) { return '<option value="' + o[0] + '"' + (o[0] === val ? ' selected' : '') + '>' + o[1] + '</option>'; }).join(''); }
  function toast(t) { var el = document.getElementById('toast'); el.textContent = t; el.classList.add('show'); setTimeout(function () { el.classList.remove('show'); }, 2600); }
  function api(path, opt) {
    return fetch('/api/admin/' + path, Object.assign({ credentials: 'same-origin', headers: { 'content-type': 'application/json' } }, opt || {}))
      .then(function (r) { if (r.status === 401) { panel.innerHTML = '<p class="empty">Accesso non autorizzato. Ricarica la pagina per entrare di nuovo.</p>'; throw new Error('401'); } return r.json(); });
  }
  function indirizzo(j) {
    try { var a = JSON.parse(j || '{}'); return [a.line1, a.line2, [a.postal_code, a.city].filter(Boolean).join(' '), a.state, a.country].filter(Boolean).map(esc).join('<br>'); } catch (e) { return ''; }
  }

  function riepilogo() {
    api('riepilogo').then(function (r) {
      document.getElementById('utente').textContent = r.utente || '';
      document.getElementById('k-nuovi').textContent = r.ordiniNuovi;
      document.getElementById('k-spedire').textContent = r.daSpedire;
      document.getElementById('k-incasso').textContent = eur(r.incassoMeseCent);
      document.getElementById('k-richieste').textContent = r.richiesteNuove;
      document.getElementById('k-iscritti').textContent = r.iscritti;
    }).catch(function () {});
  }

  var views = {
    ordini: function () {
      return api('ordini').then(function (r) {
        if (!r.ordini.length) return '<p class="empty">Ancora nessun ordine. Arriveranno qui appena qualcuno paga con Stripe.</p>';
        return '<table class="t"><thead><tr><th>#</th><th>Data</th><th>Cliente</th><th>Spedire a</th><th>Prodotto</th><th>Importo</th><th>Stato</th><th>Tracking</th><th></th></tr></thead><tbody>' +
          r.ordini.map(function (o) {
            return '<tr data-id="' + o.id + '"><td>' + o.id + '</td><td>' + data(o.creato_il) + '</td><td><b>' + esc(o.cliente_nome) + '</b><br><a class="small" href="mailto:' + esc(o.cliente_email) + '">' + esc(o.cliente_email) + '</a>' + (o.telefono ? '<br><span class="small">' + esc(o.telefono) + '</span>' : '') + '</td>' +
              '<td class="small">' + indirizzo(o.indirizzo) + '</td><td>' + esc(o.note && o.note.indexOf('Carrello: ') === 0 ? o.note.slice(10) : (o.prodotto_nome || o.prodotto_id || '–')) + '</td><td>' + eur(o.importo_cent) + '</td>' +
              '<td><span class="pill p-' + o.stato + '">' + esc(o.stato.replace('_', ' ')) + '</span><br><select aria-label="Stato ordine ' + o.id + '" name="stato" style="margin-top:6px">' + opts(STATI_O, o.stato) + '</select></td>' +
              '<td><input aria-label="Tracking ordine ' + o.id + '" name="tracking" value="' + esc(o.tracking) + '" placeholder="Codice"></td>' +
              '<td><button class="btn btn-ink mini" data-save-ordine>Salva</button></td></tr>';
          }).join('') + '</tbody></table><p class="small" style="padding:10px 12px 0">Quando metti un ordine su «Spedito» il cliente riceve un’email con il tracking (se Brevo è collegato).</p>';
      });
    },
    richieste: function () {
      return api('richieste').then(function (r) {
        if (!r.richieste.length) return '<p class="empty">Nessuna richiesta per ora. Qui arrivano i moduli sposi e le proposte di pubblicazione.</p>';
        return '<table class="t"><thead><tr><th>Data</th><th>Tipo</th><th>Chi</th><th>Dettagli</th><th>Marketing</th><th>Brevo</th><th>Stato</th></tr></thead><tbody>' +
          r.richieste.map(function (q) {
            var d = {}; try { d = JSON.parse(q.dati || '{}'); } catch (e) {}
            var det = Object.keys(d).filter(function (k) { return ['nome', 'nomi', 'email', 'consenso_marketing', 'consenso_marketing_data', 'consenso_marketing_testo', 'brevo_ok'].indexOf(k) < 0 && d[k]; }).map(function (k) { return '<b>' + esc(k) + '</b>: ' + esc(d[k]); }).join('<br>');
            return '<tr data-id="' + q.id + '"><td>' + data(q.creato_il) + '</td><td><span class="pill">' + esc(q.tipo) + '</span></td><td><b>' + esc(q.nome) + '</b><br><a class="small" href="mailto:' + esc(q.email) + '">' + esc(q.email) + '</a></td><td class="small" style="max-width:420px">' + det + '</td>' +
              '<td>' + (d.consenso_marketing === 'si' ? 'Sì' : (d.consenso_marketing === 'no' ? 'No' : 'Non raccolto')) + '</td><td>' + (d.brevo_ok === true ? 'Sincronizzato' : '<span class="small">Da sincronizzare</span><br><button class="btn btn-line mini" data-sync-richiesta>Riprova</button>') + '</td>' +
              '<td><select aria-label="Stato richiesta" data-save-richiesta>' + opts(STATI_R, q.stato) + '</select></td></tr>';
          }).join('') + '</tbody></table>';
      });
    },
    iscritti: function () {
      return api('iscritti').then(function (r) {
        var head = '<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 12px"><b>' + r.iscritti.length + ' iscritti</b><a class="btn btn-line mini" href="/api/admin/iscritti?formato=csv">Scarica CSV</a></div>';
        if (!r.iscritti.length) return head + '<p class="empty">Nessun iscritto ancora.</p>';
        return head + '<table class="t"><thead><tr><th>Email</th><th>Da pagina</th><th>Su Brevo</th><th>Data</th></tr></thead><tbody>' +
          r.iscritti.map(function (i) { return '<tr><td>' + esc(i.email) + '</td><td class="small">' + esc((i.fonte || '').replace(/^https?:\/\/[^/]+/, '')) + '</td><td>' + (i.brevo_ok ? 'Sincronizzato' : '<span class="small">Da sincronizzare</span><br><button class="btn btn-line mini" data-sync-iscritto="' + esc(i.email) + '">Riprova</button>') + '</td><td>' + data(i.creato_il) + '</td></tr>'; }).join('') + '</tbody></table>';
      });
    },
    prodotti: function () {
      return api('prodotti').then(function (r) {
        return '<table class="t"><thead><tr><th>Prodotto</th><th>Prezzo (€)</th><th>Stato</th><th>Link Stripe</th><th>ID link Stripe (plink_…)</th><th></th></tr></thead><tbody>' +
          r.prodotti.map(function (p) {
            return '<tr data-id="' + esc(p.id) + '"><td><b>' + esc(p.nome) + '</b><br><span class="small">' + esc(p.linea) + '</span></td>' +
              '<td><input name="prezzo" value="' + (p.prezzo_cent / 100).toFixed(2) + '" style="width:90px" inputmode="decimal" aria-label="Prezzo"></td>' +
              '<td><select name="stato" aria-label="Stato prodotto">' + opts(STATI_P, p.stato) + '</select></td>' +
              '<td><input name="stripe_link" value="' + esc(p.stripe_link) + '" placeholder="https://buy.stripe.com/…" style="width:230px" aria-label="Link Stripe"></td>' +
              '<td><input name="stripe_link_id" value="' + esc(p.stripe_link_id) + '" placeholder="plink_…" aria-label="ID link Stripe"></td>' +
              '<td><button class="btn btn-ink mini" data-save-prodotto>Salva</button></td></tr>';
          }).join('') + '</tbody></table><p class="small" style="padding:10px 12px 0">L’ID del link Stripe serve a riconoscere quale prodotto è stato comprato in ogni ordine. Il link per il pulsante «Acquista» del sito va anche in config.js.</p>';
      });
    }
  };

  function show(name) {
    tab = name;
    document.querySelectorAll('[data-tab]').forEach(function (b) { b.setAttribute('aria-selected', String(b.dataset.tab === name)); });
    panel.innerHTML = '<p class="empty">Caricamento…</p>';
    views[name]().then(function (h) { panel.innerHTML = h; }).catch(function (e) { if (e.message !== '401') panel.innerHTML = '<p class="empty">Errore nel caricamento. Riprova tra poco.</p>'; });
  }

  document.querySelector('.tabs').addEventListener('click', function (e) { var b = e.target.closest('[data-tab]'); if (b) show(b.dataset.tab); });
  panel.addEventListener('click', function (e) {
    var tr = e.target.closest('tr');
    var syncRequest = e.target.closest('[data-sync-richiesta]');
    var syncSubscriber = e.target.closest('[data-sync-iscritto]');
    if (syncRequest || syncSubscriber) {
      var btn = syncRequest || syncSubscriber;
      var view = syncRequest ? 'richieste' : 'iscritti';
      var payload = syncRequest ? { id: Number(tr.dataset.id) } : { email: syncSubscriber.dataset.syncIscritto };
      btn.disabled = true;
      api(view, { method: 'POST', body: JSON.stringify(payload) })
        .then(function (r) { toast(r.ok ? 'Sincronizzato con Brevo' : 'Sincronizzazione non riuscita'); if (tab === view) show(view); })
        .catch(function () { toast('Sincronizzazione non riuscita'); btn.disabled = false; });
      return;
    }
    if (e.target.closest('[data-save-ordine]')) {
      api('ordini/' + tr.dataset.id, { method: 'PATCH', body: JSON.stringify({ stato: tr.querySelector('[name=stato]').value, tracking: tr.querySelector('[name=tracking]').value }) })
        .then(function (r) { toast(r.emailInviata ? 'Salvato, email di spedizione inviata' : 'Salvato'); riepilogo(); show('ordini'); });
    }
    if (e.target.closest('[data-save-prodotto]')) {
      var prezzo = Math.round(parseFloat(tr.querySelector('[name=prezzo]').value.replace(',', '.')) * 100);
      api('prodotti', { method: 'PATCH', body: JSON.stringify({ id: tr.dataset.id, prezzo_cent: prezzo, stato: tr.querySelector('[name=stato]').value, stripe_link: tr.querySelector('[name=stripe_link]').value, stripe_link_id: tr.querySelector('[name=stripe_link_id]').value }) })
        .then(function () { toast('Prodotto salvato'); });
    }
  });
  panel.addEventListener('change', function (e) {
    if (e.target.matches('[data-save-richiesta]')) {
      api('richieste', { method: 'PATCH', body: JSON.stringify({ id: e.target.closest('tr').dataset.id, stato: e.target.value }) }).then(function () { toast('Richiesta aggiornata'); riepilogo(); });
    }
  });
  riepilogo(); show('ordini');
})();
