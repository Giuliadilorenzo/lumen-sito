import { json } from '../../../_lib/util.js';
import { righeOrdine } from '../../../_lib/schema.js';
import { ambitoDi, soloAmbito } from '../../../_lib/ambito.js';
// Ordini: elenco (filtro per stato o cliente), singolo ordine (?id=) o export CSV (?formato=csv).
export async function onRequestGet({ env, request }) {
  const u = new URL(request.url).searchParams;
  const ambito = ambitoDi(request), suoi = soloAmbito(ambito, 'o.prodotto_id');
  const base = 'SELECT o.*, p.nome AS prodotto_nome, p.foto AS prodotto_foto, p.linea AS prodotto_linea FROM ordini o LEFT JOIN prodotti p ON p.id = o.prodotto_id';
  if (u.get('id')) {
    const o = await env.DB.prepare(base + ` WHERE o.id = ? AND ${suoi}`).bind(Number(u.get('id'))).first();
    if (!o) return json({ ok: false }, 404);
    const altri = o.cliente_email ? (await env.DB.prepare(`SELECT COUNT(*) n FROM ordini o WHERE lower(o.cliente_email) = lower(?) AND ${suoi}`).bind(o.cliente_email).first()).n : 1;
    return json({ ordine: Object.assign(o, { righe: righeOrdine(o), ordiniCliente: altri }) });
  }
  const where = [suoi], args = [];
  if (u.get('stato')) { where.push('o.stato = ?'); args.push(u.get('stato')); }
  if (u.get('email')) { where.push('lower(o.cliente_email) = lower(?)'); args.push(u.get('email')); }
  const sql = base + ' WHERE ' + where.join(' AND ') + ' ORDER BY o.creato_il DESC LIMIT 1000';
  const { results } = await env.DB.prepare(sql).bind(...args).all();
  results.forEach((o) => { o.righe = righeOrdine(o); });
  if (u.get('formato') === 'csv') {
    const cols = ['id', 'creato_il', 'stato', 'cliente_nome', 'cliente_email', 'telefono', 'prodotti', 'importo_eur', 'indirizzo', 'tracking'];
    const riga = (o) => {
      let a = {}; try { a = JSON.parse(o.indirizzo || '{}'); } catch (e) {}
      const ind = [a.line1, a.line2, a.postal_code, a.city, a.state, a.country].filter(Boolean).join(', ');
      return [o.id, o.creato_il, o.stato, o.cliente_nome, o.cliente_email, o.telefono, o.righe.map((r) => r.qty + 'x ' + r.nome).join('; '), (o.importo_cent / 100).toFixed(2).replace('.', ','), ind, o.tracking]
        .map((x) => `"${String(x ?? '').replace(/"/g, '""')}"`).join(';');
    };
    return new Response('\ufeff' + cols.join(';') + '\n' + results.map(riga).join('\n'), { headers: { 'content-type': 'text/csv; charset=utf-8', 'content-disposition': `attachment; filename="ordini-${ambito}.csv"` } });
  }
  return json({ ordini: results });
}
