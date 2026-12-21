# S'Ena Arrubia Camping Village — sito (consegna per lo sviluppo)

Prototipo navigabile del nuovo senarrubia.com, a cura di DROP. È il riferimento per layout, componenti,
contenuti e comportamento: va portato sulla piattaforma definitiva (CMS / tema) mantenendo il risultato visivo.

Anteprima online: https://alessiogranella.github.io/senarrubia-sito-bozza/v2/
Design system (token, componenti, icone, regole del marchio): https://alessiogranella.github.io/senarrubia-design-system/
— il sorgente completo è nella cartella `design-system/` (vedi sotto).

## Come aprirlo

HTML, CSS e JavaScript statici, senza build. Serve un server locale (le icone in `assets/icone/sistemazione.svg`
sono richiamate con `<use href>` e non funzionano aprendo i file con doppio clic):

```
cd senarrubia-sito
npx serve
# poi http://localhost:3000
```

`npx serve` legge `serve.json` e risponde agli indirizzi senza `.html` (per esempio `/alloggi`). `python3 -m http.server` quei indirizzi non li risolve.

Librerie da CDN (jsDelivr): GSAP 3.13 (con ScrollTrigger, SplitText, Flip) e Lenis 1.1.13.
Tutte le animazioni rispettano `prefers-reduced-motion`.

## Pagine

| File | Contenuto |
|---|---|
| `index.html` | Home: hero con stagione e offerte a rotazione, barra di prenotazione, alloggi, piazzole, «Prima di partire» |
| `alloggi.html` | Elenco con filtro (tipologia, ospiti, dotazioni), ordine, vista confronto, scheda in breve («i»), cassetto date → motore |
| `casa-mobile-mirto.html` | Scheda alloggio completa con pianta interattiva (fatta a mano) |
| `casa-mobile-giglio.html`, `casa-mobile-sunset-comfort.html`, `casa-mobile-sunset-comfort-plus.html`, `casa-mobile-fenicottero.html`, `casa-mobile-fenicottero-plus.html`, `tenda-lodge-safari.html`, `tenda-lodge-oasi.html` | Schede alloggio generate da `genera-schede.py`, con pianta interattiva |
| `piazzole.html` | Piazzole S/M/L, «Con cosa viaggi?», zone sulla mappa, domande frequenti sulle piazzole |
| `servizi.html` | Ristorante e pizzeria, bar, minimarket e bazar, chiosco in piscina, piscina, animazione con le serate, sport, rimando al Pet |
| `pet.html` | Accoglienza degli animali (voce Pet del menu) |
| `mappa.html` | Mappa A3 ufficiale con zone e servizi attivabili |
| `info-utili.html` | Regolamenti per tema, testo completo apribile, PDF |
| `faq.html` | Domande frequenti (generata da `genera-faq.py`; testi ancora in approvazione dalla struttura) |
| `offerte.html` | Offerte con la barra della stagione |
| `lavora-con-noi.html` | Candidatura spontanea con invio CV |
| `richiedi-preventivo.html` | Modulo per il preventivo: alloggio o piazzola (con mezzo e lunghezza), date, ospiti con l’età dei bambini, animali, contatti. Dalle schede arriva con l’alloggio già scelto (`?alloggio=mirto`), dalle Piazzole con la piazzola (`?soggiorno=piazzola`) |

La voce di menu Dove siamo porta alla sezione in home.

## Struttura

```
assets/css/tokens.css   token del design system (--se-*), font Raleway
assets/css/sito.css     componenti base (testata, bottoni, chip, card, form, piede…)
css/v2.css              componenti aggiuntivi delle pagine (stagione, mappa, compreso, cassetti…)
assets/font/            Raleway variabile (licenza SIL OFL)
assets/brand/           logo, pittogramma, sole (SVG ufficiali)
assets/icone/           icone servizi della mappa A3 + sprite dotazioni `sistemazione.svg`
assets/foto/            JPG originali (non pubblicati); le pagine usano assets/foto/web/
assets/foto/condivisione/  foto 1200 × 630 per le anteprime dei link (Open Graph)
assets/video/           video della hero
img/mappa.jpg           originale della mappa; le pagine usano img/web/
js/consenso.js          banner dei cookie e informative di iubenda: primo script nell'head di ogni pagina
js/dati.js              TUTTI i contenuti variabili (vedi sotto)
js/foto-web.js          elenco delle versioni WebP
js/foto-tag.js          scrive il tag delle foto negli script
js/sito.js              testata, piede, animazioni comuni a tutte le pagine
js/filtro.js            filtro della pagina Alloggi
js/scheda.js            comportamento delle schede alloggio
js/v2.js                blocchi ripetuti (compreso/non compreso, condizioni, documenti)
js/mappa.js             coordinate di zone e servizi sulla mappa (in % dell'immagine)
genera-schede.py        genera le 7 schede alloggio: i testi sono lì dentro
ottimizza-foto.py       crea le versioni WebP e aggiorna il manifest
foto-condivisione.py    crea le foto delle anteprime dei link dalla voce "condivisione" di lingue/config.json
piante.py               piante degli alloggi (SVG), ridisegnate dalle planimetrie della struttura
genera-faq.py           genera faq.html e il blocco FAQ di piazzole.html: i testi sono lì dentro
documentazione/         integrazione col motore di prenotazione
design-system/          design system completo (sorgente), vedi la sezione dedicata
vercel.json             indirizzi puliti e reindirizzamenti dal sito vecchio
api/modulo.mjs          funzione di Vercel che spedisce i moduli via email (vedi «Moduli e invio email»)
js/invio.js             invio dei moduli dal browser alla funzione
.vercelignore           file di lavoro che restano su GitHub ma non vengono pubblicati
robots.txt              accesso libero ai motori di ricerca e indirizzo di sitemap.xml
```

Testata e piede non sono nell'HTML: li scrive `js/sito.js` su ogni pagina (array `VOCI` per il menu).

## Contenuti: `js/dati.js`

Ogni contenuto che cambia nel tempo sta in un solo file, letto da tutte le pagine. Sulla piattaforma definitiva
conviene trasformarlo in campi gestibili dal cliente (custom post type / campi personalizzati o simili):

- `ALLOGGI` — gli 8 alloggi: nome, tipo, posti, m², camere, letti, bagno, dotazioni (`tratti`), foto, pagina, ID sul motore
- `STAGIONE` — date di apertura e chiusura
- `COMPRESO` / `ESCLUSO` — cosa è incluso nella tariffa
- `CONDIZIONI` — condizioni di prenotazione
- `PIAZZOLE`, `ZONE` — misure e zone del campeggio
- `OFFERTE` — offerte con periodo di validità
- `DOCUMENTI` — PDF scaricabili

`.vuoto-dato` (il trattino al posto di un numero) resta finché non arriva il dato.
`daConfermare` non disegna più un bordo, e le note `.nota-bozza` non sono più in pagina.

## Prenotazioni: motore MyGuestCare (Mycomp)

Il motore resta quello attuale su `booking.senarrubia.com`; il sito ci si collega solo con un link (GET), costruito
da `MOTORE.link()` in `js/dati.js`. Parametri principali:

```
https://booking.senarrubia.com/.eshop?idcliente=senaarrubia&idvendor=1&orderBy=2&fast=1&invcart=1
  &arrivo=gg/mm/aaaa&partenza=gg/mm/aaaa&stanze=1&adulti1=N&bambini1=N&etabambino1{k}=ETÀ
  &lang=1|2|3|4|5   (it, en, fr, de, es)
```

Per aprire il motore con un alloggio in cima ai risultati si aggiungono
`&act=result-strutture&alltratt=1&noFilterUnit=1&productsel=ID` (funziona solo con le date).
L'alloggio viene messo per primo ma gli altri restano visibili: il motore non ha un filtro esclusivo.

ID sul motore: Mirto 71 · Fenicottero 91 · Fenicottero Plus 94 · Sunset Comfort 50 · Sunset Comfort Plus 56 ·
Tenda Lodge Oasi 5 · Tenda Lodge Safari 105 · ACSI 39 · Tenda S/M/L 119/121/123 · Camper S/M/L 125/127/129 ·
Roulotte S/M/L 131/133/135. La Casa mobile Giglio non ha ancora un ID (`motore: null`): il suo modulo apre il motore
senza metterla in cima.

Nelle pagine i moduli di prenotazione usano `data-prenota="<id>"`. Il link «Richiedi un preventivo» porta a
`https://www.senarrubia.com/richiesta-disponibilita/`, da mantenere o rifare sul nuovo sito.

In `documentazione/integrazione-myguestcare/`: specifiche in PDF (`DROP_Integrazione_MyGuestCare_specifiche.pdf`,
stesso contenuto di `report.html`) e un componente barra di prenotazione autonomo (`booking-bar.html`).

## Schede alloggio

Le 7 schede diverse dalla Mirto si rigenerano con `python3 genera-schede.py` (Python 3, nessuna dipendenza;
le piante arrivano da `piante.py`). Allo stesso modo `python3 genera-faq.py` rigenera le FAQ.
Non modificare a mano gli HTML generati: ogni modifica va negli script. Sulla piattaforma definitiva le 8 schede
diventano un unico modello alimentato dai dati.

## Foto

Gli originali sono i JPG in `assets/foto/`: sRGB, lato lungo al massimo 2400 px, nome `camping-village-sena-arrubia-….jpg`. Le pagine non li usano. Usano le versioni WebP in `assets/foto/web/`.

Per aggiungere o sostituire una foto:

1. Metti il JPG in `assets/foto/`.
2. Lancia `python3 ottimizza-foto.py`. Crea le versioni WebP e aggiorna `assets/foto/web/manifest.json` e `js/foto-web.js`. Non ingrandisce: se l'originale è più stretto di una misura, quella versione resta alla larghezza dell'originale.
3. Nel codice l'immagine si scrive con `img_web()` nei generatori Python o con `fotoWeb()` negli script. Mai un `<img src="….jpg">` scritto a mano. In una pagina scritta a mano, come la Mirto, il tag lo produce `img_web()` e si incolla nell'HTML.
4. Se la foto è in una scheda alloggio generata, rigenera con `python3 genera-schede.py`.

Aperture, pannelli e Dove può stare il cane non hanno `srcset`: si carica il file più grande. Anche la lightbox apre il file più grande disponibile.

La foto grande del mosaico, la foto grande dei servizi, Dove siamo e la foto delle piazzole hanno il `srcset` per il telefono. Sotto la soglia del telefono il valore è la larghezza mostrata lì; sul computer è abbastanza alto da far scegliere sempre il file più grande.

Gli altri riquadri usano le versioni ridotte: le quattro foto piccole del mosaico, la foto piccola dei servizi, le gallerie, le porte, Motivo e Motivo largo, gli spazi del cane, le foto di «Com'è fatta», la mini-mappa, le card della home, «Potrebbero piacerti», le card del filtro e la miniatura del confronto. Il `sizes` è almeno la larghezza della foto mostrata, in pixel CSS, arrotondata per eccesso. Solo soglie `(max-width: …px)` con valori in px o vw. Niente `max()`, `min()`, `calc()` né `vh`: con quelle funzioni Chrome ignora `sizes` e scarica il file più grande.

La mappa parte da `img/mappa.jpg`. Lo stesso script scrive le versioni in `img/web/`.

## Lingue

Le pagine inglesi stanno in `en/`, quelle tedesche in `de/`. Non si modificano a mano: le scrive `lingue.py` dalle pagine italiane e dai cataloghi `lingue/en.json` e `lingue/de.json`. Gli indirizzi delle tre lingue stanno in `lingue/config.json`.

Quando cambia un testo italiano:

1. Se il testo sta in una scheda alloggio o nelle FAQ, lancia prima `python3 genera-schede.py` e `python3 genera-faq.py`.
2. `python3 lingue.py estrai` aggiorna il catalogo. Le traduzioni già scritte restano; le frasi nuove o cambiate restano da tradurre.
3. Traduci i testi nuovi in `lingue/en.json` e `lingue/de.json` seguendo `lingue/GLOSSARIO.md`.
4. `python3 lingue.py costruisci` riscrive le pagine in `en/` e `de/`, i cataloghi letti dagli script e `sitemap.xml`.

`costruisci` scrive anche, nel blocco LINGUE di ogni pagina, i tag delle anteprime dei link (titolo e descrizione della pagina, foto della voce `condivisione` in `lingue/config.json`) e, nella home, i dati strutturati del campeggio (voce `campeggio`). Una pagina nuova ha bisogno della sua voce `condivisione`: il nome di una foto in `assets/foto/`, senza estensione. Poi si lancia `python3 foto-condivisione.py`.

Quando la proprietà o il personale decidono un termine, aggiungilo al glossario con la data.

Per cambiare un indirizzo si modifica il percorso di quella pagina in `lingue/config.json` (le chiavi `it`, `en` e `de`), poi si lancia `python3 lingue.py costruisci`. Lo script aggiorna anche la tabella in `js/catalogo.js`.

## Moduli e invio email

«Richiedi un preventivo» e «Lavora con noi» mandano i dati a `api/modulo.mjs`, una funzione di Vercel che li spedisce via email con la casella `sito@senarrubia.com` (server `mail.senarrubia.com`, porta 465, sull’hosting ITroom):

- i preventivi arrivano a booking@senarrubia.com, le candidature con il CV allegato a candidature@senarrubia.com;
- il mittente è «Sito S'Ena Arrubia», e «Rispondi» scrive direttamente alla persona che ha compilato il modulo;
- il CV può pesare al massimo 4 MB, perché Vercel accetta richieste fino a 4,5 MB;
- contro lo spam: la funzione accetta solo richieste dal sito (dominio e anteprime su Vercel), ignora i moduli con il campo nascosto `lascia_vuoto` compilato e quelli inviati meno di 3 secondi dopo l’apertura della pagina. Ogni invio, e ogni modulo ignorato, è scritto nei log della funzione su Vercel.

La password della casella **non è nel codice**: va inserita su Vercel, in Settings → Environment Variables, con il nome `SMTP_PASSWORD`. Se manca, i moduli mostrano il messaggio di errore e nei log di Vercel compare «Manca la variabile SMTP_PASSWORD». `package.json` serve solo a installare `nodemailer` per questa funzione: le pagine restano statiche.

Sull’anteprima di GitHub Pages i moduli non possono partire (lì non ci sono funzioni) e mostrano il messaggio di errore.

## Prima della pubblicazione

- Togliere `<meta name="robots" content="noindex">` da tutte le pagine (c'è perché l'anteprima è pubblica)
- Moduli: controllare che su Vercel ci sia la variabile `SMTP_PASSWORD` anche in Production (vedi «Moduli e invio email») e fare una prova di invio da tutti e due i moduli
- Privacy e cookie: banner, privacy e cookie policy sono quelli iubenda del sito precedente, una policy per lingua (`js/consenso.js`); nel piè di pagina c'è il link per riaprire le scelte sui cookie. I testi descrivono ancora il sito vecchio: vanno aggiornati dal pannello di iubenda (moduli con invio via email, CV, hosting su Vercel, Tag Manager). Quando arriva Tag Manager, `js/consenso.js` resta il primo script dell'head
- Reindirizzamenti dai vecchi indirizzi: sono in `vercel.json`. Manca il PDF del manifesto (R)esisto, in attesa della proprietà
- Revisione del personale del camping sul file `da-rivedere.csv`
- Sostituire i segnaposto in attesa della struttura:
  - date di apertura 2027 (ora 14 maggio – 4 ottobre, dalle offerte 2026) e offerte 2027
  - misure delle piazzole S, M, L e soglia di lunghezza dei camper
  - zona e distanze di ogni zona e di ogni alloggio da spiaggia, piscina, servizi, ristorante (la Mirto ora è d'esempio in zona 300)
  - Casa mobile Giglio: ID sul motore, zona, m² (26, ricavati dalla pianta), foto di camera, cameretta e bagno
  - PDF: regolamento pet, regolamento e orari piscina, calendario raccolta differenziata
  - calendario delle serate 2027 (pagina Servizi)
  - testi delle FAQ: in approvazione dalla struttura

## Design system (`design-system/`)

Il sorgente della libreria del marchio, la stessa pubblicata online. Il sito usa gli stessi componenti:
nel design system hanno il prefisso `se-` (es. `.se-btn`, `.se-card`), nel prototipo no (es. `.btn`, `.card`).

- `DESIGN.md` — il manuale: colori, tipografia, spazi, uso del logo, fotografia, componenti
- `src/styles/colors_and_type.css` — token CSS (stessi di `assets/css/tokens.css`)
- `src/styles/components.css` — componenti CSS con prefisso `se-`
- `src/tokens.ts` — token in TypeScript
- `src/components/` — componenti React (Bottone, Etichetta, Logo, Prenota, SchedaSistemazione, icone…)
- `src/motore.ts` — `linkMotore()`, la stessa costruzione del link al motore di `js/dati.js`
- `public/brand/` — loghi, icone, font, foto in tutti i formati

Per vederlo in locale (Node 18+):

```
cd design-system
npm install
npm run dev      # http://localhost:5173
npm run build    # sito statico in dist/
```

## Regole di marchio da rispettare

- Font: Raleway per tutto il sito (Signika solo dentro il logo, non va usata nei testi)
- Colori: solo i token `--se-*` di `tokens.css`; unica eccezione i 4 colori delle zone, presi dalla legenda della mappa A3
- Il pretitolo (`.occhiello`) ha davanti il sole del logo
- Logo e pittogramma: solo i file in `assets/brand/`, senza modificarli
