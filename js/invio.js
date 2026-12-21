/* Invio dei moduli «Richiedi un preventivo» e «Lavora con noi» alla funzione
   api/modulo.mjs, che li spedisce via email. Restituisce true se è partito tutto. */
window.inviaModulo = async function (form, dati) {
  const bottone = form.querySelector('button[type="submit"]');
  const trappola = form.querySelector('[name="lascia_vuoto"]');
  dati.append('lingua', lingua());
  dati.append('tempo', String(Math.round(performance.now())));
  dati.append('lascia_vuoto', trappola ? trappola.value : '');
  bottone.disabled = true;
  form.setAttribute('aria-busy', 'true');
  try {
    const r = await fetch('/api/modulo', { method: 'POST', body: dati });
    const esito = await r.json().catch(() => ({}));
    return r.ok && esito.ok === true;
  } catch (e) {
    return false;
  } finally {
    bottone.disabled = false;
    form.removeAttribute('aria-busy');
  }
};

// Dopo l'invio il modulo resta visibile ma non si può più modificare né rispedire.
window.chiudiModulo = function (form) {
  form.querySelectorAll('input, select, textarea, button').forEach(el => { el.disabled = true; });
};
