import { json, clean, sameOrigin } from '../../_lib/util.js';
// Trattative di Lumen Studio: richieste di tipo «studio» con fase, valore, promemoria e note.
const FASI = ['nuovo', 'analisi', 'preventivo', 'cliente', 'perso'];
const COLONNE = "id, nome, email, dati, creato_il, COALESCE(fase, 'nuovo') AS fase, valore_cent, ricontatta_il, nota_interna";

export async function onRequestGet({ env, request }) {
  const id = new URL(request.url).searchParams.get('id');
  if (id) {
    const c = await env.DB.prepare(`SELECT ${COLONNE} FROM richieste WHERE tipo = 'studio' AND id = ?`).bind(Number(id) || 0).first();
    return c ? json({ contatto: c }) : json({ ok: false, errore: 'Contatto non trovato' }, 404);
  }
  const { results } = await env.DB.prepare(`SELECT ${COLONNE} FROM richieste WHERE tipo = 'studio' ORDER BY creato_il DESC LIMIT 1000`).all();
  return json({ contatti: results });
}

export async function onRequestPatch({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await request.json().catch(() => ({}));
  const data = clean(b.ricontatta_il, 10), valore = b.valore_cent;
  if (!FASI.includes(b.fase)) return json({ ok: false, errore: 'Fase non valida' }, 400);
  if (data && !/^\d{4}-\d{2}-\d{2}$/.test(data)) return json({ ok: false, errore: 'Data non valida' }, 400);
  if (valore !== null && !(Number.isInteger(valore) && valore >= 0)) return json({ ok: false, errore: 'Valore non valido' }, 400);
  const r = await env.DB.prepare("UPDATE richieste SET fase = ?, valore_cent = ?, ricontatta_il = ?, nota_interna = ? WHERE id = ? AND tipo = 'studio'")
    .bind(b.fase, valore, data || null, clean(b.nota_interna, 5000) || null, Number(b.id) || 0).run();
  return r.meta.changes ? json({ ok: true }) : json({ ok: false, errore: 'Contatto non trovato' }, 404);
}
