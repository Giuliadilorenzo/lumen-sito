// Anteprime di tutte le email di Lumen. Uso: node sorgenti-email/genera.mjs CARTELLA
import { mkdirSync, writeFileSync } from 'node:fs';
import brevo from './brevo.mjs';
import * as t from '../functions/_lib/mail-testi.js';
import * as g from '../functions/_lib/gennaio.js';
const dir = process.argv[2] || 'anteprime-email';
mkdirSync(dir, { recursive: true });
const r = 'https://ehilumen.com/risorse/file/';
const codice = [
  ['sfondi', 'Subito, chi scarica gli sfondi', t.mailSfondi(r + 'sfondi/lumen-sfondi-gratis.zip')],
  ['pdf-kakebo', 'Subito, chi scarica il PDF Kakebo', t.mailPdfKakebo(r + 'un-mese-di-kakebo-lumen.pdf')],
  ['ordine-ricevuto', 'Ordine ricevuto', t.mailOrdine('Anna', '1× Prodotto di prova')],
  ['ordine-spedito', 'Ordine spedito', t.mailSpedito('Anna', 'Prodotto di prova', 'AB123')],
  ['foglio-vita-vera', 'Acquisto foglio Vita vera', t.mailFoglio('Anna', '7,90 €', 'Via di prova 1<br>00100 Roma (RM)', 'https://ehilumen.com/linee/adesivi/condizioni/')],
  ['kakebo-in-due', 'Acquisto Kakebo in due', t.mailInDue('Anna', 'https://ehilumen.com/api/kakebo-in-due?key=prova')],
].map(([chiave, quando, m]) => ({ chiave, quando, oggetto: m.subject, html: m.html }));
const gennaio = g.mailKit().includes('l-logo.png') ? [
  { chiave: 'gennaio-kit', quando: 'Subito, chi si iscrive alla challenge', oggetto: 'Ecco il tuo Kakebo da stampare', html: g.mailKit() },
  ...g.emails.filter((e) => e[0] >= 10).map((e) => { const c = g.campaign(e, 'ciao@ehilumen.com'); return { chiave: 'gennaio-' + e[0], quando: e[0] + ' gennaio, ore 9', oggetto: c.subject, html: c.htmlContent }; }),
] : [];
const tutte = [...brevo, ...codice, ...gennaio];
for (const m of tutte) writeFileSync(`${dir}/${m.chiave}.html`, m.html);
writeFileSync(`${dir}/indice.json`, JSON.stringify(tutte.map(({ html, ...x }) => ({ ...x, kb: +(html.length / 1024).toFixed(1) })), null, 1));
console.log(tutte.length + ' email in ' + dir);
