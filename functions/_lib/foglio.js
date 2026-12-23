// Copia di sicurezza: ogni iscrizione diventa anche una riga di un foglio Google privato di Lumen,
// passando da un modulo Google che accetta solo invii (nessuno può leggere le risposte da qui).
const MODULO = 'https://docs.google.com/forms/d/e/1FAIpQLSf6v8XJvBLXeryZIxsqMJ7oP5AQ_A4Y_2zL6nXI6xL1GGKNkw/formResponse';
const CAMPI = { email: 'entry.1475885139', modulo: 'entry.781029938', pagina: 'entry.870538789', nota: 'entry.1143204744' };

// Una cella che inizia con = + - @ potrebbe essere letta come formula.
const cella = (v) => String(v || '').replace(/^[=+\-@\t\r]+/, '').slice(0, 300);

// Restituisce true solo se Google ha accettato la riga. Non lancia mai errori.
export async function copiaSuFoglio(dati, tentativi = 2) {
  const corpo = new URLSearchParams();
  for (const [k, campo] of Object.entries(CAMPI)) if (dati[k]) corpo.set(campo, cella(dati[k]));
  try {
    const r = await fetch(MODULO, { method: 'POST', body: corpo, signal: AbortSignal.timeout(6000) });
    if (r.ok && !String(r.url).includes('accounts.google.com')) return true;
    console.error('Lumen: il foglio dei contatti ha risposto', r.status);
  } catch (e) { console.error('Lumen: foglio dei contatti non raggiungibile', String(e && e.message)); }
  return tentativi > 1 ? copiaSuFoglio(dati, tentativi - 1) : false;
}
