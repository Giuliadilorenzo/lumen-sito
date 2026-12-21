import { json } from '../../_lib/util.js';
// Numeri della dashboard: contatori, totali per periodo e vendite giorno per giorno (ultimi 30 giorni).
const VALIDI = "stato NOT IN ('annullato','rimborsato','prova')"; // 'prova' = acquisti di test, non contano
export async function onRequestGet({ env, data }) {
  const q = (sql) => env.DB.prepare(sql).first();
  const [nuovi, daSpedire, richieste, iscritti, mese, oggi, sett, tot, clienti, serie] = await Promise.all([
    q("SELECT COUNT(*) n FROM ordini WHERE stato='ricevuto'"),
    q("SELECT COUNT(*) n FROM ordini WHERE stato IN ('ricevuto','in_lavorazione')"),
    q("SELECT COUNT(*) n FROM richieste WHERE stato='nuova'"),
    q('SELECT COUNT(*) n FROM iscritti WHERE newsletter = 1'),
    q(`SELECT COALESCE(SUM(importo_cent),0) n, COUNT(*) c FROM ordini WHERE ${VALIDI} AND creato_il >= date('now','start of month')`),
    q(`SELECT COALESCE(SUM(importo_cent),0) n, COUNT(*) c FROM ordini WHERE ${VALIDI} AND creato_il >= date('now')`),
    q(`SELECT COALESCE(SUM(importo_cent),0) n, COUNT(*) c FROM ordini WHERE ${VALIDI} AND creato_il >= date('now','-6 days')`),
    q(`SELECT COALESCE(SUM(importo_cent),0) n, COUNT(*) c FROM ordini WHERE ${VALIDI}`),
    q("SELECT COUNT(DISTINCT lower(cliente_email)) n FROM ordini WHERE stato <> 'prova' AND cliente_email IS NOT NULL AND cliente_email <> ''"),
    env.DB.prepare(`SELECT date(creato_il) giorno, SUM(importo_cent) cent, COUNT(*) ordini FROM ordini WHERE ${VALIDI} AND creato_il >= date('now','-29 days') GROUP BY date(creato_il)`).all(),
  ]);
  return json({
    utente: data.user.email,
    ordiniNuovi: nuovi.n, daSpedire: daSpedire.n, richiesteNuove: richieste.n, iscritti: iscritti.n,
    incassoMeseCent: mese.n, ordiniMese: mese.c,
    oggiCent: oggi.n, ordiniOggi: oggi.c,
    settimanaCent: sett.n, ordiniSettimana: sett.c,
    totaleCent: tot.n, ordiniTotali: tot.c, clienti: clienti.n,
    serie: serie.results,
  });
}
