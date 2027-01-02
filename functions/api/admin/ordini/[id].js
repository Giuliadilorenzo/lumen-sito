import { json, clean, brevoEmail } from '../../../_lib/util.js';
import { mailSpedito } from '../../../_lib/mail-testi.js';
const STATI = ['ricevuto', 'in_lavorazione', 'spedito', 'consegnato', 'annullato', 'rimborsato'];

export async function onRequestPatch({ env, request, params }) {
  const id = Number(params.id);
  const b = await request.json();
  const stato = clean(b.stato, 30), tracking = clean(b.tracking, 200);
  const nota = typeof b.nota_interna === 'string' ? clean(b.nota_interna, 2000) : null;
  if (stato && !STATI.includes(stato)) return json({ ok: false, errore: 'stato non valido' }, 400);
  const prima = await env.DB.prepare('SELECT o.*, p.nome AS prodotto_nome, p.linea AS prodotto_linea FROM ordini o LEFT JOIN prodotti p ON p.id = o.prodotto_id WHERE o.id = ?').bind(id).first();
  if (!prima) return json({ ok: false }, 404);
  await env.DB.prepare("UPDATE ordini SET stato = COALESCE(NULLIF(?, ''), stato), tracking = ?, nota_interna = ?, aggiornato_il = datetime('now') WHERE id = ?")
    .bind(stato, typeof b.tracking === 'string' ? tracking : prima.tracking, nota === null ? prima.nota_interna : nota, id).run();
  let emailInviata = false;
  // I prodotti digitali arrivano via email dopo il pagamento: niente avviso di spedizione.
  if (prima.prodotto_linea !== 'digitale' && stato === 'spedito' && prima.stato !== 'spedito' && prima.cliente_email) {
    const t = tracking || prima.tracking;
    emailInviata = await brevoEmail(env, {
      to: prima.cliente_email, name: prima.cliente_nome, ...mailSpedito(prima.cliente_nome, prima.prodotto_nome, t),
    }).catch(() => false);
  }
  return json({ ok: true, emailInviata });
}
