import { esc } from './util.js';
import { ckConti, ckTesti, ckEuro, ckCento, ckRoas } from './checkup.js';

const SITO = 'https://www.dilorenzogiulia.com';

// Stessi conti con una sola cosa cambiata, per vedere quale pesa di più.
export function ckProve(d, r) {
  const spesa = (x) => { const y = ckConti(x); return y.margine > 0 ? ckEuro(y.margine) : 'ancora nulla'; };
  const visita = (quota) => ckEuro(Math.max(0, r.margine) * quota / 100);
  const prove = [['Oggi', r.margine > 0 ? ckEuro(r.margine) : 'nulla', d.visite ? visita(r.quota) : 'n.d.']];
  const con = (titolo, x) => { const y = ckConti(x); prove.push([titolo, spesa(x), d.visite ? ckEuro(Math.max(0, y.margine) * r.quota / 100) : 'n.d.']); };
  con('Ordine medio più alto del 10%, a parità di costi', { ...d, prezzo: d.prezzo * 1.1 });
  if (d.spedizione >= 1) con('1 € in meno di spedizione, imballo o commissioni', { ...d, spedizione: d.spedizione - 1 });
  if (d.visite && r.margine > 0) prove.push(['Mezzo ordine in più ogni 100 visite', ckEuro(r.margine), visita(r.quota + 0.5)]);
  return prove;
}

export function emailCheckup(d, r) {
  const t = ckTesti(r);
  const riga = (a, b, forte) => `<tr><td style="padding:9px 12px 9px 0;border-top:1px solid #d8d0cb;">${a}</td><td align="right" style="padding:9px 0;border-top:1px solid #d8d0cb;white-space:nowrap;${forte ? 'font-weight:bold;' : ''}">${b}</td></tr>`;
  const tab = (righe) => `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:16px;line-height:1.4;margin:0 0 30px;">${righe}</table>`;
  const h = (x) => `<h2 style="margin:0 0 12px;font-size:21px;line-height:1.2;font-weight:normal;letter-spacing:-0.5px;">${x}</h2>`;
  const conto = riga('Pagato dal cliente', ckEuro(d.prezzo)) + (d.iva ? riga(`IVA al ${d.iva}%`, '- ' + ckEuro(r.iva)) : '') + riga('Prodotti', '- ' + ckEuro(d.prodotto)) + riga('Spedizione, imballo, commissioni', '- ' + ckEuro(d.spedizione)) + riga('Quello che resta', ckEuro(r.margine), true);
  const numeri = (r.margine > 0 ? riga('Spesa massima per un cliente, per andare in pari', ckEuro(r.margine), true) + riga('Resa minima (ROAS), ordini contati IVA inclusa', ckRoas(r.roas)) + (d.iva ? riga('Resa minima (ROAS), ordini contati senza IVA', ckRoas(r.roasNetto)) : '') : '')
    + (d.visite ? riga(`Ordini ogni 100 visite (${d.ordini.toLocaleString('it-IT', { useGrouping: 'always' })} su ${d.visite.toLocaleString('it-IT', { useGrouping: 'always' })})`, ckCento(r.quota)) : '')
    + (r.serve ? riga(`Ordini ogni 100 visite per andare in pari, con clic da ${ckEuro(r.clic)}`, ckCento(r.serve)) : '')
    + (d.ordini || d.ads ? riga('Resta nel mese, prima di tasse e spese fisse', ckEuro(r.resta)) : '');
  const prove = `<tr><td style="padding:0 12px 9px 0;font-size:14px;color:#655B56;">Se cambia solo questo</td><td align="right" style="padding:0 0 9px 8px;font-size:14px;color:#655B56;">Spesa massima per cliente</td><td align="right" style="padding:0 0 9px 12px;font-size:14px;color:#655B56;">Spesa massima per visita</td></tr>`
    + ckProve(d, r).map(([a, b, c]) => `<tr><td style="padding:9px 12px 9px 0;border-top:1px solid #d8d0cb;">${a}</td><td align="right" style="padding:9px 0 9px 8px;border-top:1px solid #d8d0cb;">${b}</td><td align="right" style="padding:9px 0 9px 12px;border-top:1px solid #d8d0cb;">${c}</td></tr>`).join('');
  const p = (x) => `<p style="margin:0 0 16px;">${x}</p>`;
  return {
    subject: 'Il check-up del tuo negozio',
    html: `<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Il check-up del tuo negozio</title></head>
<body style="margin:0;padding:0;background:#f3f1ef;">
<div style="display:none;max-height:0;overflow:hidden;">${esc(t.titolo)}. Qui trovi tutti i passaggi del conto.</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f3f1ef;"><tr><td align="center" style="padding:32px 20px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:580px;font-family:Helvetica,Arial,sans-serif;color:#3B3431;font-size:17px;line-height:1.5;">
<tr><td style="padding:0 0 26px;font-size:21px;letter-spacing:-0.7px;">Giulia Di Lorenzo</td></tr>
<tr><td style="background:#E6D7CE;border-radius:22px;padding:30px 28px 16px;"><h1 style="margin:0 0 16px;font-size:36px;line-height:1.05;font-weight:normal;letter-spacing:-1.6px;">${esc(t.titolo)}</h1>${p(esc(t.perche))}${t.note.map((x) => p(`<span style="font-size:15px;color:#655B56;">${esc(x)}</span>`)).join('')}</td></tr>
<tr><td style="padding:34px 0 0;">${h('Il conto di un ordine')}${tab(conto)}${h('I numeri da tenere d’occhio')}${tab(numeri)}
${h('Tre cose da cui cominciare')}<ol style="margin:0 0 30px;padding-left:22px;">${t.passi.map((x) => `<li style="margin:0 0 10px;">${esc(x)}</li>`).join('')}</ol>
${h('Cosa cambierebbe')}${tab(prove)}
${p('È un’indicazione, non una certezza: il conto non comprende resi, tasse, spese fisse e clienti che tornano a comprare.')}
${p(`Se ti va di guardarlo insieme, rispondi a questa email oppure prenota <a href="${SITO}/consulenza/" style="color:#3B3431;">un’ora di consulenza</a>. Per rifare il conto con altri numeri, il check-up è <a href="${SITO}/check-up/" style="color:#3B3431;">sempre qui</a>.`)}
<p style="margin:26px 0 0;">A presto,<br>Giulia</p></td></tr>
<tr><td style="padding:34px 0 0;font-size:13px;line-height:1.5;color:#655B56;">Ricevi questa email perché il tuo indirizzo è stato scritto nel check-up di <a href="${SITO}/" style="color:#655B56;">www.dilorenzogiulia.com</a>. Se non l’hai fatto tu, puoi ignorarla.</td></tr>
</table></td></tr></table></body></html>`,
  };
}
