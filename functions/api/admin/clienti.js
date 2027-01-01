import { json, BREVO_STUDIO_EMAIL_LIST } from '../../_lib/util.js';
import { ambitoDi, soloAmbito } from '../../_lib/ambito.js';
// Clienti ricavati dagli ordini (stessa email = stesso cliente), con iscrizione alla newsletter.
export async function onRequestGet({ env, request }) {
  const ambito = ambitoDi(request);
  const iscritto = ambito === 'marketing' ? `',' || COALESCE(i.liste, '') || ',' LIKE '%,${BREVO_STUDIO_EMAIL_LIST},%'` : 'i.newsletter = 1';
  const { results } = await env.DB.prepare(`
    SELECT lower(o.cliente_email) AS email,
           MAX(o.cliente_nome) AS nome, MAX(o.telefono) AS telefono,
           COUNT(*) AS ordini,
           SUM(CASE WHEN o.stato NOT IN ('annullato','rimborsato') THEN o.importo_cent ELSE 0 END) AS speso_cent,
           MIN(o.creato_il) AS primo, MAX(o.creato_il) AS ultimo,
           (SELECT indirizzo FROM ordini x WHERE lower(x.cliente_email) = lower(o.cliente_email) AND ${soloAmbito(ambito, 'x.prodotto_id')} ORDER BY x.creato_il DESC LIMIT 1) AS indirizzo,
           EXISTS (SELECT 1 FROM iscritti i WHERE i.email = lower(o.cliente_email) AND ${iscritto}) AS iscritto
    FROM ordini o
    WHERE o.cliente_email IS NOT NULL AND o.cliente_email <> '' AND ${soloAmbito(ambito, 'o.prodotto_id')}
    GROUP BY lower(o.cliente_email)
    ORDER BY ultimo DESC LIMIT 500`).all();
  return json({ clienti: results });
}
