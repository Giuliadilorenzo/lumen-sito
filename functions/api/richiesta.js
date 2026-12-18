import { json, readBody, clean, isEmail, sameOrigin, brevoEmail, esc } from '../_lib/util.js';

const TIPI = ['matrimonio', 'collab', 'pubblica', 'autori'];

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false }, 403);
  const b = await readBody(request);
  if (b.website) return json({ ok: true }); // trappola anti-spam
  const tipo = clean(b.tipo, 20);
  if (!TIPI.includes(tipo)) return json({ ok: false }, 400);
  const email = clean(b.email, 200).toLowerCase();
  if (!isEmail(email)) return json({ ok: false, errore: 'email non valida' }, 400);
  const nome = clean(b.nome || b.nomi, 200);
  const dati = {};
  for (const [k, v] of Object.entries(b)) if (!['tipo', 'privacy', 'website'].includes(k)) dati[k] = clean(String(v), 3000);
  if (!env.DB) return json({ ok: false, errore: 'database non collegato' }, 500);
  await env.DB.prepare('INSERT INTO richieste (tipo, nome, email, dati) VALUES (?, ?, ?, ?)').bind(tipo, nome, email, JSON.stringify(dati)).run();
  // avviso alla proprietaria (se configurato)
  if (env.NOTIFICHE_EMAIL) {
    const righe = Object.entries(dati).map(([k, v]) => `<p><b>${esc(k)}</b>: ${esc(v)}</p>`).join('');
    await brevoEmail(env, { to: env.NOTIFICHE_EMAIL, subject: `Nuova richiesta ${tipo} da ${nome || email}`, html: righe }).catch(() => {});
  }
  return json({ ok: true });
}
