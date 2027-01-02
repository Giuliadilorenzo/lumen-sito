import { json, readBody, clean, isEmail, sameOrigin, brevoEmail, esc, BREVO_NEWSLETTER_LIST, BREVO_STUDIO_EMAIL_LIST } from '../_lib/util.js';
import { STUDIO_EMAIL } from '../_lib/desk.js';
import { iscrivi, LISTE_ATTESA } from '../_lib/iscrizioni.js';
import { copiaSuFoglio } from '../_lib/foglio.js';
import { mailSfondi, mailPdfKakebo } from '../_lib/mail-testi.js';

// Risorse gratuite: id (come in contenuti.py, senza "risorsa-") → email da mandare
const RISORSE = {
  'un-mese-di-kakebo': {
    titolo: 'Un mese di kakebo',
    lista: 4, // lista Brevo «Risorsa · Un mese di kakebo»: fa partire l'automazione dei 25 giorni
    file: 'https://ehilumen.com/risorse/file/un-mese-di-kakebo-lumen.pdf',
    mail: mailPdfKakebo,
  },
  'sfondi-telefono': {
    titolo: 'Sfondi per il telefono',
    lista: 11, // lista Brevo «Risorsa · Sfondi telefono»: fa partire la sequenza di benvenuto
    file: 'https://ehilumen.com/risorse/file/sfondi/lumen-sfondi-gratis.zip',
    mail: mailSfondi,
  },
  'calcolatore-reel': {
    oggetto: 'Il tuo calcolatore: quanto ti resta di un Reel ✦',
    titolo: 'Quanto ti resta di un Reel?',
    studio: true, // sito Marketing: lista promozionale separata, niente newsletter di Lumen
    lista: 13, // lista Brevo «Risorsa · Calcolatore Reel»: fa partire le 3 email verso Creator Desk
    pagina: 'https://www.dilorenzogiulia.com/calcolatore-reel/',
    file: 'https://www.dilorenzogiulia.com/assets/file/calcolatore-reel.html',
    html: emailCalcolatore,
  },
};

// Sorgente: creator-desk/lead-gen/email/benvenuto.py nei file di progetto.
function emailCalcolatore() {
  return `<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Giulia Di Lorenzo</title></head>
<body style="margin:0;padding:0;background:#FBF1E6;">
<div style="display:none;max-height:0;overflow:hidden;">Aprilo dal telefono o dal computer: ti dice chi ti deve ancora pagare.</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FBF1E6;"><tr><td align="center" style="padding:28px 14px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;font-family:Helvetica,Arial,sans-serif;color:#1F1A1C;">
<tr><td style="padding:0 6px 18px;font-size:22px;font-weight:800;letter-spacing:-0.5px;">Giulia Di Lorenzo</td></tr>
<tr><td style="background:#F7A8C8;border-radius:24px;padding:30px 28px;">
<p style="margin:0 0 10px;font-family:'Courier New',monospace;font-size:12px;font-weight:700;letter-spacing:1px;">IL TUO CALCOLATORE</p>
<h1 style="margin:0;font-size:30px;line-height:1.12;font-weight:800;letter-spacing:-0.8px;">Quanto ti resta<br><span style="background:#D6F27E;">di un Reel?</span></h1>
</td></tr>
<tr><td style="padding:26px 6px 8px;font-size:17px;line-height:1.55;"><p style="margin:0 0 22px;"><a href="https://www.dilorenzogiulia.com/calcolatore-reel/"><img src="https://www.dilorenzogiulia.com/assets/img/email/calcolatore-reel.jpg" width="548" alt="Esempio: un Reel da 250 €, 150 € ancora da ricevere, 60 € da spendere" style="display:block;width:100%;height:auto;border:0;border-radius:24px;"></a></p><p style="margin:0 0 16px;">Ciao,</p><p style="margin:0 0 16px;">ecco il calcolatore che hai chiesto. Si apre nel browser, anche dal telefono, e i dati che scrivi restano solo lì.</p><p style="margin:22px 0 28px;"><a href="https://www.dilorenzogiulia.com/calcolatore-reel/?utm_source=brevo&amp;utm_medium=email&amp;utm_campaign=calcolatore-0" style="display:inline-block;background:#1F1A1C;color:#ffffff;text-decoration:none;font-weight:700;font-size:16px;padding:15px 24px;border-radius:40px;">Apri il calcolatore</a></p><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 24px;"><tr><td style="background:#ffffff;border-radius:22px;padding:12px 22px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:16px;line-height:1.45;"><tr><td valign="top" width="46" style="padding:12px 0;"><div style="width:32px;height:32px;line-height:32px;border-radius:16px;background:#2B4BF2;color:#ffffff;text-align:center;font-weight:800;font-size:15px;">1</div></td><td style="padding:12px 0;"><b>Scrivi una collaborazione</b><br>Compenso, quanto hai già incassato e quanto hai speso.</td></tr><tr><td valign="top" width="46" style="padding:12px 0;"><div style="width:32px;height:32px;line-height:32px;border-radius:16px;background:#2B4BF2;color:#ffffff;text-align:center;font-weight:800;font-size:15px;">2</div></td><td style="padding:12px 0;"><b>Guarda «Da ricevere»</b><br>È quello che i brand ti devono ancora pagare.</td></tr><tr><td valign="top" width="46" style="padding:12px 0;"><div style="width:32px;height:32px;line-height:32px;border-radius:16px;background:#2B4BF2;color:#ffffff;text-align:center;font-weight:800;font-size:15px;">3</div></td><td style="padding:12px 0;"><b>Guarda «Puoi spendere»</b><br>Quello che ti resta, messa da parte la quota per le tasse.</td></tr></table></td></tr></table><p style="margin:0 0 16px;">Preferisci averlo sul computer? <a href="https://www.dilorenzogiulia.com/assets/file/calcolatore-reel-lumen-studio.html" style="color:#2B4BF2;">Scarica il file</a>: funziona anche senza connessione.</p><p style="margin:0 0 16px;">Nei prossimi giorni ti scriviamo altre quattro volte: come chiedere un saldo in ritardo, cosa mettere per iscritto con un brand e come funziona <a href="https://www.dilorenzogiulia.com/creator-desk/?utm_source=brevo&amp;utm_medium=email&amp;utm_campaign=calcolatore-0" style="color:#2B4BF2;">Creator Desk</a>, il nostro gestionale per creator.</p>
<p style="margin:26px 0 0;">Giulia Di Lorenzo</p></td></tr>
<tr><td style="padding:26px 6px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td style="background:#2B4BF2;border-radius:18px;padding:18px 22px;color:#ffffff;font-size:13px;line-height:1.5;">Ricevi questa email perché hai chiesto il calcolatore gratuito di Giulia Di Lorenzo. Puoi cancellarti in qualsiasi momento dal link nelle nostre email. <a href="https://www.dilorenzogiulia.com/" style="color:#ffffff;">www.dilorenzogiulia.com</a></td></tr></table></td></tr>
</table></td></tr></table></body></html>`;
}

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await readBody(request);
  const email = clean(b.email, 200).toLowerCase();
  if (!isEmail(email)) return json({ ok: false, errore: 'email non valida' }, 400);
  const fonte = clean((b.fonte ? b.fonte + ' · ' : '') + (request.headers.get('referer') || ''), 300);
  const tag = clean(b.fonte, 40) || 'newsletter';
  const riga = { email, modulo: tag, pagina: (request.headers.get('referer') || '').split(/[?#]/)[0] };
  // Trappola anti-spam: niente liste né email, ma il contatto resta sul foglio, da controllare a mano.
  if (b.lumen_vuoto) {
    await copiaSuFoglio({ ...riga, nota: 'DA CONTROLLARE: possibile spam, non inviato a Brevo' });
    return json({ ok: true });
  }
  // risorse gratuite: ogni risorsa ha la sua lista Brevo, oltre alla newsletter
  const risorsa = tag.startsWith('risorsa-') && Object.hasOwn(RISORSE, tag.slice(8)) ? RISORSE[tag.slice(8)] : null;
  // liste d'attesa: solo la lista dell'uscita, la newsletter se la persona spunta la casella
  const attesa = Object.hasOwn(LISTE_ATTESA, tag) ? LISTE_ATTESA[tag] : null;
  const liste = attesa ? [attesa, ...(b.marketing === 'si' ? [BREVO_NEWSLETTER_LIST] : [])]
    : [risorsa && risorsa.studio ? BREVO_STUDIO_EMAIL_LIST : BREVO_NEWSLETTER_LIST, ...(risorsa && risorsa.lista ? [risorsa.lista] : [])];
  // Tre copie indipendenti: foglio Google, backoffice e Brevo. Basta che una riesca per non perdere il contatto.
  const [foglio, { saved, brevo }] = await Promise.all([copiaSuFoglio(riga), iscrivi(env, { email, fonte, tag, liste })]);
  if (!foglio && env.NOTIFICHE_EMAIL) await brevoEmail(env, { to: env.NOTIFICHE_EMAIL, subject: 'Iscrizione non copiata sul foglio Google', html: `<p>${esc(email)} (${esc(tag)}) non è sul foglio di sicurezza. Backoffice: ${saved ? 'sì' : 'no'}. Brevo: ${brevo ? 'sì' : 'no'}.</p>` }).catch(() => {});
  if (!brevo && !saved && !foglio) return json({ ok: false, errore: 'Non siamo riusciti a registrare la tua email. Riprova tra poco.' }, 503);
  if (!brevo) {
    console.error('Lumen: iscrizione salvata ma non sincronizzata con Brevo');
    if (env.NOTIFICHE_EMAIL) await brevoEmail(env, { to: env.NOTIFICHE_EMAIL, subject: 'Iscrizione Lumen da sincronizzare', html: '<p>Una nuova iscrizione è stata salvata ma non è ancora presente in Brevo. Apri Iscritti per riprovare.</p>' }).catch(() => {});
  }
  // e manda subito l'email con il link al PDF
  if (risorsa) {
    await brevoEmail(env, { to: email, ...(risorsa.studio ? { mittente: 'Giulia Di Lorenzo', da: env.BREVO_SENDER_STUDIO, rispondi: STUDIO_EMAIL } : {}), ...(risorsa.mail ? risorsa.mail(risorsa.file) : { subject: risorsa.oggetto, html: risorsa.html(risorsa) }) }).catch(() => {});
  }
  return json({ ok: true, brevo_ok: brevo, salvato: saved, foglio });
}
