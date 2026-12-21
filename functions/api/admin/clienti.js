import { json } from '../../_lib/util.js';
// Clienti ricavati dagli ordini (stessa email = stesso cliente), con iscrizione alla newsletter.
export async function onRequestGet({ env }) {
  const { results } = await env.DB.prepare(`
    SELECT lower(o.cliente_email) AS email,
           MAX(o.cliente_nome) AS nome, MAX(o.telefono) AS telefono,
           COUNT(*) AS ordini,
           SUM(CASE WHEN o.stato NOT IN ('annullato','rimborsato') THEN o.importo_cent ELSE 0 END) AS speso_cent,
           MIN(o.creato_il) AS primo, MAX(o.creato_il) AS ultimo,
           (SELECT indirizzo FROM ordini x WHERE lower(x.cliente_email) = lower(o.cliente_email) ORDER BY x.creato_il DESC LIMIT 1) AS indirizzo,
           EXISTS (SELECT 1 FROM iscritti i WHERE i.email = lower(o.cliente_email) AND i.newsletter = 1) AS iscritto
    FROM ordini o
    WHERE o.stato <> 'prova' AND o.cliente_email IS NOT NULL AND o.cliente_email <> ''
    GROUP BY lower(o.cliente_email)
    ORDER BY ultimo DESC LIMIT 500`).all();
  return json({ clienti: results });
}
