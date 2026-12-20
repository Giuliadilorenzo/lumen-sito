// Tutte le API sotto /api/admin richiedono l'accesso verificato da Cloudflare Access.
import { verifyAccess } from '../../_lib/access.js';
import { json } from '../../_lib/util.js';
import { ensureSchema } from '../../_lib/schema.js';

export async function onRequest(ctx) {
  const user = await verifyAccess(ctx.request, ctx.env).catch(() => null);
  if (!user) return json({ ok: false, errore: 'non autorizzato' }, 401);
  ctx.data.user = user;
  if (!ctx.env.DB) return json({ ok: false, errore: 'database non collegato' }, 500);
  await ensureSchema(ctx.env);
  return ctx.next();
}
