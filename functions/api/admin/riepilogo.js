import { json } from '../../_lib/util.js';
export async function onRequestGet({ env, data }) {
  const q = (sql) => env.DB.prepare(sql).first();
  const [nuovi, daSpedire, richieste, iscritti, incasso] = await Promise.all([
    q("SELECT COUNT(*) n FROM ordini WHERE stato='ricevuto'"),
    q("SELECT COUNT(*) n FROM ordini WHERE stato IN ('ricevuto','in_lavorazione')"),
    q("SELECT COUNT(*) n FROM richieste WHERE stato='nuova'"),
    q('SELECT COUNT(*) n FROM iscritti'),
    q("SELECT COALESCE(SUM(importo_cent),0) n FROM ordini WHERE stato NOT IN ('annullato','rimborsato') AND creato_il >= date('now','start of month')"),
  ]);
  return json({ utente: data.user.email, ordiniNuovi: nuovi.n, daSpedire: daSpedire.n, richiesteNuove: richieste.n, iscritti: iscritti.n, incassoMeseCent: incasso.n });
}
