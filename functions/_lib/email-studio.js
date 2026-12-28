import { esc } from './util.js';

// Solo il primo nome, e solo se sembra un nome: il modulo è pubblico e l'email parte verso l'indirizzo scritto lì.
export function primoNome(nome) {
  const n = String(nome || '').trim().split(/\s+/)[0] || '';
  return /^[\p{L}'’-]{2,20}$/u.test(n) ? n[0].toLocaleUpperCase('it') + n.slice(1) : '';
}

// Risposta automatica al modulo Studio.
export function emailRichiestaStudio(nome) {
  const n = primoNome(nome);
  const passo = (i, colore, testo, titolo, riga) => `<tr><td valign="top" width="46" style="padding:12px 0;"><div style="width:32px;height:32px;line-height:32px;border-radius:16px;background:${colore};color:${testo};text-align:center;font-weight:800;font-size:15px;">${i}</div></td><td style="padding:12px 0;"><b>${titolo}</b><br>${riga}</td></tr>`;
  return {
    subject: 'La tua richiesta è arrivata',
    html: `<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Lumen Studio</title></head>
<body style="margin:0;padding:0;background:#FBF1E6;">
<div style="display:none;max-height:0;overflow:hidden;">Ti rispondo entro due giorni lavorativi con una prima analisi gratuita.</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FBF1E6;"><tr><td align="center" style="padding:28px 14px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;font-family:Helvetica,Arial,sans-serif;color:#1F1A1C;">
<tr><td style="padding:0 6px 22px;font-size:22px;font-weight:800;letter-spacing:-0.5px;">lumen<span style="color:#2B4BF2;">&#10022;</span> <span style="font-family:'Courier New',monospace;font-size:13px;font-weight:600;letter-spacing:0;">studio</span></td></tr>
<tr><td style="padding:0 6px;font-size:17px;line-height:1.55;">
<h1 style="margin:0 0 22px;font-size:30px;line-height:1.15;font-weight:800;letter-spacing:-0.8px;">La tua richiesta è arrivata.</h1>
<p style="margin:0 0 16px;">Ciao${n ? ' ' + esc(n) : ''},</p>
<p style="margin:0 0 22px;">grazie per avermi scritto. Ti rispondo <b>entro due giorni lavorativi</b>. Ecco cosa succede adesso:</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 24px;"><tr><td style="background:#ffffff;border-radius:22px;padding:12px 22px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:16px;line-height:1.45;">${passo(1, '#2B4BF2', '#ffffff', 'Leggo e guardo', 'Il sito, gli annunci e il percorso d’acquisto, per quello che c’è già.')}${passo(2, '#2B4BF2', '#ffffff', 'Ti scrivo una prima analisi', 'È gratuita: cosa funziona, dove si perde qualcosa e da dove partirei.')}${passo(3, '#2B4BF2', '#ffffff', 'Decidi con calma', 'Se vuoi continuare, ti preparo un preventivo. Altrimenti l’analisi resta tua.')}</table></td></tr></table>
<p style="margin:0 0 16px;">Hai dimenticato un dettaglio? Rispondi a questa email e lo aggiungo alla tua richiesta.</p>
<p style="margin:26px 0 0;">A presto,<br>Lumen Studio &#10022;</p></td></tr>
<tr><td style="padding:30px 6px 0;font-size:13px;line-height:1.5;color:#5A5650;">Ricevi questa email perché il tuo indirizzo è stato scritto nel modulo di <a href="https://marketing.ehilumen.com/" style="color:#5A5650;">marketing.ehilumen.com</a>. Se non l’hai fatto tu, puoi ignorarla.</td></tr>
</table></td></tr></table></body></html>`,
  };
}
