// Prodotti del negozio: elenco, creazione, modifica, eliminazione.
import { json, clean, sameOrigin } from '../../_lib/util.js';
import { ambitoDi, soloAmbito } from '../../_lib/ambito.js';

const STATI = ['attivo', 'in_arrivo', 'nascosto'];
const CAMPI = 'p.*, (SELECT COUNT(*) FROM ordini o WHERE o.prodotto_id = p.id OR o.note LIKE \'%× \' || p.nome || \'%\') AS venduti_ordini';

function slug(s) {
  return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60);
}
const cent = (v) => { if (v === '' || v == null) return null; const n = Math.round(Number(v)); return Number.isFinite(n) && n >= 0 ? n : null; };
const intero = (v) => { if (v === '' || v == null) return null; const n = parseInt(v, 10); return Number.isFinite(n) ? Math.max(0, n) : null; };
const urlFoto = (v) => { const s = clean(v, 300); return /^\/(media|assets)\/[\w\-./]+$/.test(s) ? s : ''; };
function galleria(v) {
  const a = Array.isArray(v) ? v : [];
  return JSON.stringify(a.map(urlFoto).filter(Boolean).slice(0, 12));
}

function valori(b) {
  return {
    nome: clean(b.nome, 120),
    linea: slug(b.linea) || 'altro',
    sottotitolo: clean(b.sottotitolo, 200),
    descrizione: clean(b.descrizione, 300),
    testo: clean(b.testo, 8000),
    prezzo_cent: cent(b.prezzo_cent),
    prezzo_barrato_cent: cent(b.prezzo_barrato_cent),
    scorte: intero(b.scorte),
    stato: STATI.includes(b.stato) ? b.stato : 'nascosto',
    foto: urlFoto(b.foto),
    galleria: galleria(b.galleria),
    ordine: intero(b.ordine) || 0,
    sku: clean(b.sku, 60),
    stripe_link: clean(b.stripe_link, 300),
    stripe_link_id: clean(b.stripe_link_id, 100),
  };
}

export async function onRequestGet({ env, request }) {
  const id = new URL(request.url).searchParams.get('id');
  if (id) {
    const p = await env.DB.prepare(`SELECT ${CAMPI} FROM prodotti p WHERE p.id = ?`).bind(id).first();
    return p ? json({ prodotto: p }) : json({ ok: false }, 404);
  }
  const { results } = await env.DB.prepare(`SELECT ${CAMPI} FROM prodotti p WHERE ${soloAmbito(ambitoDi(request), 'p.id')} ORDER BY p.ordine, p.creato_il`).all();
  return json({ prodotti: results });
}

export async function onRequestPost({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const v = valori(await request.json());
  if (!v.nome) return json({ ok: false, errore: 'Manca il nome del prodotto.' }, 400);
  if (v.prezzo_cent == null) return json({ ok: false, errore: 'Manca il prezzo.' }, 400);
  let id = slug(v.nome) || 'prodotto', n = 1;
  while (await env.DB.prepare('SELECT 1 FROM prodotti WHERE id = ?').bind(id).first()) id = `${slug(v.nome)}-${++n}`;
  await env.DB.prepare(`INSERT INTO prodotti (id, nome, linea, sottotitolo, descrizione, testo, prezzo_cent, prezzo_barrato_cent, scorte, stato, foto, galleria, ordine, sku, stripe_link, stripe_link_id, aggiornato_il)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))`)
    .bind(id, v.nome, v.linea, v.sottotitolo, v.descrizione, v.testo, v.prezzo_cent, v.prezzo_barrato_cent, v.scorte, v.stato, v.foto, v.galleria, v.ordine, v.sku, v.stripe_link, v.stripe_link_id).run();
  return json({ ok: true, id });
}

export async function onRequestPatch({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await request.json();
  const id = clean(b.id, 100);
  const prima = await env.DB.prepare('SELECT * FROM prodotti WHERE id = ?').bind(id).first();
  if (!prima) return json({ ok: false }, 404);
  // Modifica rapida dalla lista (solo alcuni campi) o completa dalla scheda.
  const v = valori(Object.assign({}, prima, { galleria: safeJSON(prima.galleria) }, b));
  if (!v.nome || v.prezzo_cent == null) return json({ ok: false, errore: 'Nome e prezzo sono obbligatori.' }, 400);
  await env.DB.prepare(`UPDATE prodotti SET nome = ?, linea = ?, sottotitolo = ?, descrizione = ?, testo = ?, prezzo_cent = ?, prezzo_barrato_cent = ?, scorte = ?, stato = ?,
      foto = ?, galleria = ?, ordine = ?, sku = ?, stripe_link = ?, stripe_link_id = ?, aggiornato_il = datetime('now') WHERE id = ?`)
    .bind(v.nome, v.linea, v.sottotitolo, v.descrizione, v.testo, v.prezzo_cent, v.prezzo_barrato_cent, v.scorte, v.stato, v.foto, v.galleria, v.ordine, v.sku, v.stripe_link, v.stripe_link_id, id).run();
  return json({ ok: true, id });
}

export async function onRequestDelete({ env, request }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const id = clean(new URL(request.url).searchParams.get('id'), 100);
  const p = await env.DB.prepare('SELECT pagina FROM prodotti WHERE id = ?').bind(id).first();
  if (!p) return json({ ok: false }, 404);
  if (p.pagina) return json({ ok: false, errore: 'Questo prodotto ha una pagina dedicata nel sito: mettilo su «Nascosto» invece di eliminarlo.' }, 400);
  const usato = await env.DB.prepare('SELECT 1 FROM ordini WHERE prodotto_id = ? LIMIT 1').bind(id).first();
  if (usato) return json({ ok: false, errore: 'Ci sono ordini con questo prodotto: mettilo su «Nascosto» invece di eliminarlo.' }, 400);
  await env.DB.prepare('DELETE FROM prodotti WHERE id = ?').bind(id).run();
  return json({ ok: true });
}

function safeJSON(s) { try { return JSON.parse(s || '[]'); } catch { return []; } }
