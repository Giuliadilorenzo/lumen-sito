import { json, readBody, clean, isEmail, sameOrigin, brevoAddContact, brevoEmail, esc } from '../_lib/util.js';

// Risorse gratuite: id (come in contenuti.py, senza "risorsa-") → email da mandare
const RISORSE = {
  'un-mese-di-kakebo': {
    oggetto: 'Il tuo mese di kakebo è qui ✦',
    titolo: 'Un mese di kakebo',
    lista: 4, // lista Brevo «Risorsa · Un mese di kakebo»: fa partire l'automazione dei 25 giorni
    file: 'https://ehilumen.com/risorse/file/un-mese-di-kakebo-lumen.pdf',
  },
  'sfondi-telefono': {
    oggetto: 'I tuoi sfondi Lumen ✦',
    titolo: 'Sfondi per il telefono',
    lista: 11, // lista Brevo «Risorsa · Sfondi telefono»: fa partire la sequenza di benvenuto
    file: 'https://ehilumen.com/risorse/file/sfondi/lumen-sfondi-gratis.zip',
    html: emailSfondi,
  },
  'calcolatore-reel': {
    oggetto: 'Il tuo calcolatore: quanto ti resta di un Reel ✦',
    titolo: 'Quanto ti resta di un Reel?',
    lista: null, // TODO: lista Brevo «Risorsa · Calcolatore Reel» (fa partire le 3 email verso Creator Desk)
    pagina: 'https://studio.ehilumen.com/calcolatore-reel/',
    file: 'https://studio.ehilumen.com/assets/file/calcolatore-reel-lumen-studio.html',
    html: emailCalcolatore,
  },
};

function emailCalcolatore(r) {
  const btn = 'display:inline-block;background:#1F1A1C;color:#FFFFFF;text-decoration:none;font-weight:800;padding:14px 26px;border-radius:999px';
  return `<div style="font-family:Arial,Helvetica,sans-serif;color:#1F1A1C;max-width:560px;margin:0 auto;line-height:1.55;font-size:16px">
<p style="font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:#2B4BF2;margin:0 0 6px">lumen studio ✦ strumenti per creator</p>
<h1 style="font-size:30px;line-height:1.1;margin:0 0 16px">${r.titolo}</h1>
<p>Ciao! Ecco il calcolatore che hai chiesto. Scrivi le tue collaborazioni e scopri subito chi ti deve ancora pagare e quanto ti resta, tolte le spese.</p>
<p style="margin:26px 0"><a href="${r.pagina}" style="${btn}">Apri il calcolatore</a></p>
<p>Preferisci averlo sul computer, anche offline? <a href="${r.file}" style="color:#2B4BF2">Scarica il file</a> e aprilo con il browser. I dati restano solo lì.</p>
<p><b>Un consiglio:</b> aggiorna la colonna «Incassato» il giorno stesso in cui arriva il bonifico. È il modo più semplice per non dover rincorrere nessuno a fine mese.</p>
<p>Se ti serve anche un posto per brief, scadenze e media kit, c’è <a href="https://studio.ehilumen.com/creator-desk/?utm_source=brevo&amp;utm_medium=email&amp;utm_campaign=calcolatore-0" style="color:#2B4BF2">Creator Desk</a>.</p>
<p>A presto,<br>Lumen Studio ✦</p>
<p style="font-size:12px;color:#5A5650;margin-top:30px">Ricevi questa email perché hai chiesto il calcolatore su studio.ehilumen.com. Puoi cancellarti dalla newsletter in qualsiasi momento dal link nelle nostre email.</p>
</div>`;
}

function emailSfondi(r) {
  const btn = 'display:inline-block;background:#2B4BF2;color:#FFF8F2;text-decoration:none;font-weight:800;padding:14px 26px;border-radius:999px';
  return `<div style="font-family:Arial,Helvetica,sans-serif;color:#141414;max-width:560px;margin:0 auto;line-height:1.55;font-size:16px">
<p style="font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:#2B4BF2;margin:0 0 6px">lumen ✦ risorse gratuite</p>
<h1 style="font-size:30px;line-height:1.1;margin:0 0 16px">${r.titolo}</h1>
<p>Ciao! Gli sfondi li hai già sbloccati sul sito. Te li lasciamo anche qui, nel caso vuoi riscaricarli più avanti.</p>
<p style="margin:26px 0"><a href="${r.file}" style="${btn}">Scarica tutti gli sfondi</a></p>
<p>Le frasi vengono dai nostri fogli adesivi: se ti piacciono sul telefono, prova ad attaccarle al pc.</p>
<p>A presto,<br>Lumen ✦</p>
<p style="font-size:12px;color:#5A5650;margin-top:30px">Ricevi questa email perché hai scaricato una risorsa gratuita su ehilumen.com. Puoi cancellarti dalla newsletter in qualsiasi momento dal link nelle nostre email.</p>
</div>`;
}

function emailRisorsa(r) {
  const btn = 'display:inline-block;background:#2B4BF2;color:#FFF8F2;text-decoration:none;font-weight:800;padding:14px 26px;border-radius:999px';
  return `<div style="font-family:Arial,Helvetica,sans-serif;color:#141414;max-width:560px;margin:0 auto;line-height:1.55;font-size:16px">
<p style="font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:#2B4BF2;margin:0 0 6px">lumen ✦ risorse gratuite</p>
<h1 style="font-size:30px;line-height:1.1;margin:0 0 16px">${r.titolo}</h1>
<p>Ciao! Ecco il PDF che hai chiesto: 10 pagine A4 da stampare per provare il kakebo per un mese intero.</p>
<p style="margin:26px 0"><a href="${r.file}" style="${btn}">Scarica il PDF</a></p>
<p><b>Come iniziare, in tre righe:</b></p>
<ul style="padding-left:20px">
<li>Stampa le pagine (anche in bianco e nero, i colori delle categorie sono segnati con le lettere N, O, C, E).</li>
<li>Compila la pagina di inizio mese: entrate, spese fisse e quanto vuoi mettere da parte.</li>
<li>Ogni sera, due minuti: scrivi le spese del giorno nella colonna giusta.</li>
</ul>
<p>Se hai dubbi su dove mettere una spesa, c’è la guida <a href="https://ehilumen.com/blog/categorie-kakebo/" style="color:#2B4BF2">Le 4 categorie del kakebo, con esempi</a>.</p>
<p>Ti va di provare? <a href="https://ehilumen.com/gennaio/">Gennaio, facciamo i conti</a> raccoglie 30 attività da fare con il tuo Kakebo. Se condividi una foto con #ehilumen, copri cifre e dati personali.</p>
<p>E se dopo un mese vuoi continuare, c’è il <a href="https://ehilumen.com/kakebo-2027/" style="color:#2B4BF2">Kakebo 2027</a>, il quaderno per tutto l’anno.</p>
<p>A presto,<br>Lumen ✦</p>
<p style="font-size:12px;color:#5A5650;margin-top:30px">Ricevi questa email perché hai scaricato una risorsa gratuita su ehilumen.com. Puoi cancellarti dalla newsletter in qualsiasi momento dal link nelle nostre email.</p>
</div>`;
}

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await readBody(request);
  if (b.website) return json({ ok: true }); // trappola anti-spam
  const email = clean(b.email, 200).toLowerCase();
  if (!isEmail(email)) return json({ ok: false, errore: 'email non valida' }, 400);
  const fonte = clean((b.fonte ? b.fonte + ' · ' : '') + (request.headers.get('referer') || ''), 300);
  const tag = clean(b.fonte, 40) || 'newsletter';
  // risorse gratuite: ogni risorsa ha la sua lista Brevo, oltre alla newsletter
  const risorsa = tag.startsWith('risorsa-') ? RISORSE[tag.replace(/^risorsa-/, '')] : null;
  // Prima salva localmente, così un errore temporaneo di Brevo non perde l'iscrizione.
  let saved = false;
  if (env.DB) {
    try {
      await env.DB.prepare('INSERT INTO iscritti (email, fonte, brevo_ok) VALUES (?, ?, 0) ON CONFLICT(email) DO UPDATE SET fonte = excluded.fonte, brevo_ok = 0')
        .bind(email, fonte).run();
      saved = true;
    } catch { console.error('Lumen: impossibile salvare localmente l’iscrizione'); }
  }
  const brevo = await brevoAddContact(env, email, { FONTE: tag }, risorsa && risorsa.lista ? [risorsa.lista] : []).catch(() => false);
  if (!brevo && !saved) return json({ ok: false, errore: 'Non siamo riusciti a registrare la tua email. Riprova tra poco.' }, 503);
  if (!brevo) {
    console.error('Lumen: iscrizione salvata ma non sincronizzata con Brevo');
    if (env.NOTIFICHE_EMAIL) await brevoEmail(env, { to: env.NOTIFICHE_EMAIL, subject: 'Iscrizione Lumen da sincronizzare', html: '<p>Una nuova iscrizione è stata salvata nel backoffice ma non è ancora presente in Brevo. Apri Iscritti per riprovare.</p>' }).catch(() => {});
  }
  if (saved && brevo) {
    try { await env.DB.prepare('UPDATE iscritti SET brevo_ok = 1 WHERE email = ? AND fonte = ?').bind(email, fonte).run(); }
    catch { console.error('Lumen: impossibile registrare lo stato di sincronizzazione dell’iscrizione'); }
  }
  // e manda subito l'email con il link al PDF
  if (risorsa) {
    await brevoEmail(env, { to: email, subject: risorsa.oggetto, html: (risorsa.html || emailRisorsa)(risorsa) }).catch(() => {});
  }
  // popup di benvenuto: manda il codice sconto, se è stato impostato su Cloudflare (CODICE_BENVENUTO)
  if (clean(b.fonte, 30) === 'popup' && env.CODICE_BENVENUTO) {
    const codice = esc(String(env.CODICE_BENVENUTO).trim());
    await brevoEmail(env, {
      to: email, subject: 'Il tuo codice di benvenuto ✦',
      html: `<p>Ciao!</p><p>Benvenuta, benvenuto nel club Lumen. Ecco il tuo codice per il primo ordine su <a href="https://ehilumen.com/shop/">ehilumen.com</a>:</p><p style="font-size:22px;font-weight:800;letter-spacing:.06em">${codice}</p><p>Lo inserisci nella pagina di pagamento, alla voce «Aggiungi codice promozionale».</p><p>A presto,<br>Lumen ✦</p>`,
    }).catch(() => {});
  }
  return json({ ok: true, brevo_ok: brevo });
}
