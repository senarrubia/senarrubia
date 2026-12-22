/* S'Ena Arrubia — comportamento comune a tutte le pagine.
   Movimento: GSAP + ScrollTrigger + SplitText (come La Sala Plaza) e Lenis per lo scorrimento morbido.
   Tutto rispetta prefers-reduced-motion: se l'utente lo chiede, niente animazioni. */

(function () {
  const R = document.documentElement;
  R.classList.add('js');
  const FERMO = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const radice = R.getAttribute('data-radice') || '';
  const IC = radice + 'assets/icone/sistemazione.svg#';
  window.ic = (n, c = 'ic') => `<svg class="${c}" aria-hidden="true"><use href="${IC}${n}"/></svg>`;

  /* ------------------------------------------------ testata e piede comuni */
  // V2: Piazzole, Mappa e Info utili diventano voci di primo livello (richiesta del cliente).
  const VOCI = [
    [t('Alloggi'), 'alloggi'], [t('Piazzole'), 'piazzole'], [t('Mappa'), 'mappa'],
    [t('Servizi'), 'servizi'], [t('Pet'), 'pet'], [t('Offerte'), 'offerte'], [t('Info utili'), 'info-utili'],
    [t('Dove siamo'), 'index', '#dove'],
  ];
  const hrefVoce = ([, id, hash]) => pagina(id) + (hash || '');
  const attiva = ([, id, hash]) => {
    if (hash) return '';
    const qui = idPagina();
    const scheda = (qui.startsWith('casa-mobile') || qui.startsWith('tenda-lodge')) && id === 'alloggi';
    return (scheda || id === qui) ? ' aria-current="page"' : '';
  };

  const testata = document.querySelector('[data-testata]');
  if (testata) {
    const iconaWa = `<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.435 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413z"/></svg>`;
    testata.outerHTML = `
    <header class="testata" id="testata">
      <a class="testata__logo" href="${pagina('index')}" aria-label="${t("S'Ena Arrubia Camping Village, home")}">
        <img class="logo-bianco" src="${radice}assets/brand/logo-bianco.svg" alt="">
        <img class="logo-colore" src="${radice}assets/brand/logo-ufficiale.svg" alt="">
      </a>
      <nav class="testata__nav" aria-label="${t('Principale')}">${VOCI.map(v => `<a href="${hrefVoce(v)}"${attiva(v)}>${v[0]}</a>`).join('')}</nav>
      <div class="testata__azioni">
        <div class="lingua">
          <button class="testata__lingua" type="button" aria-expanded="false" aria-haspopup="true" aria-controls="menu-lingua" aria-label="${t('Lingua')}: ${({ it: 'Italiano', en: 'English', de: 'Deutsch' })[(R.lang || 'it').slice(0, 2)] || 'Italiano'}">
            <span class="lingua__sigla">${({ it: 'IT', en: 'EN', de: 'DE' })[(R.lang || 'it').slice(0, 2)] || 'IT'}</span>
            <svg class="lingua__freccia" viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5 6 6.5 11 1.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
          </button>
          <div class="lingua__menu" id="menu-lingua" hidden></div>
        </div>
        <a class="testata__wa" href="https://wa.me/393456191288" target="_blank" rel="noopener" aria-label="WhatsApp">${iconaWa}</a>
        <a class="btn btn--pieno btn--prenota-testata" href="${MOTORE.link()}" target="_blank" rel="noopener">${t('Prenota')}</a>
        <button class="testata__menu" type="button" aria-label="${t('Apri il menu')}" aria-expanded="false"><span></span><span></span></button>
      </div>
    </header>
    <div class="menu-mobile" id="menu-mobile" aria-hidden="true">
      <nav aria-label="${t('Menu')}">${VOCI.map(v => `<a href="${hrefVoce(v)}">${v[0]}</a>`).join('')}</nav>
      <div class="menu-mobile__contatti">
        <a href="tel:+390783809011">+39 0783 809011</a>
        <a href="mailto:booking@senarrubia.com">booking@senarrubia.com</a>
        <a class="menu-mobile__wa" href="https://wa.me/393456191288" target="_blank" rel="noopener">${iconaWa}${t('Contattaci su WhatsApp')}</a>
        <a class="btn btn--bianco" href="${MOTORE.link()}" target="_blank" rel="noopener" style="justify-self:start;margin-top:12px">${t('Prenota')}</a>
      </div>
    </div>`;
  }

  const informativa = window.INFORMATIVA[lingua()] || window.INFORMATIVA.it;
  document.querySelectorAll('a[data-informativa]').forEach(a => {
    a.href = informativa;
    a.target = '_blank';
    a.rel = 'noopener';
  });

  const piede = document.querySelector('[data-piede]');
  if (piede) {
    piede.outerHTML = `
    <footer class="piede">
      <span class="se-archi se-archi--ad" aria-hidden="true"></span>
      <div class="contenitore">
        <div class="piede__grande">
          <p>${t('Ti aspettiamo per creare ricordi indimenticabili.')}</p>
          <a class="btn btn--bianco" href="https://wa.me/393456191288" target="_blank" rel="noopener">${t('Contattaci su WhatsApp')} ${ic('freccia')}</a>
        </div>
        <div class="piede__colonne">
          <div>
            <img class="piede__logo" src="${radice}assets/brand/logo-bianco.svg" alt="S'Ena Arrubia Camping Village">
            <p>${t('Strada 29 Ovest, 09092 Arborea (OR)')}</p>
          </div>
          <div><h3>${t('Il campeggio')}</h3><ul>${VOCI.slice(0, 5).map(v => `<li><a href="${hrefVoce(v)}">${v[0]}</a></li>`).join('')}</ul></div>
          <div><h3>${t('Utile')}</h3><ul><li><a href="${pagina('offerte')}">${t('Offerte')}</a></li><li><a href="${pagina('info-utili')}">${t('Regolamenti e info')}</a></li><li><a href="${pagina('faq')}">${t('Domande frequenti')}</a></li><li><a href="${pagina('traghetti')}">${t('Traghetti')}</a></li><li><a href="${radice + "assets/documenti/brochure-senarrubia" + ({ it: "", en: "-en", de: "-de" })[lingua()] + ".pdf"}" target="_blank" rel="noopener">${t('Brochure')}</a></li><li><a href="${pagina('richiedi-preventivo')}">${t('Richiedi preventivo')}</a></li><li><a href="${pagina('lavora-con-noi')}">${t('Lavora con noi')}</a></li></ul></div>
          <div><h3>${t('Contatti')}</h3><ul><li><a href="tel:+390783809011">+39 0783 809011</a></li><li><a href="https://wa.me/393456191288">WhatsApp +39 345 6191288</a></li><li><a href="mailto:booking@senarrubia.com">booking@senarrubia.com</a></li><li><a href="https://www.instagram.com/campingsenarrubia/">Instagram</a></li></ul></div>
        </div>
        <div class="piede__fondo">
          <span>© S'Ena Arrubia Camping · P.IVA 01173130954</span>
          <span><a href="${informativa}" target="_blank" rel="noopener">${t('Privacy')}</a> · <a href="${informativa}/cookie-policy" target="_blank" rel="noopener">${t('Cookie')}</a> · <a href="#" data-preferenze-cookie>${t('Impostazioni cookie')}</a> · Credits:&nbsp;<a href="https://digitaldrop.eu" target="_blank" rel="noopener">Drop&nbsp;srl</a></span>
        </div>
      </div>
    </footer>`;
    // Riapre il pannello di iubenda per cambiare le scelte sui cookie (banner caricato da js/consenso.js)
    document.querySelector('[data-preferenze-cookie]').addEventListener('click', e => {
      e.preventDefault();
      if (window._iub && _iub.cs && _iub.cs.api) _iub.cs.api.openPreferences();
    });
  }

  /* ------------------------------------------------------- scorrimento */
  let lenis = null;
  if (!FERMO && window.Lenis) {
    lenis = new Lenis({
      duration: 1.15,
      smoothWheel: true,
      // Banner e pannello dei cookie di iubenda scorrono da soli: Lenis non deve intercettarne la rotellina
      prevent: n => n.id === 'iubenda-cs-banner' || n.id === 'iubenda-iframe',
    });
    window.lenis = lenis;
    if (window.gsap && window.ScrollTrigger) {
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add(t => lenis.raf(t * 1000));
      gsap.ticker.lagSmoothing(0);
    } else {
      const raf = t => { lenis.raf(t); requestAnimationFrame(raf); };
      requestAnimationFrame(raf);
    }
  }

  /* --------------------------------------- testata: solida e a scomparsa */
  const T = document.getElementById('testata');
  const pagChiara = document.body.classList.contains('pagina-chiara');
  let ultimo = 0;
  const suScroll = () => {
    const y = scrollY;
    if (!pagChiara) T.classList.toggle('is-solida', y > innerHeight * .6);
    T.classList.toggle('is-nascosta', y > 400 && y > ultimo && !R.classList.contains('menu-aperto'));
    ultimo = y;
  };
  addEventListener('scroll', suScroll, { passive: true }); suScroll();

  const nomiLingua = { it: 'Italiano', en: 'English', de: 'Deutsch' };
  const lang = (R.lang || 'it').slice(0, 2);
  const btnLingua = T.querySelector('.testata__lingua');
  const menuLingua = document.getElementById('menu-lingua');
  if (btnLingua && menuLingua) {
    const inCartella = /\/(en|de)(?:\/|$)/.test(location.pathname);
    const relativo = assoluto => {
      const u = new URL(assoluto, location.origin);
      const href = u.pathname === '/'
        ? (inCartella ? '../' : './')
        : (inCartella ? '../' : '') + u.pathname.replace(/^\//, '');
      return href + u.search + u.hash;
    };
    menuLingua.innerHTML = [...document.querySelectorAll('link[rel="alternate"][hreflang]')]
      .filter(l => nomiLingua[l.hreflang])
      .map(l => `<a href="${relativo(l.href)}" hreflang="${l.hreflang}" lang="${l.hreflang}"${l.hreflang === lang ? ' aria-current="true"' : ''}>${nomiLingua[l.hreflang]}</a>`)
      .join('');
    const chiudiLingua = () => { menuLingua.hidden = true; btnLingua.setAttribute('aria-expanded', 'false'); };
    btnLingua.addEventListener('click', e => {
      e.stopPropagation();
      const apri = menuLingua.hidden;
      menuLingua.hidden = !apri;
      btnLingua.setAttribute('aria-expanded', apri ? 'true' : 'false');
    });
    document.addEventListener('click', e => { if (!e.target.closest('.lingua')) chiudiLingua(); });
    document.addEventListener('keydown', e => {
      if (e.key !== 'Escape' || menuLingua.hidden) return;
      e.stopPropagation();
      chiudiLingua();
      btnLingua.focus();
    }, true);
  }

  const bm = T.querySelector('.testata__menu');
  const mm = document.getElementById('menu-mobile');
  bm.addEventListener('click', () => {
    const aperto = R.classList.toggle('menu-aperto');
    bm.setAttribute('aria-expanded', aperto); bm.setAttribute('aria-label', aperto ? t('Chiudi il menu') : t('Apri il menu'));
    mm.setAttribute('aria-hidden', !aperto);
    aperto ? lenis?.stop() : lenis?.start();
    if (aperto && window.gsap && !FERMO) gsap.from(mm.querySelectorAll('nav a'), { yPercent: 100, opacity: 0, stagger: .05, duration: .8, ease: 'power3.out', delay: .2 });
  });
  addEventListener('keydown', e => { if (e.key === 'Escape' && R.classList.contains('menu-aperto')) bm.click(); });

  /* ------------------------------------------ prenotazione (motore MyGuestCare)
     Ogni [data-prenota] ha date, adulti, bambini ed età. Al submit apre il motore.
     data-prenota="mirto" (id di ALLOGGI) apre il motore con quell'alloggio per primo. */
  const iso = d => d.toISOString().slice(0, 10);
  const opzioni = (a, b, sel) => Array.from({ length: b - a + 1 }, (_, i) => a + i).map(n => `<option value="${n}"${n === sel ? ' selected' : ''}>${n}</option>`).join('');
  window.montaPrenota = function (f) {
    const $a = f.querySelector('[data-arrivo]'), $p = f.querySelector('[data-partenza]');
    const $err = f.querySelector('[data-errore]'), $eta = f.querySelector('[data-eta]'), $rias = f.querySelector('[data-riassunto]');
    const st = { adulti: 2, bambini: 0 };
    const max = { adulti: 8, bambini: 6 };
    const oggi = new Date(); $a.min = iso(oggi);
    $a.addEventListener('change', () => {
      if (!$a.value) return;
      const n = new Date($a.value); n.setDate(n.getDate() + 1); $p.min = iso(n);
      if (!$p.value || $p.value <= $a.value) $p.value = iso(n);
    });
    const disegna = () => {
      f.querySelectorAll('[data-conta]').forEach(c => {
        const k = c.dataset.conta;
        c.querySelector('output').textContent = st[k];
        c.querySelector('[data-meno]').disabled = st[k] <= (k === 'adulti' ? 1 : 0);
        c.querySelector('[data-piu]').disabled = st[k] >= max[k];
      });
      if ($eta) {
        const prima = [...$eta.querySelectorAll('select')].map(s => s.value);
        $eta.innerHTML = Array.from({ length: st.bambini }, (_, i) =>
          `<label>${t('Età bambino {{n}}').replace('{{n}}', i + 1)}<select aria-label="${t('Età bambino {{n}}').replace('{{n}}', i + 1)}"><option value="">—</option>${opzioni(0, 17, prima[i] === undefined || prima[i] === '' ? -1 : +prima[i])}</select></label>`).join('');
        $eta.hidden = !st.bambini;
      }
      if ($rias) {
        const adulti = tN(st.adulti, '1 adulto', '{{n}} adulti');
        const bambini = st.bambini ? tN(st.bambini, '1 bambino', '{{n}} bambini') : '';
        $rias.textContent = bambini ? adulti + ', ' + bambini : adulti;
      }
    };
    f.querySelectorAll('[data-conta]').forEach(c => {
      const k = c.dataset.conta;
      c.querySelector('[data-meno]').addEventListener('click', () => { st[k]--; disegna(); });
      c.querySelector('[data-piu]').addEventListener('click', () => { st[k]++; disegna(); });
    });
    // finestrella ospiti (barra in home)
    const tasto = f.querySelector('[data-apri-ospiti]'), pop = f.querySelector('.prenota__pop');
    if (tasto && pop) {
      tasto.addEventListener('click', e => { e.stopPropagation(); const a = pop.classList.toggle('is-aperto'); tasto.setAttribute('aria-expanded', a); });
      pop.addEventListener('click', e => e.stopPropagation());
      document.addEventListener('click', () => { pop.classList.remove('is-aperto'); tasto.setAttribute('aria-expanded', 'false'); });
    }
    f.addEventListener('submit', e => {
      e.preventDefault(); $err.textContent = '';
      if (!$a.value || !$p.value) return $err.textContent = t('Scegli le date di arrivo e partenza.');
      if ($p.value <= $a.value) return $err.textContent = t('La partenza deve essere dopo l’arrivo.');
      const eta = $eta ? [...$eta.querySelectorAll('select')].map(s => s.value) : [];
      if (eta.includes('')) { pop?.classList.add('is-aperto'); return $err.textContent = t('Indica l’età di ogni bambino.'); }
      const prodotto = (window.ALLOGGI || []).find(x => x.id === f.dataset.prenota)?.motore;
      window.open(MOTORE.link({ arrivo: $a.value, partenza: $p.value, adulti: st.adulti, bambini: st.bambini, eta, prodotto }), '_blank', 'noopener');
    });
    // «Richiedi un preventivo» porta con sé l'alloggio del modulo (data-prenota), se c'è.
    f.querySelectorAll('[data-preventivo]').forEach(a => a.addEventListener('click', () => {
      if (f.dataset.prenota) a.search = '?alloggio=' + encodeURIComponent(f.dataset.prenota);
    }));
    f.stato = st; f.disegna = disegna;
    disegna();
  };
  document.querySelectorAll('[data-prenota]').forEach(montaPrenota);

  /* ------------------------------------------------------- V2: stagione
     [data-stagione="apertura|chiusura|periodo|conto"] si riempiono da STAGIONE (dati.js). */
  if (window.STAGIONE) {
    const S = STAGIONE, ap = new Date(S.apertura + 'T00:00'), ch = new Date(S.chiusura + 'T00:00'), oggi = new Date();
    const lungo = d => FORMATO.data(d);
    const giorni = Math.ceil((ap - oggi) / 864e5);
    const aperto = oggi >= ap && oggi <= ch;
    const testi = {
      apertura: lungo(ap), chiusura: lungo(ch), anno: S.anno,
      periodo: t('dal {{a}} al {{b}}').replace('{{a}}', lungo(ap)).replace('{{b}}', lungo(ch)),
      conto: aperto ? t('Siamo aperti') : giorni > 0 ? tN(giorni, 'Manca 1 giorno', 'Mancano {{n}} giorni') : t('Stagione chiusa'),
      giorni: giorni > 0 ? giorni : 0,
    };
    document.querySelectorAll('[data-stagione]').forEach(el => {
      el.textContent = testi[el.dataset.stagione];
    });
  }

  /* ------------------------------------------------- V2: cassetti laterali
     Un bottone [data-apri="id"] apre <aside class="cassetto" id="id">. Esc o lo sfondo lo chiudono. */
  let cassettoPrima = null;
  const chiudiCassetto = () => {
    const c = document.querySelector('.cassetto.is-aperto'); if (!c) return;
    c.classList.remove('is-aperto'); R.classList.remove('cassetto-aperto');
    setTimeout(() => { c.hidden = true; }, 450); lenis?.start(); cassettoPrima?.focus();
  };
  document.addEventListener('click', e => {
    const a = e.target.closest('[data-apri]');
    if (a) {
      const c = document.getElementById(a.dataset.apri); if (!c) return;
      e.preventDefault(); cassettoPrima = a; c.hidden = false;
      requestAnimationFrame(() => { c.classList.add('is-aperto'); R.classList.add('cassetto-aperto'); });
      lenis?.stop(); c.querySelector('.cassetto__chiudi')?.focus();
      return;
    }
    if (e.target.closest('.cassetto__chiudi') || e.target.classList.contains('cassetto-sfondo')) chiudiCassetto();
  });
  addEventListener('keydown', e => { if (e.key === 'Escape') chiudiCassetto(); });
  if (document.querySelector('.cassetto') && !document.querySelector('.cassetto-sfondo'))
    document.body.insertAdjacentHTML('beforeend', '<div class="cassetto-sfondo" aria-hidden="true"></div>');

  /* ---------------------------------------------- V2: notizie che ruotano
     .ruota > [data-voce]: una voce alla volta, come nella hero di Piomboni. */
  document.querySelectorAll('.ruota').forEach(box => {
    const voci = [...box.querySelectorAll('[data-voce]')]; if (voci.length < 2) return;
    let n = 0; voci.forEach((v, k) => v.classList.toggle('is-attiva', !k));
    if (FERMO) return;
    let t = setInterval(() => {
      voci[n].classList.remove('is-attiva'); n = (n + 1) % voci.length; voci[n].classList.add('is-attiva');
      box.querySelectorAll('.ruota__punti i').forEach((p, k) => p.classList.toggle('is-attivo', k === n));
    }, 4200);
    box.addEventListener('mouseenter', () => clearInterval(t));
    box.addEventListener('mouseleave', () => { clearInterval(t); t = setInterval(() => box.querySelector('.ruota__avanti')?.click(), 4200); });
    box.querySelector('.ruota__avanti')?.addEventListener('click', () => {
      voci[n].classList.remove('is-attiva'); n = (n + 1) % voci.length; voci[n].classList.add('is-attiva');
      box.querySelectorAll('.ruota__punti i').forEach((p, k) => p.classList.toggle('is-attivo', k === n));
    });
  });

  /* ------------------------------------------------------- video della hero
     Prima del controllo su GSAP: la riproduzione non dipende dalle animazioni.
     Con «riduci movimento» il pulsante è nascosto dal CSS e qui non si avvia nulla.
     Sul telefono il video non parte mai: al suo posto scorrono le foto di prima. */
  const telefono = matchMedia('(max-width: 760px)');
  const videoHero = document.querySelector('.hero video');
  const tastoVideo = document.querySelector('.hero__video');
  if (videoHero && tastoVideo && !FERMO) {
    let pausaUtente = false;
    const aggiorna = () => {
      const fermo = videoHero.paused;
      tastoVideo.classList.toggle('is-pausa', fermo);
      tastoVideo.setAttribute('aria-label', fermo ? t('Riproduci il video') : t('Metti in pausa il video'));
    };
    const avvia = () => {
      if (telefono.matches) return;
      videoHero.play().catch(() => aggiorna());
    };
    tastoVideo.addEventListener('click', () => {
      if (telefono.matches) return;
      if (videoHero.paused) { pausaUtente = false; avvia(); }
      else { pausaUtente = true; videoHero.pause(); }
    });
    videoHero.addEventListener('play', aggiorna);
    videoHero.addEventListener('pause', aggiorna);
    new IntersectionObserver(([e]) => {
      if (pausaUtente || telefono.matches) return;
      if (e.isIntersecting) avvia();
      else videoHero.pause();
    }).observe(videoHero.closest('.hero'));
    telefono.addEventListener('change', () => {
      if (telefono.matches) videoHero.pause();
      else if (!pausaUtente) avvia();
    });
    avvia();
  }

  const fotoHero = document.querySelector('.hero__foto');
  if (fotoHero) {
    const quadri = [...fotoHero.querySelectorAll('picture')];
    let n = 0;
    let timer = 0;
    const mostra = i => {
      n = (i + quadri.length) % quadri.length;
      fotoHero.classList.add('is-pronto');
      quadri.forEach((q, k) => q.classList.toggle('is-attiva', k === n));
    };
    const ferma = () => { clearInterval(timer); timer = 0; };
    const gira = () => {
      ferma();
      if (FERMO || !telefono.matches) return;
      timer = setInterval(() => mostra(n + 1), 5500);
    };
    mostra(0);
    gira();
    telefono.addEventListener('change', gira);
    let x0 = null;
    const heroBox = fotoHero.closest('.hero');
    heroBox.addEventListener('pointercancel', () => { x0 = null; });
    heroBox.addEventListener('pointerdown', e => {
      if (e.target.closest('button, a, input, label')) return;
      x0 = e.clientX;
    });
    heroBox.addEventListener('pointerup', e => {
      if (x0 == null || !telefono.matches) return;
      const dx = e.clientX - x0;
      x0 = null;
      if (Math.abs(dx) < 40) return;
      mostra(n + (dx < 0 ? 1 : -1));
      gira();
    });
  }

  /* ------------------------------------------------------- animazioni */
  if (FERMO || !window.gsap) return;
  gsap.registerPlugin(ScrollTrigger, SplitText);
  window.addEventListener('load', () => ScrollTrigger.refresh());

  // HERO: il titolo sale riga per riga; il video è già avviato sopra
  const hero = document.querySelector('.hero');
  if (hero) {
    const tit = hero.querySelector('.hero__titolo');
    const sp = new SplitText(tit, { type: 'lines', mask: 'lines' });
    const tl = gsap.timeline({ delay: .15 });
    tl.from(sp.lines, { yPercent: 110, duration: 1.2, stagger: .12, ease: 'power4.out' }, .2)
      .from('.hero__sotto', { opacity: 0, y: 20, duration: .9, ease: 'power3.out' }, .8)
      .from('.prenota', { y: 60, opacity: 0, duration: 1.1, ease: 'power3.out' }, .7)
      .from('.testata > *', { y: -24, opacity: 0, duration: .9, stagger: .08, ease: 'power3.out', clearProps: 'transform,opacity' }, .5);
    // il contenuto della hero si allontana mentre si scorre
    gsap.to('.hero__media', { yPercent: 18, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
    gsap.to('.hero__corpo', { yPercent: -30, opacity: 0, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: '70% top', scrub: true } });
  }

  // APERTURA delle pagine interne
  const ap = document.querySelector('.apertura, .scheda-apertura');
  if (ap) {
    const h = ap.querySelector('h1');
    const sp = h && new SplitText(h, { type: 'lines', mask: 'lines' });
    const tl = gsap.timeline({ delay: .1 });
    if (ap.querySelector('.apertura__img img')) tl.from('.apertura__img img', { scale: 1.18, duration: 2, ease: 'power3.out' }, 0);
    if (sp) tl.from(sp.lines, { yPercent: 110, duration: 1.1, stagger: .1, ease: 'power4.out' }, .2);
    tl.from(ap.querySelectorAll('.briciole, .apertura p, .scheda__testa .lead, .scheda__testa .tratti'), { opacity: 0, y: 24, duration: .9, stagger: .08, ease: 'power3.out' }, .5);
    if (ap.querySelector('.apertura__img')) gsap.to('.apertura__img', { yPercent: 20, ease: 'none', scrollTrigger: { trigger: ap, start: 'top top', end: 'bottom top', scrub: true } });
  }
  const mos = document.querySelectorAll('.mosaico button');
  if (mos.length) gsap.from(mos, { clipPath: 'inset(0 0 100% 0)', duration: 1.3, stagger: .08, ease: 'power4.inOut', delay: .2 });

  // MANIFESTO: le parole si accendono una a una mentre si scorre (scrub)
  document.querySelectorAll('.manifesto__testo').forEach(el => {
    const sp = new SplitText(el, { type: 'words', wordsClass: 'parola' });
    gsap.to(sp.words, { opacity: 1, stagger: .1, ease: 'none', scrollTrigger: { trigger: el, start: 'top 80%', end: 'bottom 45%', scrub: .6 } });
  });

  // Cifre che contano
  document.querySelectorAll('[data-conta-a]').forEach(el => {
    const fine = +el.dataset.contaA, o = { v: 0 };
    gsap.to(o, { v: fine, duration: 1.8, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 85%' },
      onUpdate: () => { el.textContent = FORMATO.numero(Math.round(o.v)) + (el.dataset.suffisso || ''); } });
  });

  // Titoli: righe che salgono
  document.querySelectorAll('[data-righe]').forEach(el => {
    const sp = new SplitText(el, { type: 'lines', mask: 'lines' });
    gsap.from(sp.lines, { yPercent: 105, duration: 1.1, stagger: .1, ease: 'power4.out', scrollTrigger: { trigger: el, start: 'top 85%' } });
  });

  // Blocchi che appaiono
  ScrollTrigger.batch('.appare', {
    start: 'top 88%',
    onEnter: b => gsap.to(b, { opacity: 1, y: 0, duration: 1, stagger: .09, ease: 'power3.out', overwrite: true }),
  });

  // Immagini che si svelano dal basso e poi si muovono lente (parallasse)
  document.querySelectorAll('.tenda-img').forEach(el => {
    gsap.to(el, { clipPath: 'inset(0% 0 0 0)', duration: 1.4, ease: 'power4.inOut', scrollTrigger: { trigger: el, start: 'top 85%' } });
  });
  document.querySelectorAll('[data-parallasse] img').forEach(img => {
    gsap.fromTo(img, { yPercent: -6 }, { yPercent: 6, ease: 'none', scrollTrigger: { trigger: img.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  // ALLOGGI IN ORIZZONTALE: sui computer con il mouse la sezione si ferma e le card scorrono
  // di lato mentre si scorre la pagina. Su telefoni e tablet restano scorrevoli con il dito (CSS).
  const orz = document.querySelector('.orizzontale');
  if (orz) {
    const bin = orz.querySelector('.orizzontale__binario');
    const mm = gsap.matchMedia();
    mm.add({ largo: '(min-width: 900px)', dito: '(pointer: coarse)' }, ({ conditions }) => {
      if (!conditions.largo || conditions.dito) return;
      gsap.set(orz.querySelector('.orizzontale__vetrina'), { overflowX: 'hidden', scrollSnapType: 'none' });
      const dist = () => bin.scrollWidth - innerWidth;
      // La sezione si ferma con position: sticky e diventa alta quanto lo schermo più il percorso
      // delle card (il pin di ScrollTrigger faceva saltare la pagina, CLS)
      const schermo = orz.querySelector('.orizzontale__schermo');
      gsap.set(orz, { overflow: 'clip' });
      gsap.set(schermo, { position: 'sticky', top: 0 });
      const alto = () => { orz.style.height = schermo.offsetHeight + dist() + 'px'; };
      alto();
      ScrollTrigger.addEventListener('refreshInit', alto);
      gsap.to(bin, { x: () => -dist(), ease: 'none',
        scrollTrigger: { trigger: orz, start: 'top top', end: () => '+=' + dist(), scrub: .8, invalidateOnRefresh: true } });
      bin.querySelectorAll('.card-s img').forEach(img => gsap.fromTo(img, { scale: 1.2 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: orz, start: 'top top', end: () => '+=' + dist(), scrub: true } }));
      return () => { ScrollTrigger.removeEventListener('refreshInit', alto); orz.style.height = ''; };
    });
  }

  // PANNELLI: spiaggia, pineta, oasi si impilano uno sull'altro.
  // Restano fermi con position: sticky (CSS): il pin di ScrollTrigger sui telefoni faceva saltare la pagina (CLS).
  const pann = gsap.utils.toArray('.pannello');
  pann.forEach((p, n) => {
    const img = p.querySelector('.pannello__img img');
    gsap.fromTo(img, { scale: 1.15 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: p, start: 'top bottom', end: 'top top', scrub: true } });
    gsap.from(p.querySelectorAll('.pannello__corpo > *'), { y: 50, opacity: 0, duration: 1, stagger: .08, ease: 'power3.out', scrollTrigger: { trigger: p, start: 'top 45%' } });
    if (n < pann.length - 1) {
      gsap.to(p.querySelector('.pannello__corpo'), { opacity: 0, y: -60, ease: 'none', scrollTrigger: { trigger: pann[n + 1], start: 'top 70%', end: 'top 20%', scrub: true } });
    }
  });

  // GALLERIA SPARSA: le foto arrivano da fuori e si dispongono attorno al titolo
  const sparsa = document.querySelector('.sparsa');
  if (sparsa) {
    const foto = gsap.utils.toArray('.sparsa__foto');
    const tl = gsap.timeline({ scrollTrigger: { trigger: sparsa, start: 'top top', end: 'bottom bottom', scrub: 1 } });
    foto.forEach((f, n) => {
      const dx = (+f.dataset.x - 50) * 3, dy = (+f.dataset.y - 50) * 3 + 60;
      tl.from(f, { xPercent: dx, yPercent: dy, scale: .4, rotate: (n % 2 ? 1 : -1) * 12, opacity: 0, ease: 'power2.out', duration: 1 }, n * .06);
    });
    tl.from('.sparsa__titolo', { scale: .85, opacity: 0, duration: .8 }, .2);
  }
})();

/* Date: un tocco in qualunque punto del campo apre il calendario (2/12/2026) */
document.addEventListener('click', e => {
  const campo = e.target.closest('.box-prenota__date label, .prenota__campo');
  const input = campo?.querySelector('input[type=date]');
  if (!input || !input.showPicker) return;
  try { input.showPicker(); } catch (_) {}
});
