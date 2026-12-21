// Spedisce via email i moduli del sito: «Richiedi un preventivo» a booking@
// e «Lavora con noi» (con il CV allegato) a candidature@.
//
// Spedisce con la casella sito@senarrubia.com sul server di posta del campeggio.
// La password NON è nel codice: va messa su Vercel nella variabile SMTP_PASSWORD
// (Settings → Environment Variables). Server, porta e utente si possono cambiare
// con SMTP_HOST, SMTP_PORT e SMTP_USER.

import nodemailer from 'nodemailer';

const POSTA = {
  host: process.env.SMTP_HOST || 'mail.senarrubia.com',
  port: Number(process.env.SMTP_PORT || 465),
  utente: process.env.SMTP_USER || 'sito@senarrubia.com',
};
const DESTINATARI = {
  preventivo: 'booking@senarrubia.com',
  lavoro: 'candidature@senarrubia.com',
};
const CV_MASSIMO = 4 * 1024 * 1024; // il limite scritto nella pagina «Lavora con noi»
const CV_ESTENSIONI = /\.(pdf|doc|docx)$/i;
const TEMPO_MINIMO = 3000; // un modulo compilato in meno di 3 secondi è un programma, non una persona

const LINGUE = { it: 'italiano', en: 'inglese', de: 'tedesco' };
const ALLOGGI = {
  mirto: 'Casa mobile Mirto',
  giglio: 'Casa mobile Giglio',
  'sunset-comfort': 'Casa mobile Sunset Comfort',
  'sunset-comfort-plus': 'Casa mobile Sunset Comfort Plus',
  fenicottero: 'Casa mobile Fenicottero',
  'fenicottero-plus': 'Casa mobile Fenicottero Plus',
  'tenda-safari': 'Tenda Lodge Safari',
  'tenda-oasi': 'Tenda Lodge Oasi',
};
const MEZZI = {
  tenda: 'Tenda piccola',
  'tenda-grande': 'Tenda familiare',
  roulotte: 'Roulotte',
  camper: 'Camper',
  'camper-grande': 'Camper grande',
};

// Da dove possono arrivare i moduli: il dominio, l'anteprima su Vercel e,
// per le prove, gli indirizzi in ORIGINI_EXTRA separati da virgola.
const ORIGINI = new Set([
  'https://www.senarrubia.com',
  'https://senarrubia.com',
  ...(process.env.ORIGINI_EXTRA || '').split(',').map(s => s.trim()).filter(Boolean),
]);
const ANTEPRIME = /^https:\/\/senarrubia(-[a-z0-9-]+)?\.vercel\.app$/;

const risposta = (stato, corpo) => Response.json(corpo, { status: stato });

const testo = (dati, nome, massimo = 200) =>
  String(dati.get(nome) || '').replace(/\r/g, '').trim().slice(0, massimo);
const riga = valore => valore.replace(/\s+/g, ' '); // per oggetto e intestazioni: niente a capo
const emailValida = email => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

function data(iso) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso);
  return m ? `${m[3]}/${m[2]}/${m[1]}` : '';
}

function notti(arrivo, partenza) {
  const n = Math.round((Date.parse(partenza) - Date.parse(arrivo)) / 86400000);
  return Number.isFinite(n) && n > 0 ? n : 0;
}

function preventivo(dati, persona) {
  const cerco = testo(dati, 'cerco');
  const arrivo = testo(dati, 'arrivo'), partenza = testo(dati, 'partenza');
  if (!['alloggio', 'piazzola'].includes(cerco) || !data(arrivo) || !data(partenza) || !notti(arrivo, partenza)) {
    return null;
  }
  const adulti = Math.min(Math.max(Number(testo(dati, 'adulti')) || 1, 1), 20);
  const eta = testo(dati, 'eta').split(',').map(s => s.trim()).filter(s => /^\d{1,2}$/.test(s)).slice(0, 10);
  const n = notti(arrivo, partenza);

  let soggiorno;
  if (cerco === 'alloggio') {
    soggiorno = `Alloggio: ${ALLOGGI[testo(dati, 'alloggio')] || 'non lo sa ancora'}`;
  } else {
    const mezzo = MEZZI[testo(dati, 'mezzo')] || 'non indicato';
    const lunghezza = testo(dati, 'lunghezza', 10).replace('.', ',');
    soggiorno = `Piazzola, con: ${mezzo}${/^\d{1,2}(,\d{1,2})?$/.test(lunghezza) ? ` (${lunghezza} m)` : ''}`;
  }

  const righe = [
    `Nuova richiesta di preventivo dal sito (pagina in ${persona.lingua}).`,
    '',
    soggiorno,
    `Arrivo: ${data(arrivo)}`,
    `Partenza: ${data(partenza)} (${n} ${n === 1 ? 'notte' : 'notti'})`,
    `Adulti: ${adulti}`,
    `Bambini: ${eta.length}${eta.length ? ` (età: ${eta.join(', ')})` : ''}`,
    `Animali: ${dati.get('animali') === 'si' ? 'sì' : 'no'}`,
    '',
    ...persona.righe,
  ];
  return {
    oggetto: `Richiesta di preventivo · ${persona.nome} · ${data(arrivo)} – ${data(partenza)}`,
    righe,
    allegati: [],
  };
}

async function candidatura(dati, persona) {
  const ruoli = testo(dati, 'ruoli', 500);
  const mesi = testo(dati, 'mesi', 200);
  const cv = dati.get('cv');
  if (!cv || typeof cv === 'string' || !cv.size) return null;
  if (cv.size > CV_MASSIMO || !CV_ESTENSIONI.test(cv.name)) return null;
  const righe = [
    `Nuova candidatura dal sito (pagina in ${persona.lingua}).`,
    '',
    `Ruoli: ${ruoli || 'non indicati'}`,
    `Disponibilità: ${mesi || 'non indicata'}`,
    '',
    ...persona.righe,
    '',
    'Il CV è allegato.',
  ];
  return {
    oggetto: `Candidatura · ${persona.nome}${ruoli ? ` · ${ruoli}` : ''}`,
    righe,
    allegati: [{ filename: riga(cv.name).slice(0, 120), content: Buffer.from(await cv.arrayBuffer()) }],
  };
}

export default {
  async fetch(request) {
    if (request.method !== 'POST') return risposta(405, { ok: false });
    const origine = request.headers.get('origin') || '';
    if (!ORIGINI.has(origine) && !ANTEPRIME.test(origine)) return risposta(403, { ok: false });
    if (!process.env.SMTP_PASSWORD) {
      console.error('Manca la variabile SMTP_PASSWORD su Vercel: i moduli non partono.');
      return risposta(500, { ok: false });
    }

    let dati;
    try {
      dati = await request.formData();
    } catch {
      return risposta(400, { ok: false });
    }

    // Trappole per i programmi che riempiono i moduli: fingiamo che sia andata bene,
    // ma lo scriviamo nei log di Vercel. Il campo nascosto ha un nome che il
    // riempimento automatico dei browser non dovrebbe riconoscere.
    if (testo(dati, 'lascia_vuoto')) {
      console.warn('Modulo ignorato: campo nascosto compilato.');
      return risposta(200, { ok: true });
    }
    if (Number(testo(dati, 'tempo')) < TEMPO_MINIMO) {
      console.warn(`Modulo ignorato: inviato dopo ${Number(testo(dati, 'tempo')) || 0} ms dall'apertura della pagina.`);
      return risposta(200, { ok: true });
    }

    const tipo = testo(dati, 'modulo');
    const nome = riga(testo(dati, 'nome', 100)), cognome = riga(testo(dati, 'cognome', 100));
    const email = riga(testo(dati, 'email', 200)), telefono = riga(testo(dati, 'telefono', 50));
    if (!DESTINATARI[tipo] || !nome || !cognome || !emailValida(email) || dati.get('privacy') !== 'si') {
      console.warn('Modulo rifiutato: campi obbligatori mancanti o non validi.');
      return risposta(400, { ok: false });
    }
    const messaggio = testo(dati, 'messaggio', 5000);
    const persona = {
      nome: `${nome} ${cognome}`,
      lingua: LINGUE[testo(dati, 'lingua')] || 'italiano',
      righe: [
        `Nome: ${nome} ${cognome}`,
        `Email: ${email}`,
        `Telefono: ${telefono || 'non indicato'}`,
        ...(messaggio ? ['', 'Messaggio:', messaggio] : []),
        '',
        'Consenso privacy: dato.',
      ],
    };

    const mail = tipo === 'preventivo' ? preventivo(dati, persona) : await candidatura(dati, persona);
    if (!mail) {
      console.warn(`Modulo rifiutato: dati del ${tipo} non validi.`);
      return risposta(400, { ok: false });
    }
    mail.righe.push('', `Per rispondere basta «Rispondi»: la risposta va direttamente a ${email}.`);

    try {
      const posta = nodemailer.createTransport({
        host: POSTA.host,
        port: POSTA.port,
        secure: POSTA.port === 465,
        auth: { user: POSTA.utente, pass: process.env.SMTP_PASSWORD },
        connectionTimeout: 10000,
        greetingTimeout: 10000,
        socketTimeout: 20000,
      });
      const inviata = await posta.sendMail({
        from: { name: "Sito S'Ena Arrubia", address: POSTA.utente },
        to: DESTINATARI[tipo],
        replyTo: { name: persona.nome, address: email },
        subject: riga(mail.oggetto),
        text: mail.righe.join('\n'),
        attachments: mail.allegati,
      });
      console.log(`Modulo ${tipo} spedito a ${DESTINATARI[tipo]}: ${inviata.response}`);
      return risposta(200, { ok: true });
    } catch (errore) {
      console.error('Invio non riuscito:', errore && errore.message);
      return risposta(502, { ok: false });
    }
  },
};
