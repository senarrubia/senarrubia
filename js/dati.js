/* Alloggi di S'Ena Arrubia.
   V2: aggiunti bagno, stagione, compreso/escluso, piazzole, zone, offerte.
   Dati presi dalle schede del sito attuale (senarrubia.com/sistemazioni/…, novembre 2026).
   Il filtro e le schede leggono solo da qui: per aggiungere o correggere un alloggio si tocca questo file. */

window.ALLOGGI = [
  {
    id: 'mirto', motore: 71, bagno: t('Bagno con doccia e lavabo, WC in un ambiente a parte'), nome: t('Casa mobile Mirto'), breve: 'Mirto', tipo: 'casa', pagina: 'casa-mobile-mirto',
    foto: 'camping-village-sena-arrubia-casa-mirto-esterno-01', alt: t('Casa Mirto: esterno in pineta'),
    foto2: 'camping-village-sena-arrubia-casa-mirto-cucina-01', alt2: t('Casa Mirto: cucina e zona pranzo'),
    persone: 5, mq: 26, camere: 2,
    letti: t('Matrimoniale, 2 singoli e divano letto'),
    frase: t('Soggiorno con divano letto, due camere e WC in un ambiente separato dal bagno.'),
    tratti: { clima: true, wcSeparato: true, verandaCoperta: false, castello: false, divanoLetto: true, freezer: false },
    veranda: t('In legno, parzialmente coperta'),
    frigo: t('grande con freezer altezza 140 cm'),
  },
  {
    // Giglio (4/12/2026, testo del cliente): due case non identiche vendute come una tipologia. Manca l'ID sul motore.
    id: 'giglio', motore: null, zona: 300, bagno: t('Bagno con WC, doccia e lavabo'), nome: t('Casa mobile Giglio'), breve: 'Giglio', tipo: 'casa', pagina: 'casa-mobile-giglio',
    foto: 'camping-village-sena-arrubia-casa-giglio-esterno-01', alt: t('Casa Giglio: esterno con veranda in pineta'),
    foto2: 'camping-village-sena-arrubia-casa-giglio-zona-giorno-01', alt2: t('Casa Giglio: zona giorno con cucina'),
    persone: 4, mq: 26, camere: 2,
    letti: t('Matrimoniale e 2 singoli'),
    frase: t('Camera matrimoniale, cameretta con due letti singoli e veranda in parte coperta.'),
    tratti: { clima: true, wcSeparato: false, verandaCoperta: false, castello: false, divanoLetto: false, freezer: false },
    veranda: t('Semicoperta'),
    frigo: t('grande con freezer altezza 140 cm'),
  },
  {
    id: 'sunset-comfort', motore: 50, bagno: t('Bagno privato con WC, doccia e lavabo'), nome: t('Casa mobile Sunset Comfort'), breve: 'Sunset Comfort', tipo: 'casa', pagina: 'casa-mobile-sunset-comfort',
    foto: 'camping-village-sena-arrubia-sunset-comfort-esterno-01', alt: t('Sunset Comfort: esterno con veranda'),
    foto2: 'camping-village-sena-arrubia-sunset-comfort-zona-giorno-01', alt2: t('Sunset Comfort: zona giorno'),
    persone: 5, mq: 24, camere: 2,
    letti: t('Matrimoniale, 2 singoli e letto a soppalco'),
    frase: t('Camera matrimoniale e cameretta con due letti singoli e un letto a soppalco.'),
    tratti: { clima: true, wcSeparato: false, verandaCoperta: true, castello: false, divanoLetto: false, freezer: false },
    veranda: t('Coperta'),
    frigo: t('medio con ghiacciaia altezza 80 cm'),
  },
  {
    id: 'sunset-comfort-plus', motore: 56, bagno: t('Bagno privato con WC, doccia e lavabo'), nome: t('Casa mobile Sunset Comfort Plus'), breve: 'Sunset Comfort Plus', tipo: 'casa', pagina: 'casa-mobile-sunset-comfort-plus',
    foto: 'camping-village-sena-arrubia-sunset-comfort-plus-esterno-01', alt: t('Sunset Comfort Plus: esterno sotto il pino'),
    foto2: 'camping-village-sena-arrubia-sunset-comfort-plus-cucina-01', alt2: t('Sunset Comfort Plus: cucina'),
    persone: 6, mq: 30, camere: 3,
    letti: t('Matrimoniale, 2 singoli e letto a castello'),
    frase: t('Tre camere e una veranda coperta di 18 m².'),
    tratti: { clima: true, wcSeparato: false, verandaCoperta: true, castello: true, divanoLetto: false, freezer: false },
    veranda: t('Coperta, 18 m²'),
    frigo: t('grande con freezer altezza 140 cm'),
  },
  {
    id: 'fenicottero', motore: 91, bagno: t('Bagno diviso in due: doccia e lavabo da una parte, WC dall’altra'), nome: t('Casa mobile Fenicottero'), breve: 'Fenicottero', tipo: 'casa', pagina: 'casa-mobile-fenicottero',
    foto: 'camping-village-sena-arrubia-casa-fenicottero-esterno-01', alt: t('Casa Fenicottero: casa mobile con veranda in pineta'),
    foto2: 'camping-village-sena-arrubia-casa-fenicottero-zona-giorno-01', alt2: t('Casa Fenicottero: zona giorno'),
    persone: 6, mq: 34, camere: 3,
    letti: t('Matrimoniale e 4 singoli'),
    frase: t('Zona giorno di 15 m², tre camere e bagno diviso in due ambienti.'),
    tratti: { clima: true, wcSeparato: true, verandaCoperta: true, castello: false, divanoLetto: false, freezer: true },
    veranda: t('In legno, coperta'),
    frigo: t('grande con freezer altezza 140 cm'),
    inTariffa: [['tv', t('TV'), ''], ['wifi', t('Wi-Fi'), '']],
  },
  {
    id: 'fenicottero-plus', motore: 94, bagno: t('Bagno diviso in due: doccia e lavabo da una parte, WC dall’altra'), nome: t('Casa mobile Fenicottero Plus'), breve: 'Fenicottero Plus', tipo: 'casa', pagina: 'casa-mobile-fenicottero-plus',
    foto: 'camping-village-sena-arrubia-casa-fenicottero-plus-esterno-02', alt: t('Fenicottero Plus: esterno con veranda coperta'),
    foto2: 'camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-02', alt2: t('Fenicottero Plus: zona giorno luminosa'),
    persone: 6, mq: 36.4, camere: 3,
    letti: t('Matrimoniale e 4 singoli'),
    frase: t('La più grande: zona giorno di 17,5 m², tre camere e bagno diviso in due ambienti.'),
    tratti: { clima: true, wcSeparato: true, verandaCoperta: true, castello: false, divanoLetto: false, freezer: true },
    veranda: t('In legno, coperta'),
    frigo: t('grande con freezer altezza 140 cm'),
    inTariffa: [['tv', t('TV'), ''], ['wifi', t('Wi-Fi'), '']],
  },
  {
    id: 'tenda-safari', motore: 105, bagno: t('Bagno privato con doccia, WC e lavabo'), nome: t('Tenda Lodge Safari'), breve: 'Safari', tipo: 'tenda', pagina: 'tenda-lodge-safari',
    foto: 'camping-village-sena-arrubia-tenda-safari-esterno-01', alt: t('Tenda Safari: esterno tra i pini'),
    foto2: 'camping-village-sena-arrubia-tenda-safari-veranda-02', alt2: t('Tenda Safari: ingresso e veranda in legno'),
    persone: 5, mq: 27, camere: 2,
    letti: t('Matrimoniale, singolo e letto a castello'),
    frase: t('I comfort di una casa per chi ama la vita all’aria aperta. Ingresso con chiusura a zip.'),
    tratti: { clima: false, wcSeparato: false, verandaCoperta: false, castello: true, divanoLetto: false, freezer: false },
    veranda: t('Spazio esterno con tavolo e sedie'),
    frigo: t('grande con freezer altezza 140 cm'),
  },
  {
    id: 'tenda-oasi', motore: 5, bagno: t('Bagno privato con doccia, WC e lavabo'), nome: t('Tenda Lodge Oasi'), breve: 'Oasi', tipo: 'tenda', pagina: 'tenda-lodge-oasi',
    foto: 'camping-village-sena-arrubia-tenda-oasi-esterno-01', alt: t('Tenda Oasi: veranda con bicicletta sotto il pino'),
    foto2: 'camping-village-sena-arrubia-tenda-oasi-cucina-01', alt2: t('Tenda Oasi: cucina e zona pranzo'),
    persone: 5, mq: 27, camere: 2,
    letti: t('Matrimoniale, singolo e letto a castello'),
    frase: t('L’atmosfera del campeggio, chiusa a chiave, con ombrellone, tavolo e sedie fuori.'),
    tratti: { clima: false, wcSeparato: false, verandaCoperta: false, castello: true, divanoLetto: false, freezer: false },
    veranda: t('Spazio esterno con ombrellone, tavolo e sedie'),
    frigo: t('grande con freezer altezza 140 cm'),
  },
];

/* Motore di prenotazione MyGuestCare (Mycomp): non si cambia, ci si collega con un link.
   Parametri verificati sul motore il 9/11/2026 (vedi documentazione/integrazione-myguestcare/).
   prodotto = ID dell'alloggio sul motore (campo `motore` in ALLOGGI): diventa
   productsel e mette quell'alloggio per primo nei risultati (verificato il 13/11/2026). */
window.MOTORE = {
  url: 'https://booking.myguestcare.com/.eshop',
  cliente: 'senaarrubia',
  link({ arrivo, partenza, adulti = 2, bambini = 0, eta = [], prodotto } = {}) {
    const lingue = { it: 1, en: 2, fr: 3, de: 4, es: 5 };
    const p = new URLSearchParams({
      idcliente: this.cliente, idvendor: '1', orderBy: '2', fast: '1', invcart: '1',
      lang: String(lingue[(document.documentElement.lang || 'it').slice(0, 2)] || 1),
    });
    if (arrivo && partenza) {
      const it = v => v.split('-').reverse().join('/');
      p.set('arrivo', it(arrivo)); p.set('partenza', it(partenza)); p.set('stanze', '1');
      p.set('adulti1', adulti); p.set('bambini1', bambini);
      eta.forEach((a, j) => p.set('etabambino1' + (j + 1), a));
    }
    // productsel conta solo nella pagina risultati: servono act/alltratt/noFilterUnit come nel form del sito attuale
    if (prodotto) { p.set('act', 'result-strutture'); p.set('alltratt', '1'); p.set('noFilterUnit', '1'); p.set('productsel', prodotto); }
    return this.url + '?' + p.toString().replace(/%2F/g, '/');
  },
};

/* Informativa privacy del camping su iubenda, una per lingua (le stesse del sito precedente).
   La cookie policy è lo stesso indirizzo seguito da /cookie-policy.
   Le usano il piè di pagina e i link con data-informativa nei consensi dei moduli. */
window.INFORMATIVA = {
  it: 'https://www.iubenda.com/privacy-policy/30980638',
  en: 'https://www.iubenda.com/privacy-policy/39090658',
  de: 'https://www.iubenda.com/privacy-policy/13679441',
};

/* ---------------------------------------------------------------- V2
   Tutto quello che il cliente aggiorna ogni stagione sta qui sotto.
   daConfermare resta nei dati, ma non disegna più note né bordi. */

// Stagione: date ricavate dalle offerte 2026 (14/05 – 04/10). Da confermare per il 2027.
window.STAGIONE = { anno: 2027, apertura: '2027-05-13', chiusura: '2027-10-03', daConfermare: true };

// Cosa è compreso e cosa no, uguale per tutti gli alloggi (dalle schede del sito attuale e dal regolamento).
window.COMPRESO = [
  ['energia', t('Acqua, luce e gas'), t('Tutti i consumi')],
  ['stoviglie', t('Angolo cottura e stoviglie'), ''],
  ['coperta', t('Cuscini e coperte'), t('Per tutti i posti letto')],
  ['scopa', t('Kit pulizie'), t('Scopa, paletta, secchio e mocio')],
  ['img:piscina', t('Piscina e lettini'), t('Fino a esaurimento')],
  ['img:parcheggio', t('Un posto auto o moto'), t('Nel parcheggio interno')],
  ['img:area-spettacoli', t('Animazione diurna e serale'), t('Luglio e agosto')],
  ['img:area-cani', t('Dog Area e doccia per cani'), ''],
];
window.ESCLUSO = [
  ['biancheria', t('Biancheria da letto e da bagno'), t('Su richiesta: set matrimoniale € 20, singolo € 10')],
  ['no', t('Teli mare e cuffia piscina'), ''],
  ['no', t('Carta igienica'), ''],
  ['stoviglie', t('Pulizia dell’angolo cottura'), t('Se lasciato sporco, € 30')],
  ['orologio', t('Late check-out fino alle 18'), t('€ 30, se disponibile')],
  ['euro', t('Cauzione di € 100'), t('Resa alla partenza, dopo il controllo')],
];

// Condizioni di prenotazione (dal Regolamento di soggiorno, cap. 2).
window.CONDIZIONI = [
  [t('Arrivo'), t('L’alloggio è pronto dalle 16:30 alle 20:00.')],
  [t('Partenza'), t('Entro le 10:30. Dopo, si paga anche il giorno di partenza.')],
  [t('Pagamento'), t('Il saldo si paga all’arrivo, al check-in.')],
  [t('Cauzione'), t('€ 100 in contanti o carta. Si restituisce alla partenza.')],
  [t('Mancato arrivo'), t('Se non arrivi entro le 12:00 del giorno dopo e non avvisi, la prenotazione può essere annullata.')],
  [t('Cambio alloggio'), t('Se possibile: si paga l’eventuale differenza di tariffa più € 40 di pulizie.')],
  [t('Documenti'), t('Ogni ospite si registra con un documento e riceve un braccialetto da tenere per tutto il soggiorno.')],
  [t('Foto'), t('Le foto sono rappresentative: l’alloggio assegnato può differire nei dettagli.')],
];

// Piazzole S / M / L. Misure e prezzi da avere dalla struttura.
window.PIAZZOLE = [
  { id: 's', sigla: 'S', nome: t('Small'), per: t('Tende canadesi e igloo, piccoli van'), mezzi: ['tenda'], misure: t('tenda da 2 posti, fino a 4 metri'), zone: [100, 300, 400] },
  { id: 'm', sigla: 'M', nome: t('Medium'), per: t('Tende familiari, roulotte e camper fino a 8 m'), mezzi: ['tenda-grande', 'roulotte', 'camper'], misure: t('da 4 a 8 metri'), zone: [100, 300, 400] },
  { id: 'l', sigla: 'L', nome: t('Large'), per: t('Camper o roulotte oltre gli 8 metri'), mezzi: ['camper-grande', 'roulotte'], misure: t('dagli 8 metri'), zone: [300, 400] },
];

// Zone della mappa A3 (colori della legenda). Distanze da misurare: per ora vuote.
window.ZONE = [
  { n: 100, nome: t('Zona 100'), dove: t('Con i fenicotteri, al centro del campeggio'), vicino: [t('Oasi e bird watching'), t('Reception'), t('Ristorante e bar'), t('Servizi igienici'), t('Barbecue')], ospita: t('Piazzole, case mobili e tende lodge'), distanze: { spiaggia: 350, piscina: 250, servizi: 50 } },
  { n: 200, nome: t('Zona 200'), dove: t('Al centro del campeggio, all’ombra della pineta.'), vicino: [t('Lavanderia'), t('Servizi igienici'), t('Dog Area'), t('Barbecue')], ospita: t('Case mobili e tende lodge'), distanze: { spiaggia: null, piscina: null, servizi: null } },
  { n: 300, nome: t('Zona 300'), dove: t('Verso il mare, la più vicina a piscina e spiaggia.'), vicino: [t('Piscina'), t('Spiaggia'), t('Area giochi bambini'), t('Barbecue')], ospita: t('Piazzole, case mobili e tende lodge'), distanze: { spiaggia: 180, piscina: 100, servizi: 50 } },
  { n: 400, nome: t('Zona 400'), dove: t('Vicino al parcheggio interno e all’ingresso laterale.'), vicino: [t('Parcheggio'), t('Isola ecologica'), t('Camper service'), t('Servizi igienici')], ospita: t('Piazzole per camper e tende'), distanze: { spiaggia: 300, piscina: 150, servizi: 50 } },
];

// Offerte: testi e date del sito attuale (stagione 2026). Si aggiornano qui.
window.OFFERTE = [
  { id: 'bassa', titolo: t('Fino al 30% in bassa stagione'), grande: '-30%', sotto: t('7 notti · -25% con 4 notti'),
    periodi: [['05-13', '06-25'], ['09-05', '10-03']], rimborsabile: true, entro: null,
    testo: t('Fino al -30% su soggiorni di almeno 7 notti, fino al -25% su soggiorni di almeno 4 notti. Per tutti gli alloggi.') },
  { id: 'notte', titolo: t('Una notte la offriamo noi'), grande: '7=6', sotto: t('Su prenotazioni Standard'),
    periodi: [['06-26', '07-30'], ['08-28', '09-04']], rimborsabile: true, entro: null,
    testo: t('Prenota almeno 7 notti: una te la regaliamo. Per tutti gli alloggi.') },
  { id: 'anticipo', titolo: t('Prenota prima'), grande: '-20%', sotto: t('Minimo 7 notti'),
    periodi: [['06-26', '09-04']], rimborsabile: false, entro: t('28 febbraio'),
    testo: t('Soggiorni di almeno 7 notti tra il 26 giugno e il 4 settembre, prenotati entro il 28 febbraio.') },
  { id: 'agosto', titolo: t('Agosto flessibile, -10%'), grande: '-10%', sotto: t('Minimo 7 notti'),
    periodi: [['07-31', '08-27']], rimborsabile: true, entro: t('28 febbraio'),
    testo: t('Soggiorni di almeno 7 notti tra il 31 luglio e il 27 agosto, con la libertà di cambiare idea.') },
];

// Documenti scaricabili. Quelli senza url vanno chiesti alla struttura.
// data-radice è "" in italiano e "../" in en/ e de/.
// url può essere una stringa (già con la radice) oppure { it, en, de } con percorsi senza radice.
// lingue elenca le lingue contenute nel PDF: se manca quella della pagina, il nome lo segnala.
// Il blocco tiene «radice» fuori dall’ambito globale: le pagine la dichiarano a loro volta.
{
  const radice = document.documentElement.getAttribute('data-radice') || '';
  window.DOCUMENTI = [
    { id: 'regolamento', nome: t('Regolamento di soggiorno'), url: { it: 'assets/documenti/regolamento-di-soggiorno-2027.pdf', en: 'assets/documenti/house-rules-2027.pdf', de: 'assets/documenti/platzordnung-2027.pdf' }, peso: lingua() === 'de' ? t('PDF · 7 pagine') : t('PDF · 6 pagine'), lingue: ['it', 'en', 'de'] },
    { id: 'mappa', nome: t('Mappa del campeggio'), url: radice + 'assets/documenti/mappa-2027.pdf', peso: t('PDF · A3'), lingue: ['it', 'en'] },
    { id: 'pet', nome: t('Regolamento Dog Beach'), url: radice + 'assets/documenti/regolamento-dog-beach.pdf', peso: t('PDF · 1 pagina'), lingue: ['it'] },
    { id: 'piscina', nome: t('Regolamento piscina'), url: radice + 'assets/documenti/regolamento-piscina.pdf', peso: t('PDF · 1 pagina'), lingue: ['it', 'en'] },
    { id: 'barbecue', nome: t('Regolamento barbecue'), url: radice + 'assets/documenti/regolamento-barbecue.pdf', peso: t('PDF · 1 pagina'), lingue: ['it', 'en'] },
    { id: 'rifiuti', nome: t('Istruzioni raccolta differenziata'), url: radice + 'assets/documenti/istruzioni-raccolta-differenziata.pdf', peso: t('PDF'), lingue: ['it', 'en', 'de', 'fr'] },
  ];
}
