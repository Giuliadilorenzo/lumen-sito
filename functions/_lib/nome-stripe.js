// L'account Stripe è in comune con lo shop Lumen. I pagamenti del sito Marketing mostrano «Giulia Di Lorenzo»
// in cima alla pagina di pagamento e DILORENZO nell'estratto conto, dopo il prefisso dell'account.
// Ricevute e testi legali di Stripe restano con il nome dell'account.
// Il suffisso sta in 10 caratteri: oltre, Stripe potrebbe tagliarlo.
const NOME = [['branding_settings[display_name]', 'Giulia Di Lorenzo'], ['payment_intent_data[statement_descriptor_suffix]', 'DILORENZO']];

// crea(f) invia la richiesta e restituisce { ok, dati }. Se Stripe rifiuta il nome si riprova senza: la vendita viene prima.
export async function conNome(f, crea) {
  const g = new URLSearchParams(f);
  for (const [k, v] of NOME) g.set(k, v);
  const r = await crea(g), e = r.dati?.error;
  if (r.ok || !/branding_settings|statement_descriptor/.test(`${e?.param || ''} ${e?.message || ''}`)) return r;
  console.error('Stripe: nome non accettato', e.param || e.code || '');
  return crea(f);
}
