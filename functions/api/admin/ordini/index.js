import { json } from '../../../_lib/util.js';
export async function onRequestGet({ env, request }) {
  const stato = new URL(request.url).searchParams.get('stato');
  const sql = `SELECT o.*, p.nome AS prodotto_nome FROM ordini o LEFT JOIN prodotti p ON p.id = o.prodotto_id
               ${stato ? 'WHERE o.stato = ?' : ''} ORDER BY o.creato_il DESC LIMIT 200`;
  const st = env.DB.prepare(sql);
  const { results } = await (stato ? st.bind(stato) : st).all();
  return json({ ordini: results });
}
