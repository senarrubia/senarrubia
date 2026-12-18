/* Tag delle foto WebP. Legge window.FOTO_WEB (js/foto-web.js, caricato prima).
   Le foto grandi non passano di qui: nel HTML hanno solo src, il file più grande.
   fotoSizes usa solo soglie (max-width: …px) e valori in px o vw.
   Niente max(), min(), calc() né vh: Chrome le ignora e scarica il file più grande.
   Dove object-fit: cover ritaglia e allarga la foto, il valore è la larghezza
   del riquadro più il 20%. Le card della home, sul computer, partono scalate a 1,2.
   lazy e fetchpriority sono indipendenti. fetchpriority si passa solo per la foto
   grande del mosaico e per le aperture. Nella home tutte le foto restano lazy,
   senza priorità: in apertura si vede il video. Le foto piccole del mosaico
   sono visibili e quindi senza lazy, ma senza priorità.
   fotoPercorso(nome, true) è il file più grande, per la lightbox. */
function radiceFoto() {
  return document.documentElement.getAttribute('data-radice') || '';
}
window.fotoPercorso = function (nome, massima) {
  const voce = window.FOTO_WEB && window.FOTO_WEB[nome];
  if (!voce) throw new Error('foto assente dal manifest: ' + nome);
  const versioni = voce.versioni;
  const scelta = massima ? versioni[versioni.length - 1] : (versioni.filter(v => v.w <= 1600).pop() || versioni[0]);
  return radiceFoto() + voce.base + '/' + scelta.file;
};
window.fotoSizes = function (nome, tipo) {
  const voce = window.FOTO_WEB && window.FOTO_WEB[nome];
  if (!voce) throw new Error('foto assente dal manifest: ' + nome);
  const sizes = {
    card: '(max-width: 487px) 160vw, (max-width: 899px) 720px, 1100px',
    'card-altre': '(max-width: 500px) 146vw, (max-width: 900px) 780px, 470px',
    'card-filtro': '(max-width: 860px) 100vw, (max-width: 1200px) 50vw, 460px',
    miniatura: '92px',
  };
  if (!sizes[tipo]) throw new Error('riquadro sconosciuto: ' + tipo);
  return sizes[tipo];
};
window.fotoWeb = function (nome, alt, sizes, opzioni) {
  const o = opzioni || {};
  const voce = window.FOTO_WEB && window.FOTO_WEB[nome];
  if (!voce) throw new Error('foto assente dal manifest: ' + nome);
  const esc = t => String(t).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  const att = [];
  if (o.srcset === false) {
    att.push(`src="${esc(window.fotoPercorso(nome, true))}"`);
  } else {
    const srcset = voce.versioni.map(v => `${radiceFoto()}${voce.base}/${v.file} ${v.w}w`).join(', ');
    att.push(
      `src="${esc(window.fotoPercorso(nome))}"`,
      `srcset="${esc(srcset)}"`,
      `sizes="${esc(sizes)}"`,
    );
  }
  att.push(`width="${voce.w}"`, `height="${voce.h}"`, `alt="${esc(alt)}"`);
  if (o.fetchpriority) att.push(`fetchpriority="${esc(o.fetchpriority)}"`);
  if (o.lazy !== false) att.push('loading="lazy"');
  att.push('decoding="async"');
  if (o.classe) att.push(`class="${esc(o.classe)}"`);
  if (o.stile) att.push(`style="${esc(o.stile)}"`);
  if (o.attributi) att.push(String(o.attributi).trim());
  return '<img ' + att.join(' ') + '>';
};
