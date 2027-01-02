// Modello unico delle email di Lumen (stile lifestyle, gennaio 2027).
// Lo usano le email inviate dal codice e, con sorgenti-email/genera.mjs, quelle caricate a mano su Brevo.
// Una mail = una foto, un titolo corto, un solo pulsante. Le email del sito Marketing non passano da qui.
const root = 'https://ehilumen.com';
const img = (f) => `${root}/assets/img/email/${f}`;
const OSSO = '#F7F2E9', LINEA = '#E4DACA', INK = '#2A2A2C', GRIGIO = '#6B665E', BLU = '#2B4BF2';
const FONT = "Figtree,'Helvetica Neue',Helvetica,Arial,sans-serif";
const riquadro = (contenuto, stile) => `<tr><td style="background:${OSSO};border-radius:10px;${stile}">${contenuto}</td></tr>
<tr><td height="10" style="height:10px;line-height:10px;font-size:0;">&nbsp;</td></tr>`;

// foto: [file, testo alternativo]. passi: elenco numerato. testo e dopo: HTML già pronto (usare esc() per i dati dei clienti).
export function mail({ anteprima = '', foto, titolo, testo = '', passi = [], dopo = '', cta, link, nota = '', piede, disiscrizione = false }) {
  const p = (t, extra = '') => `<p style="margin:0 0 16px;${extra}">${t}</p>`;
  const righe = [].concat(testo).filter(Boolean).map((t) => p(t)).join('');
  const sotto = [].concat(dopo).filter(Boolean).map((t) => p(t)).join('');
  const elenco = passi.length ? `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 18px;">${passi.map((t, i) => `
<tr><td width="30" valign="top" style="border-top:1px solid ${LINEA};padding:13px 0;color:${BLU};font-size:17px;line-height:1.45;">${i + 1}</td><td valign="top" style="border-top:1px solid ${LINEA};padding:13px 0;font-size:17px;line-height:1.45;">${t}</td></tr>`).join('')}
</table>` : '';
  const bottone = cta ? `<table role="presentation" cellpadding="0" cellspacing="0" style="margin:8px 0 0;"><tr><td style="background:${BLU};border-radius:99px;"><a href="${link}" style="display:inline-block;padding:15px 30px;color:#ffffff;text-decoration:none;font-size:16px;line-height:1.2;font-weight:600;">${cta}</a></td></tr></table>` : '';
  const a = (href, t) => `<a href="${href}" style="color:${GRIGIO};text-decoration:underline;">${t}</a>`;
  return `<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>Lumen</title>
<style>@font-face{font-family:Figtree;src:url(${root}/assets/fonts/Figtree.woff2) format('woff2');font-weight:300 900;font-style:normal}</style></head>
<body style="margin:0;padding:0;background:#ffffff;">
<div style="display:none;max-height:0;overflow:hidden;">${anteprima}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#ffffff;"><tr><td align="center" style="padding:10px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:580px;font-family:${FONT};color:${INK};">
${riquadro(`<a href="${root}/"><img src="${img('l-logo.png')}" width="84" alt="lumen" style="display:block;margin:0 auto;width:84px;height:auto;border:0;"></a>`, 'padding:20px;text-align:center;')}
${foto ? riquadro(`<img src="${img(foto[0])}" width="580" alt="${foto[1]}" style="display:block;width:100%;height:auto;border:0;border-radius:10px;">`, 'padding:0;') : ''}
${riquadro(`<h1 style="margin:0 0 18px;font-size:34px;line-height:1.1;font-weight:500;letter-spacing:-1px;color:${INK};">${titolo}</h1>
<div style="font-size:17px;line-height:1.5;">${righe}${elenco}${sotto}${bottone}${nota ? `<p style="margin:24px 0 0;font-size:15px;line-height:1.5;color:${GRIGIO};">${nota}</p>` : ''}</div>`, 'padding:34px 28px 36px;')}
${riquadro(`<div style="font-size:13px;line-height:1.6;color:${GRIGIO};">${a(root + '/shop/', 'Shop')} · ${a('https://www.instagram.com/ehilumen/', 'Instagram')} · ${a(root + '/privacy/', 'Privacy')}${disiscrizione ? ` · ${a('{{ unsubscribe }}', 'Disiscriviti')}` : ''}<br>${piede}<br>Lumen · P. IVA 04611870983 · ciao@ehilumen.com</div>`, 'padding:22px 28px;')}
</table></td></tr></table></body></html>`;
}
