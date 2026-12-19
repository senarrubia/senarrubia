/* Funzioni comuni alle tre lingue. Le traduzioni non stanno qui:
   le pagine italiane usano la frase così com’è, quelle inglesi e tedesche
   leggono js/catalogo-en.js e js/catalogo-de.js, aggiunti da lingue.py costruisci.
   La tabella degli indirizzi è la stessa di lingue/config.json. */

window.PAGINE = {
  'index': { it: '/', en: '/en', de: '/de' },
  'alloggi': { it: '/alloggi', en: '/en/accommodation', de: '/de/unterkuenfte' },
  'casa-mobile-mirto': { it: '/casa-mobile-mirto', en: '/en/mobile-home-mirto', de: '/de/mobilheim-mirto' },
  'casa-mobile-giglio': { it: '/casa-mobile-giglio', en: '/en/mobile-home-giglio', de: '/de/mobilheim-giglio' },
  'casa-mobile-sunset-comfort': { it: '/casa-mobile-sunset-comfort', en: '/en/mobile-home-sunset-comfort', de: '/de/mobilheim-sunset-comfort' },
  'casa-mobile-sunset-comfort-plus': { it: '/casa-mobile-sunset-comfort-plus', en: '/en/mobile-home-sunset-comfort-plus', de: '/de/mobilheim-sunset-comfort-plus' },
  'casa-mobile-fenicottero': { it: '/casa-mobile-fenicottero', en: '/en/mobile-home-fenicottero', de: '/de/mobilheim-fenicottero' },
  'casa-mobile-fenicottero-plus': { it: '/casa-mobile-fenicottero-plus', en: '/en/mobile-home-fenicottero-plus', de: '/de/mobilheim-fenicottero-plus' },
  'tenda-lodge-oasi': { it: '/tenda-lodge-oasi', en: '/en/lodge-tent-oasi', de: '/de/lodge-zelt-oasi' },
  'tenda-lodge-safari': { it: '/tenda-lodge-safari', en: '/en/lodge-tent-safari', de: '/de/lodge-zelt-safari' },
  'piazzole': { it: '/piazzole', en: '/en/pitches', de: '/de/stellplaetze' },
  'servizi': { it: '/servizi', en: '/en/services', de: '/de/services' },
  'offerte': { it: '/offerte', en: '/en/offers', de: '/de/angebote' },
  'pet': { it: '/pet', en: '/en/pets', de: '/de/pets' },
  'info-utili': { it: '/info-utili', en: '/en/useful-info', de: '/de/nuetzliche-infos' },
  'mappa': { it: '/mappa', en: '/en/map', de: '/de/platzplan' },
  'faq': { it: '/faq', en: '/en/faq', de: '/de/faq' },
  'traghetti': { it: '/traghetti', en: '/en/ferry', de: '/de/faehren' },
  'lavora-con-noi': { it: '/lavora-con-noi', en: '/en/work-with-us', de: '/de/jobs' },
  'richiedi-preventivo': { it: '/richiedi-preventivo', en: '/en/request-a-quote', de: '/de/angebot-anfordern' },
};

function lingua() {
  return (document.documentElement.lang || 'it').slice(0, 2);
}

function t(s) {
  if (s == null || s === '') return s;
  const cat = window.CATALOGO && window.CATALOGO[lingua()];
  const v = cat && cat[s];
  return v || s;
}

function tN(n, uno, tanti) {
  return t(n === 1 ? uno : tanti).replace(/\{\{n\}\}/g, String(n));
}

function pagina(id) {
  const voce = window.PAGINE[id];
  if (!voce) return id;
  const path = voce[lingua()] || voce.it;
  const radice = document.documentElement.getAttribute('data-radice') || '';
  if (path === '/') return radice ? '../' : './';
  return radice + path.replace(/^\//, '');
}

function idPagina() {
  let path = location.pathname.replace(/\.html$/, '');
  if (path.length > 1 && path.endsWith('/')) path = path.slice(0, -1);
  const lang = lingua();
  let best = '', bestLen = -1;
  Object.keys(window.PAGINE).forEach(id => {
    let atteso = window.PAGINE[id][lang] || '/';
    if (atteso.length > 1 && atteso.endsWith('/')) atteso = atteso.slice(0, -1);
    const ok = atteso === '/'
      ? (path === '/' || path === '' || path.endsWith('/index'))
      : (path === atteso || path.endsWith(atteso));
    if (ok && atteso.length > bestLen) { best = id; bestLen = atteso.length; }
  });
  return best;
}

function notaDocumento(lingue) {
  const lang = lingua();
  if (!lingue || lingue.indexOf(lang) !== -1) return '';
  const frasi = {
    it: t('in italiano'),
    'it,en': t('in italiano e inglese'),
    'it,en,de,fr': t('in italiano, inglese, tedesco e francese'),
  };
  const frase = frasi[lingue.join(',')];
  return frase ? ' (' + frase + ')' : '';
}

window.FORMATO = {
  locale: function () {
    return { it: 'it-IT', en: 'en-GB', de: 'de-DE' }[lingua()] || 'it-IT';
  },
  data: function (d) {
    return d.toLocaleDateString(this.locale(), { day: 'numeric', month: 'long' });
  },
  dataCorta: function (d) {
    return d.toLocaleDateString(this.locale(), { day: 'numeric', month: 'short' });
  },
  numero: function (n) {
    return Number(n).toLocaleString(this.locale());
  },
  misura: function (n) {
    return Number(n).toLocaleString(this.locale(), { maximumFractionDigits: 1 });
  },
  meseCorto: function (indice) {
    const s = new Date(2027, indice, 1).toLocaleDateString(this.locale(), { month: 'short' }).replace(/\.$/, '');
    return s.charAt(0).toUpperCase() + s.slice(1);
  },
};
