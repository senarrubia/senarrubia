/* S'Ena Arrubia — bozza V2: blocchi ripetuti in più pagine, riempiti da dati.js.
   #compreso → compreso / non compreso · #condizioni → condizioni di prenotazione · #documenti → PDF da scaricare */

(function () {
  const radice = document.documentElement.getAttribute('data-radice') || '';
  const ic = window.ic;
  const icona = k => k.startsWith('img:') ? `<img src="${radice}assets/icone/${k.slice(4)}.svg" alt="">` : ic(k);
  const voce = ([k, t, s]) => `<li>${icona(k)}<span>${t}${s ? `<small>${s}</small>` : ''}</span></li>`;

  const inTariffa = (window.ALLOGGI || []).find(s => s.pagina === idPagina())?.inTariffa || [];
  const $c = document.getElementById('compreso');
  if ($c) $c.innerHTML = `
    <div class="compreso__col compreso__col--si appare"><h3><span class="compreso__segno">${ic('spunta')}</span>${t('Compreso nella tariffa')}</h3><ul>${COMPRESO.concat(inTariffa).map(voce).join('')}</ul></div>
    <div class="compreso__col compreso__col--no appare"><h3><span class="compreso__segno">${ic('no')}</span>${t('Non compreso')}</h3><ul>${ESCLUSO.map(voce).join('')}</ul></div>`;

  const $k = document.getElementById('condizioni');
  if ($k) $k.innerHTML = CONDIZIONI.map(([t, d]) => `<div><dt>${t}</dt><dd>${d}</dd></div>`).join('');

  const hrefDoc = d => {
    if (!d.url) return '';
    if (typeof d.url === 'string') return d.url;
    const lang = (document.documentElement.lang || 'it').slice(0, 2);
    const file = d.url[lang] || d.url.it || '';
    return file ? radice + file : '';
  };
  document.querySelectorAll('[data-documenti], #documenti').forEach($d => {
    const solo = ($d.dataset.documenti || '').split(',').filter(Boolean);
    $d.innerHTML = DOCUMENTI.filter(d => !solo.length || solo.includes(d.id)).map(d => {
      const url = hrefDoc(d);
      const nome = d.nome + notaDocumento(d.lingue || []);
      return url
        ? `<li><a href="${url}" target="_blank" rel="noopener"><span class="doc__ico">PDF</span><span><strong>${nome}</strong><small>${d.peso}</small></span>${ic('freccia')}</a></li>`
        : `<li><span class="doc" title="${t('Documento da avere dalla struttura')}"><span class="doc__ico">PDF</span><span><strong>${nome}</strong><small>${t('Da caricare')}</small></span></span></li>`;
    }).join('');
  });

  // le animazioni .appare sono già registrate da sito.js: se i blocchi arrivano dopo, si rinfresca
  if (window.ScrollTrigger && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    ScrollTrigger.batch(document.querySelectorAll('#compreso .appare'), { start: 'top 88%', onEnter: b => gsap.to(b, { opacity: 1, y: 0, duration: 1, stagger: .09, ease: 'power3.out' }) });
    ScrollTrigger.refresh();
  } else document.querySelectorAll('#compreso .appare').forEach(el => { el.style.opacity = 1; el.style.transform = 'none'; });
})();
