/* Mappa interattiva sopra la mappa A3 ufficiale (img/mappa.jpg, 5072 x 2837, dicembre 2026).
   Coordinate in % della mappa ritagliata: se cambia la mappa si correggono solo qui.
   montaMappa(el, { punti: true, zona: 100, quandoZona: n => {}, aree: MAPPA.piazzole })
   aree: zone diverse da quelle standard; la zona scelta resta chiara e il resto della mappa si scurisce. */

window.MAPPA = {
  zone: [
    { n: 100, x: 72.5, y: 60.8, w: 23.5, h: 28.7 },
    { n: 200, x: 59, y: 65.7, w: 23.1, h: 22 },
    { n: 300, x: 38.4, y: 62.7, w: 17.4, h: 27.9 },
    { n: 400, x: 61.3, y: 43, w: 27.4, h: 14.7 },
  ],
  // solo le aree con le piazzole (piazzole.html)
  piazzole: [
    { n: 100, x: 67, y: 55.8, w: 15.1, h: 16.6 },
    { n: 300, x: 41.4, y: 57.6, w: 16.3, h: 18.7 },
    { n: 400, x: 60.6, y: 41.3, w: 24.8, h: 13.8 },
  ],
  // [id, nome, icona del DS, gruppo, [[x, y], …]]. 'sotto' = goccia e nome sotto il punto, quando sopra coprirebbero un altro punto
  servizi: [
    ['reception', t('Reception'), 'reception', 'servizi', [[87.4, 76.4]]],
    ['bar', t('Bar ristorante-pizzeria'), 'bar', 'servizi', [[77.9, 78]]],
    ['barpiscina', t('Chiosco bar in piscina'), 'aperitivo', 'servizi', [[36, 30.5]]],
    ['shop', t('Corner shop'), 'corner-shop', 'servizi', [[71.9, 78.9]]],
    ['docce', t('Docce'), 'doccia', 'servizi', [[73.6, 71.9], [24.6, 45]]],
    ['servizi', t('Servizi igienici e lavatoi per stoviglie'), 'wc', 'servizi', [[75.7, 71.6], [55.4, 51.8]]],
    ['lavanderia', t('Lavanderia e stenditoio'), 'lavanderia', 'servizi', [[49.7, 59.8]]],
    ['acqua', t('Acqua potabile'), 'acqua-potabile', 'servizi', [[81.9, 73.4]]],
    ['wifi', t('Wi-Fi'), 'wifi', 'servizi', [[80.4, 77.9], [31.2, 36.4]]],
    ['piscina', t('Piscina'), 'piscina', 'svago', [[34.9, 37.4]]],
    ['giochi', t('Area giochi bambini'), 'parco-giochi', 'svago', [[44.8, 43.3]]],
    ['campi', t('Campi sportivi'), 'beach-tennis-volley', 'svago', [[40.1, 43, 'sotto'], [40.6, 33.9]]],
    ['spettacoli', t('Animazione'), 'area-spettacoli', 'svago', [[32.9, 30.5]]],
    ['bird', t('Bird watching'), 'bird-watching', 'svago', [[93.2, 83.5]]],
    ['dogarea', t('Dog Area'), 'area-cani', 'pet', [[50.5, 50.9]]],
    ['dogdoccia', t('Doccia cani'), 'doccia-cani', 'pet', [[52.5, 50.9], [22.2, 44.6]]],
    ['dogbeach', t('Spiaggia per cani'), 'spiaggia-cani', 'pet', [[16.8, 33.7]]],
    ['parcheggio', t('Parcheggio'), 'parcheggio', 'pratico', [[51.5, 32.5], [88.3, 86.6]]],
    ['camperservice', t('Camper service e WC chimico'), 'camper-service', 'pratico', [[77.7, 50.5]]],
    ['ecologica', t('Isola ecologica'), 'isola-ecologica', 'pratico', [[78.8, 43.9]]],
    ['barbecue', t('Barbecue'), 'barbecue', 'pratico', [[44.9, 51.6], [45.5, 70.2, 'sotto'], [59.5, 49.6], [71.8, 66.9]]],
  ],
  gruppi: { servizi: t('Servizi'), svago: t('Piscina, sport e natura'), pet: t('Pet'), pratico: t('Pratico') },
};

window.montaMappa = function (el, o = {}) {
  if (!o.sizes) throw new Error('montaMappa: sizes mancante');
  const M = window.MAPPA, zone = o.aree || M.zone, idMaschera = 'velo-' + (window.__veli = (window.__veli || 0) + 1);
  const goccia = '<svg viewBox="0 0 46 58" aria-hidden="true"><path d="M23 56C23 56 43 35 43 22A20 20 0 1 0 3 22C3 35 23 56 23 56Z" fill="var(--se-cotto)" stroke="#fff" stroke-width="3"/><circle cx="23" cy="22" r="8" fill="#fff"/></svg>';
  const foto = window.fotoWeb('mappa', t("Mappa del campeggio S'Ena Arrubia: la spiaggia a ovest, lo stagno a est, le quattro zone al centro"), o.sizes, {
    lazy: o.lazy !== false,
    fetchpriority: o.fetchpriority || '',
  });
  el.innerHTML = `<div class="mappa-int__scorri"><div class="mappa-int__tela">
    ${foto}
    <svg class="velo" aria-hidden="true"></svg>
    ${zone.map(z => `<button type="button" class="zona-area" data-zona="${z.n}" style="left:${z.x}%;top:${z.y}%;width:${z.w}%;height:${z.h}%" aria-label="${t('Zona {{n}}').replace('{{n}}', z.n)}"></button>`).join('')}
    ${o.punti ? M.servizi.flatMap(([id, nome, , , pos]) => pos.map(([x, y, lato]) => `<button type="button" class="punto${lato ? ' punto--sotto' : ''}${x < 20 ? ' punto--sx' : x > 84 ? ' punto--dx' : ''}" data-punto="${id}" style="left:${x}%;top:${y}%" tabindex="-1" aria-label="${nome}">${goccia}<span>${nome}</span></button>`)).join('') : ''}
  </div></div>`;
  // scurisce la mappa e lascia chiare solo le forme passate
  const $velo = el.querySelector('.velo');
  const scurisci = forme => {
    $velo.innerHTML = forme ? `<mask id="${idMaschera}"><rect width="100%" height="100%" fill="#fff"/>${forme}</mask><rect width="100%" height="100%" fill="#280e0a" opacity=".5" mask="url(#${idMaschera})"/>` : '';
  };
  const api = {
    zona(n) {
      el.querySelectorAll('.zona-area').forEach(b => b.classList.toggle('is-attiva', +b.dataset.zona === +n));
      if (o.aree) { const z = zone.find(z => z.n === +n); scurisci(z && `<ellipse cx="${z.x}%" cy="${z.y}%" rx="${z.w / 2}%" ry="${z.h / 2}%"/>`); }
      o.quandoZona?.(+n);
    },
    mostra(id) {
      el.querySelectorAll('.punto').forEach(p => { const on = p.dataset.punto === id; p.classList.toggle('is-visibile', on); p.tabIndex = on ? 0 : -1; });
      const s = M.servizi.find(s => s[0] === id);
      scurisci(s && s[4].map(([x, y]) => `<circle cx="${x}%" cy="${y}%" r="27"/>`).join(''));
      // su telefono la mappa scorre di lato: porta in vista il primo punto
      const p = el.querySelector(`.punto[data-punto="${id}"]`), sc = el.querySelector('.mappa-int__scorri');
      if (p && sc.scrollWidth > sc.clientWidth) sc.scrollTo({ left: p.offsetLeft - sc.clientWidth / 2, behavior: 'smooth' });
    },
  };
  el.querySelectorAll('.zona-area').forEach(b => b.addEventListener('click', () => api.zona(b.dataset.zona)));
  if (o.zona) api.zona(o.zona);
  // su telefono parte centrata sul campeggio, non sul mare
  const sc = el.querySelector('.mappa-int__scorri');
  requestAnimationFrame(() => { if (sc.scrollWidth > sc.clientWidth) sc.scrollLeft = sc.scrollWidth * .42 - sc.clientWidth / 2; });
  return api;
};
