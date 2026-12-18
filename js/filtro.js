/* Filtro degli alloggi.
   Stato: tipologia, numero di ospiti, dotazioni richieste, ordine, vista.
   Lo stato vive nell'indirizzo (?ospiti=4&tipo=casa&serve=clima,veranda) così si può condividere
   e la home può portare qui con "Quanti siete?". */

(function () {
  const S = window.ALLOGGI;
  const radice = document.documentElement.getAttribute('data-radice') || '';
  const ic = window.ic;
  const FERMO = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (window.gsap && window.Flip) gsap.registerPlugin(Flip);

  // Dotazioni filtrabili: tutte ricavate dalle descrizioni del sito attuale.
  const DOTAZIONI = [
    { id: 'clima',    nome: t('Aria condizionata'), icona: 'clima',      test: s => s.tratti.clima },
    { id: 'camere3',  nome: t('3 camere'),          icona: 'camera',     test: s => s.camere >= 3 },
    { id: 'wc',       nome: t('WC separato'),       icona: 'separato',   test: s => s.tratti.wcSeparato },
    { id: 'veranda',  nome: t('Veranda coperta'),   icona: 'veranda',    test: s => s.tratti.verandaCoperta },
    { id: 'spazio',   nome: t('Oltre 30 m²'),       icona: 'superficie', test: s => s.mq > 30 },
    { id: 'castello', nome: t('Letto a castello'),  icona: 'castello',   test: s => s.tratti.castello },
  ];

  const q = new URLSearchParams(location.search);
  const st = {
    tipo: ['casa', 'tenda'].includes(q.get('tipo')) ? q.get('tipo') : 'tutte',
    ospiti: Math.min(6, Math.max(1, +q.get('ospiti') || 2)),
    serve: new Set((q.get('serve') || '').split(',').filter(x => DOTAZIONI.some(d => d.id === x))),
    ordina: 'consigliate',
    vista: 'schede',
  };

  const $ris = document.getElementById('risultati');
  const $conf = document.getElementById('confronto');
  const $conta = document.getElementById('conta');
  const $chips = document.getElementById('chips');
  const $osp = document.getElementById('osp');
  const $vedi = document.getElementById('vedi');
  const $nf = document.getElementById('n-filtri');
  const mq = n => FORMATO.misura(n);
  const vai = s => (s.pagina && PAGINE[s.pagina])
    ? pagina(s.pagina)
    : `https://www.senarrubia.com/sistemazioni/${s.tipo === 'casa' ? 'casa-mobile-' + s.id : s.id === 'tenda-safari' ? 'tenda-lodge-safari' : s.id}/`;

  $chips.innerHTML = DOTAZIONI.map(d =>
    `<button type="button" class="chip-f" data-serve="${d.id}" aria-pressed="false">${ic(d.icona)}${d.nome}</button>`).join('');

  // Tratti mostrati sulla card, con evidenza di quelli cercati
  const tratti = s => [
    s.tratti.clima && ['clima', t('Aria condizionata'), 'clima'],
    s.tratti.wcSeparato && ['separato', t('WC separato'), 'wc'],
    s.tratti.verandaCoperta ? ['veranda', t('Veranda coperta'), 'veranda'] : ['tavolo', s.tipo === 'tenda' ? t('Spazio esterno') : t('Veranda in parte coperta'), ''],
    s.tratti.castello && ['castello', t('Letto a castello'), 'castello'],
    s.tratti.divanoLetto && ['divano-letto', t('Divano letto'), ''],
    s.tratti.freezer && ['frigorifero', t('Freezer'), ''],
  ].filter(Boolean);

  // Le schede si costruiscono una volta sola: il filtro le nasconde e le riordina (con Flip).
  $ris.innerHTML = S.map(s => `
    <article class="alloggio" id="${s.id}" data-id="${s.id}">
      <a class="alloggio__foto" href="${vai(s)}" tabindex="-1" aria-hidden="true">
        ${fotoWeb(s.foto, s.alt, fotoSizes(s.foto, 'card-filtro'))}
        ${s.foto2 !== s.foto ? fotoWeb(s.foto2, s.alt2, fotoSizes(s.foto2, 'card-filtro')) : ''}
      </a>
      <button type="button" class="info-i" aria-expanded="false" aria-controls="info-${s.id}" aria-label="${t('In breve: {{nome}}').replace('{{nome}}', s.nome)}"><span class="info-i__i" aria-hidden="true">i</span>${ic('chiudi', 'ic info-i__x')}</button>
      <div class="alloggio__info" id="info-${s.id}" role="region" aria-label="${t('{{nome}} in breve').replace('{{nome}}', s.nome)}">
        <h3>${t('{{nome}} in breve').replace('{{nome}}', s.breve)}</h3>
        <dl>
          <div><dt>${ic('persone')}<span class="sr">${t('Ospiti')}</span></dt><dd>${t('Fino a <b>{{n}} persone</b>').replace('{{n}}', s.persone)}, ${mq(s.mq)} m²</dd></div>
          <div><dt>${ic('matrimoniale')}<span class="sr">${t('Letti')}</span></dt><dd>${s.letti}</dd></div>
          <div><dt>${ic(s.tratti.wcSeparato ? 'separato' : 'doccia')}<span class="sr">${t('Bagno')}</span></dt><dd>${s.tratti.wcSeparato ? '<b>' + t('WC separato') + '</b>: ' : ''}${s.bagno}</dd></div>
          <div><dt>${ic('clima')}<span class="sr">${t('Clima')}</span></dt><dd>${s.tratti.clima ? t('Aria condizionata') : t('Senza aria condizionata')}</dd></div>
          <div><dt>${ic('veranda')}<span class="sr">${t('Esterno')}</span></dt><dd>${s.veranda}</dd></div>
          <div><dt>${ic('frigorifero')}<span class="sr">${t('Frigo')}</span></dt><dd>${s.frigo === t('Sì') ? t('Frigo incluso') : t('Frigo {{tipo}}').replace('{{tipo}}', s.frigo)}</dd></div>
          <div><dt>${ic('biancheria')}<span class="sr">${t('Non incluso')}</span></dt><dd>${t('Biancheria non inclusa, su richiesta')}</dd></div>
        </dl>
        <a class="link-freccia" href="${vai(s)}">${t('Pianta e dettagli')} ${ic('freccia')}</a>
      </div>
      <span class="alloggio__tipo">${ic(s.tipo === 'casa' ? 'casa-mobile' : 'tenda')}${s.tipo === 'casa' ? t('Casa mobile') : t('Tenda lodge')}</span>
      <div class="alloggio__corpo">
        <h2 class="alloggio__nome"><a href="${vai(s)}">${s.nome}</a></h2>
        <p class="alloggio__frase">${s.frase}</p>
        <div class="dati3">
          <div>${ic('persone')}<strong>${s.persone}</strong><small>${tN(s.persone, 'persona', 'persone')}</small></div>
          <div>${ic('superficie')}<strong>${mq(s.mq)} m²</strong><small>${t('superficie')}</small></div>
          <div>${ic('camera')}<strong>${s.camere}</strong><small>${tN(s.camere, 'camera', 'camere')}</small></div>
        </div>
        <ul class="tratti">${tratti(s).map(([i, nome, k]) => `<li data-k="${k}">${ic(i)}${nome}</li>`).join('')}</ul>
        <div class="alloggio__piede">
          <a class="link-freccia" href="${vai(s)}">${t('Scopri')} ${ic('freccia')}</a>
          <button type="button" class="btn btn--pieno" data-apri="cassetto-date" data-alloggio="${s.id}">${t('Verifica date')}</button>
        </div>
      </div>
    </article>`).join('') + `
    <div class="vuoto" id="vuoto" hidden>
      <img src="${radice}assets/brand/sole-minio.svg" alt="">
      <h3>${t('Nessun alloggio ha tutto questo')}</h3>
      <p id="vuoto-testo"></p>
      <button type="button" class="btn btn--scuro" data-azzera>${t('Azzera i filtri')}</button>
    </div>`;
  const schede = new Map([...$ris.querySelectorAll('.alloggio')].map(el => [el.dataset.id, el]));

  const filtra = () => S.filter(s =>
    (st.tipo === 'tutte' || s.tipo === st.tipo) &&
    s.persone >= st.ospiti &&
    [...st.serve].every(id => DOTAZIONI.find(d => d.id === id).test(s)));

  const ordina = l => {
    const c = [...l];
    if (st.ordina === 'spazio') c.sort((a, b) => b.mq - a.mq);
    if (st.ordina === 'posti') c.sort((a, b) => b.persone - a.persone || b.mq - a.mq);
    return c;
  };

  // Se non c'è niente, suggerisce quale filtro togliere
  const suggerimento = () => {
    const prove = [...st.serve].map(id => {
      st.serve.delete(id); const n = filtra().length; st.serve.add(id);
      return [id, n];
    }).filter(([, n]) => n).sort((a, b) => b[1] - a[1]);
    if (prove.length) {
      const d = DOTAZIONI.find(x => x.id === prove[0][0]);
      return t('Togliendo «{{nome}}» ne trovi {{n}}.').replace('{{nome}}', d.nome).replace('{{n}}', prove[0][1]);
    }
    if (st.tipo !== 'tutte') return t('Prova a cercare tra tutte le tipologie.');
    return t('Per gruppi più grandi puoi prenotare più alloggi insieme, o chiederci un preventivo.');
  };

  const segmento = (gruppo, attr, val) => {
    const bs = [...gruppo.querySelectorAll(`[data-${attr}]`)];
    bs.forEach(b => b.setAttribute('aria-pressed', b.dataset[attr] === val));
    const on = bs.find(b => b.dataset[attr] === val), cur = gruppo.querySelector('.segmento__cursore');
    if (on && cur && on.offsetWidth) { cur.style.width = on.offsetWidth + 'px'; cur.style.transform = `translateX(${on.offsetLeft}px)`; }
  };

  function disegna(anima = true) {
    const lista = ordina(filtra());
    const n = lista.length;

    // controlli
    segmento(document.querySelector('.segmento--tipo'), 'tipo', st.tipo);
    segmento(document.querySelector('.vista'), 'vista', st.vista);
    $osp.textContent = st.ospiti;
    document.getElementById('osp-meno').disabled = st.ospiti <= 1;
    document.getElementById('osp-piu').disabled = st.ospiti >= 6;
    $chips.querySelectorAll('[data-serve]').forEach(b => b.setAttribute('aria-pressed', st.serve.has(b.dataset.serve)));
    const attivi = st.serve.size + (st.ospiti !== 2) + (st.tipo !== 'tutte');
    document.querySelectorAll('.filtro__azzera[data-azzera]').forEach(b => b.hidden = !attivi);
    $nf.textContent = st.serve.size + (st.ospiti !== 2) ? `(${st.serve.size + (st.ospiti !== 2)})` : '';
    $conta.innerHTML = n === S.length
      ? t('Tutti gli <span>{{n}}</span> alloggi').replace('{{n}}', n)
      : (n === 1
        ? t('<span>1</span> alloggio adatto su {{tot}}').replace('{{tot}}', S.length)
        : t('<span>{{n}}</span> alloggi adatti su {{tot}}').replace('{{n}}', n).replace('{{tot}}', S.length));
    $vedi.textContent = n ? tN(n, 'Vedi 1 alloggio', 'Vedi {{n}} alloggi') : t('Nessun risultato');

    // schede: Flip registra le posizioni, poi si riordina e si anima il passaggio
    const stato = anima && !FERMO && window.Flip ? Flip.getState([...schede.values()]) : null;
    schede.forEach(el => { el.hidden = true; });
    lista.forEach(s => { const el = schede.get(s.id); el.hidden = false; $ris.insertBefore(el, $ris.querySelector('.vuoto')); });
    schede.forEach(el => el.querySelectorAll('.tratti li').forEach(li => li.classList.toggle('is-cercato', !!li.dataset.k && st.serve.has(li.dataset.k))));
    document.getElementById('vuoto').hidden = !!n;
    if (!n) document.getElementById('vuoto-testo').textContent = suggerimento();
    if (stato) Flip.from(stato, { duration: .7, ease: 'power3.inOut', absolute: true, scale: true,
      onEnter: e => gsap.fromTo(e, { opacity: 0, scale: .92 }, { opacity: 1, scale: 1, duration: .6, ease: 'power3.out' }),
      onLeave: e => gsap.to(e, { opacity: 0, scale: .92, duration: .4 }),
      onComplete: () => window.ScrollTrigger?.refresh() });

    // confronto in tabella
    const si = v => v ? `<span class="si">${ic('spunta')}<span class="sr">${t('Sì')}</span></span>` : '<span class="no-v">—</span>';
    $conf.innerHTML = n ? `<table class="confronto">
      <caption class="sr">${t('Confronto tra gli alloggi')}</caption>
      <thead><tr><th scope="col">${t('Alloggio')}</th><th scope="col">${t('Persone')}</th><th scope="col">m²</th><th scope="col">${t('Camere')}</th><th scope="col">${t('Letti')}</th><th scope="col">${t('Aria cond.')}</th><th scope="col">${t('WC separato')}</th><th scope="col">${t('Esterno')}</th><th scope="col">${t('Frigorifero')}</th><th scope="col"></th></tr></thead>
      <tbody>${lista.map(s => `<tr>
        <th scope="row"><span class="confronto__alloggio">${fotoWeb(s.foto, s.alt, fotoSizes(s.foto, 'miniatura'))}<a href="${vai(s)}">${s.nome}</a></span></th>
        <td><strong>${s.persone}</strong></td><td>${mq(s.mq)}</td><td>${s.camere}</td><td>${s.letti}</td>
        <td>${si(s.tratti.clima)}</td><td>${si(s.tratti.wcSeparato)}</td><td>${s.veranda}</td><td>${s.frigo}</td>
        <td><a class="link-freccia" href="${vai(s)}">${t('Scopri')}</a></td></tr>`).join('')}</tbody></table>` : '';
    $ris.hidden = st.vista !== 'schede';
    $conf.hidden = st.vista !== 'confronto';

    // indirizzo
    const p = new URLSearchParams();
    if (st.ospiti !== 2) p.set('ospiti', st.ospiti);
    if (st.tipo !== 'tutte') p.set('tipo', st.tipo);
    if (st.serve.size) p.set('serve', [...st.serve].join(','));
    history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : '') + location.hash);
  }

  // V2: «Verifica date» apre il cassetto con l'alloggio della card e gli ospiti del filtro.
  // Il cassetto lo apre sito.js ([data-apri]); qui si prepara il modulo prima che si veda.
  $ris.addEventListener('click', e => {
    const b = e.target.closest('[data-alloggio]'); if (!b) return;
    const s = S.find(x => x.id === b.dataset.alloggio), f = document.getElementById('form-date');
    f.dataset.prenota = s.id;
    f.setAttribute('aria-label', t('Verifica disponibilità: {{nome}}').replace('{{nome}}', s.nome));
    document.getElementById('date-nome').textContent = s.nome;
    document.getElementById('date-posti').textContent = t('Fino a {{n}} persone').replace('{{n}}', s.persone);
    if (f.stato) { f.stato.adulti = Math.min(st.ospiti, s.persone); f.stato.bambini = 0; f.disegna(); }
    f.querySelector('[data-errore]').textContent = '';
  });

  // V2: bottone «i» sulla foto apre la scheda in breve
  $ris.addEventListener('click', e => {
    const b = e.target.closest('.info-i'); if (!b) return;
    const box = document.getElementById(b.getAttribute('aria-controls'));
    const aperta = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', aperta); box.classList.toggle('is-aperta', aperta);
  });

  // eventi
  document.querySelectorAll('[data-tipo]').forEach(b => b.addEventListener('click', () => { st.tipo = b.dataset.tipo; disegna(); }));
  document.querySelectorAll('[data-vista]').forEach(b => b.addEventListener('click', () => {
    st.vista = b.dataset.vista; disegna(false);
    if (window.gsap && !FERMO) gsap.from(st.vista === 'schede' ? $ris.children : $conf.querySelectorAll('tr'), { opacity: 0, y: 20, stagger: .04, duration: .5, ease: 'power3.out' });
  }));
  $chips.addEventListener('click', e => {
    const b = e.target.closest('[data-serve]'); if (!b) return;
    st.serve.has(b.dataset.serve) ? st.serve.delete(b.dataset.serve) : st.serve.add(b.dataset.serve); disegna();
  });
  document.getElementById('osp-meno').addEventListener('click', () => { st.ospiti--; disegna(); });
  document.getElementById('osp-piu').addEventListener('click', () => { st.ospiti++; disegna(); });
  document.getElementById('ordina').addEventListener('change', e => { st.ordina = e.target.value; disegna(); });
  document.addEventListener('click', e => {
    if (e.target.closest('[data-azzera]')) { st.tipo = 'tutte'; st.ospiti = 2; st.serve.clear(); disegna(); }
  });

  // foglio filtri su telefono. Su schermo stretto il foglio esce dalla barra:
  // la barra è sticky con backdrop-filter e chiuderebbe il foglio nel suo livello.
  const R = document.documentElement;
  const foglio = document.getElementById('foglio'), posto = foglio.nextElementSibling;
  const stretto = matchMedia('(max-width: 900px)');
  const sposta = () => stretto.matches ? document.body.appendChild(foglio) : posto.before(foglio);
  stretto.addEventListener('change', sposta); sposta();
  document.getElementById('apri-foglio').addEventListener('click', () => { R.classList.add('foglio-aperto'); window.lenis?.stop(); });
  document.querySelectorAll('[data-chiudi-foglio]').forEach(b => b.addEventListener('click', () => {
    R.classList.remove('foglio-aperto'); window.lenis?.start();
    if (b.id === 'vedi') (window.lenis ? lenis.scrollTo('#filtro', { offset: -80 }) : document.getElementById('filtro').scrollIntoView());
  }));

  addEventListener('resize', () => disegna(false));
  disegna(false);
  if (window.gsap && !FERMO) gsap.from($ris.querySelectorAll('.alloggio:not([hidden])'), { opacity: 0, y: 50, stagger: .08, duration: 1, ease: 'power3.out', delay: .4 });

  // arrivo da un link con #id (es. dalla home): porta alla scheda e la evidenzia
  if (location.hash) {
    const el = document.getElementById(location.hash.slice(1));
    if (el && el.classList.contains('alloggio')) {
      setTimeout(() => { el.scrollIntoView({ block: 'center' }); el.classList.add('is-evidenziato'); setTimeout(() => el.classList.remove('is-evidenziato'), 2400); }, 600);
    }
  }
  // se si arriva con ?ospiti=… si salta direttamente ai risultati
  if (q.get('ospiti') && !location.hash) setTimeout(() => (window.lenis ? lenis.scrollTo('#filtro', { offset: -60 }) : document.getElementById('filtro').scrollIntoView()), 900);
})();
