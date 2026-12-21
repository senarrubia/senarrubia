"""FAQ del sito: genera faq.html e il blocco FAQ della pagina Piazzole.
Fonte: faq-aggiornate.md del 16 dicembre 2026.
Si modificano SOLO i testi qui sotto, poi:  python3 genera-faq.py
Sintassi nei testi: [testo](link) = link."""
import re, html, pathlib

QUI = pathlib.Path(__file__).parent
WA, TEL, MAIL = 'https://wa.me/393456191288', 'tel:+390783809011', 'mailto:booking@senarrubia.com'

FAQ = [
 ('prenotazione', 'Prenotazione e prezzi', 'casa-mobile', [
  ('Quando apre il campeggio S’Ena Arrubia nel 2027?', 'La stagione 2027 parte il 13 maggio e prosegue fino al 3 ottobre. Le date esatte di apertura e chiusura sono sempre aggiornate in home, insieme alle offerte della stagione.'),
  ('Come posso prenotare una casa mobile o una piazzola?', 'Puoi prenotare online dal pulsante [Verifica disponibilità](@motore), scegliendo date e numero di ospiti. Se preferisci, scrivici su WhatsApp al [+39 345 6191288](https://wa.me/393456191288), chiama il [+39 0783 809011](tel:+390783809011) o manda una email a [booking@senarrubia.com](mailto:booking@senarrubia.com).'),
  ('Conviene prenotare dal sito ufficiale?', 'Sì. Sul sito ufficiale hai la miglior tariffa garantita, le offerte riservate e puoi parlare direttamente con noi per qualsiasi richiesta.'),
  ('Ci sono offerte per chi prenota in anticipo o in bassa stagione?', 'Sì. Periodi e condizioni aggiornati sono nella pagina [Offerte](offerte).'),
  ('Che differenza c’è tra tariffa Standard e non rimborsabile?', 'Con la tariffa Standard puoi cancellare gratuitamente fino a 30 giorni prima dell’arrivo. La tariffa non rimborsabile è più conveniente, ma in caso di cancellazione il pagamento non viene rimborsato. Le condizioni della tariffa scelta sono visibili prima di confermare la prenotazione.'),
  ('Cosa è compreso nel prezzo?', 'Per tutti gli ospiti è compreso l’accesso a piscina, parco giochi, campi sportivi e a tutti gli spazi comuni del campeggio. Cosa include ogni alloggio lo trovi nella pagina [Alloggi](alloggi#t-incl), alla voce “Cosa è compreso, e cosa no”.'),
  ('C’è la tassa di soggiorno?', 'No, non c’è tassa di soggiorno.'),
 ]),
 ('arrivo', 'Arrivo, partenza e regole', 'reception', [
  ('A che ora si arriva e si parte?', 'Negli alloggi l’arrivo è previsto dalle 16:30 alle 20:00 e la partenza entro le 10:30. In piazzola puoi arrivare durante l’orario di apertura della reception e partire entro le 12:00. Tutti i dettagli sono in [Info utili](info-utili), nella sezione [Arrivo e partenza](info-utili#arrivo).'),
  ('Posso lasciare l’alloggio più tardi?', 'Sì, negli alloggi è possibile usufruire del late check-out in base alla disponibilità. Chiedilo in reception il giorno prima della partenza: potrai trattenerti fino alle 18:00 con un supplemento di 30 €.'),
  ('Cosa succede se arrivo in ritardo?', 'Avvisaci entro l’orario di chiusura della reception (20:00), per telefono o su WhatsApp, così potremo organizzarci. Se prevedi di arrivare più tardi delle 20:00, è necessario accordarsi in anticipo con la reception.\n\nIn caso di mancata presentazione (no-show), l’alloggio sarà tenuto a disposizione fino alle 12:00 del giorno successivo alla data prenotata. Se entro tale termine non ti presenti, la prenotazione verrà annullata.'),
  ('Cosa serve all’arrivo?', 'È necessario presentare un documento d’identità valido per ogni persona: la registrazione di tutti gli ospiti è obbligatoria per legge. Riceverai un braccialetto da tenere per tutto il soggiorno, che ti consente di entrare e uscire dalla struttura. Per gli alloggi è prevista una cauzione di 100 €, da versare in contanti o con carta di credito. In caso di pagamento con carta, viene effettuata una preautorizzazione, che sarà sbloccata alla partenza. Se la versi in contanti, ti verrà restituita alla partenza.'),
  ('Si può girare in auto nel campeggio?', 'No. All’interno del campeggio non si circola in auto: per garantire la sicurezza e la tranquillità di tutti gli ospiti, e in particolare dei bambini, che possono così muoversi liberamente in tutta la struttura. L’auto può entrare solo per scaricare all’arrivo e caricare alla partenza, a passo d’uomo. Per la spesa più grande, ricorda che durante il soggiorno l’auto non può entrare in campeggio: puoi lasciarla nel parcheggio e portare la spesa a piedi o con un carrello. Durante il soggiorno ci si sposta a piedi o in bicicletta. Tutti i dettagli sono in [Info utili](info-utili), nella sezione [Auto e circolazione](info-utili#auto).'),
  ('Dove si parcheggia l’auto?', 'Durante il soggiorno l’auto non può essere parcheggiata accanto all’alloggio o in piazzola: va lasciata nel parcheggio interno o in quello all’ingresso del campeggio.'),
 ]),
 ('alloggi', 'Alloggi', 'tenda-lodge', [
  ('Gli alloggi hanno l’aria condizionata?', 'Tutte le case mobili dispongono di aria condizionata, mentre le Tende Lodge ne sono prive. Per un uso responsabile dell’energia, l’aria condizionata non può essere tenuta accesa quando nessuno è presente all’interno dell’alloggio.'),
  ('È presente la TV negli alloggi?', 'La TV è presente solamente nelle case mobili Fenicottero e Fenicottero Plus.'),
  ('Qual è la differenza tra casa mobile e Tenda Lodge?', 'La differenza principale sta nei materiali e nel livello di isolamento, termico e acustico. La casa mobile è un vero e proprio mini-appartamento, con pareti rigide e coibentate e aria condizionata: ideale per chi cerca comfort, riservatezza e tranquillità. La Tenda Lodge è una soluzione glamping con pavimento in legno, telaio rigido e pareti in robusto tessuto o tela: perfetta per chi ama lo spirito del campeggio senza rinunciare alla comodità, e vuole vivere la natura da vicino, con i suoi suoni e la sua atmosfera. Trovi i dettagli di ogni alloggio nella pagina [Alloggi](alloggi).'),
  ('Posso cambiare alloggio durante il soggiorno?', 'Sì, se c’è disponibilità. Paghi l’eventuale differenza di tariffa più 40 € per le pulizie.'),
  ('Posso scegliere l’alloggio?', 'Sì, in fase di prenotazione puoi scegliere la tipologia di alloggio che preferisci. Non è invece possibile scegliere uno specifico alloggio. Questo vale anche per chi prenota più alloggi insieme: non garantiamo che siano vicini, anche se prenotati nello stesso momento o a nome della stessa persona. L’assegnazione dipende sempre dalla disponibilità.'),
 ]),
 ('piazzole', 'Piazzole', 'camper-roulotte', [
  ('Quali misure di piazzola ci sono?', 'Le piazzole sono di tre misure (S, M e L), da scegliere in base all’ingombro della tua sistemazione: dalla tenda piccola al camper di oltre 8 metri. Nella pagina [Piazzole](piazzole) trovi la misura più adatta al tuo modo di viaggiare.'),
  ('Le piazzole hanno la corrente elettrica?', 'Alcune piazzole sono servite da corrente elettrica, altre no. Dove è disponibile, l’allaccio è a 220 V e 6 ampere. Per collegarti alla colonnina devi avere un cavo con presa industriale: la distanza massima tra la colonnina e la piazzola è di 25 metri. Si collega un apparecchio per presa, con cavi sistemati in modo da non ostruire i passaggi.'),
  ('Le piazzole sono all’ombra?', 'Sì, quasi tutte le piazzole si trovano all’ombra dei pini, con fondo sabbioso. Sono distribuite in diverse zone del campeggio, come indicato nella pagina [Mappa](mappa).'),
  ('Quali servizi ci sono per chi viaggia in camper/roulotte o tenda?', 'Il campeggio dispone di un camper service con carico dell’acqua, scarico delle acque grigie e svuotamento del WC chimico. In diversi punti del campeggio sono inoltre a disposizione punti acqua. Nei due blocchi di servizi igienici le docce calde sono gratuite e sono disponibili lavelli per le stoviglie. Sono presenti anche una lavanderia e una zona stenditoio.'),
  ('Posso scegliere la piazzola?', 'Non è possibile scegliere una piazzola specifica: viene assegnata da noi in base alla disponibilità, e all’arrivo ti accompagniamo. Quando chiedi il preventivo, indicaci date, mezzo e preferenze: faremo il possibile per accontentarti.'),
  ('C’è un soggiorno minimo in piazzola?', 'In alcuni periodi, come Ferragosto, può essere richiesto un soggiorno minimo. Per una sola notte non si può prenotare, ma puoi arrivare direttamente, in base alla disponibilità.'),
 ]),
 ('servizi', 'Servizi, piscina e animazione', 'piscina', [
  ('C’è un ristorante nel campeggio?', 'Sì, c’è un ristorante pizzeria con cucina tradizionale e prodotti locali: piatti di terra e di mare, e pizze. Sono disponibili anche opzioni vegetariane e vegane. Il locale ha una sala interna climatizzata e un’ampia veranda esterna. Per maggiori informazioni visita la pagina [Servizi](servizi), nella sezione [Ristorante e Pizzeria](servizi#ristorante).'),
  ('Posso usufruire della mezza pensione?', 'No, non offriamo il servizio di mezza pensione. Tuttavia il nostro ristorante ha un menu molto vario, con piatti per ogni fascia di prezzo, così puoi scegliere liberamente cosa mangiare e quanto spendere.'),
  ('Si può fare la spesa senza uscire dal campeggio?', 'Sì, all’interno del campeggio c’è un piccolo minimarket per le necessità quotidiane, dove trovi pane, frutta, formaggi, prodotti di base e articoli per l’igiene. Per una spesa più grande ci sono supermercati a pochi chilometri dal campeggio.'),
  ('C’è una lavanderia in campeggio?', 'Sì, è presente una lavanderia attrezzata con lavatrici e asciugatrici a gettoni, affiancata da una comoda zona stenditoio.\n\nI gettoni possono essere acquistati direttamente alla reception. Per il lavaggio è necessario munirsi di detersivo, disponibile anche presso il minimarket interno.'),
  ('C’è il Wi-Fi?', 'Sì, per tutti gli ospiti è disponibile il Wi-Fi gratuito nell’area del bar e del chiosco della piscina. Nelle case mobili Fenicottero e Fenicottero Plus è disponibile anche un Wi-Fi privato.'),
  ('Il campeggio ha la piscina?', 'Sì, c’è una piscina semiolimpionica all’aperto, di 25 × 10 metri, compresa nella tariffa. Nei periodi di animazione si svolgono anche attività come acquagym e balli a ritmo di musica. Orari e regole sono in [Info utili](info-utili), nella sezione [Piscina](info-utili#piscina).'),
  ('C’è l’animazione per bambini?', 'Sì, nei mesi di luglio e agosto c’è il miniclub per i bambini dai 6 anni, con giochi e attività. La sera ci sono spettacoli e serate a tema nell’area spettacoli, davanti alla piscina. C’è anche il parco giochi, riservato ai bambini sotto i 12 anni.'),
 ]),
 ('cane', 'Vacanza con il cane', 'area-cani', [
  ('Posso portare il cane al campeggio S’Ena Arrubia?', 'Sì, il cane è il benvenuto sia negli alloggi sia in piazzola. Negli alloggi non può salire su letti e divani né essere lasciato da solo all’interno. Tutte le verande hanno il cancelletto di sicurezza, così può stare fuori con te in tutta tranquillità.'),
  ('C’è una spiaggia per cani vicino al campeggio?', 'Sì, c’è una Dog Beach, con una doccia per cani all’uscita. Nel cuore del campeggio c’è anche una Dog Area recintata e all’ombra.'),
  ('Dove non può entrare il cane?', 'Il cane non può entrare nei servizi igienici comuni, nell’area della piscina e al solarium. Le regole complete sono in [Info utili](info-utili), alla sezione [Animali](info-utili#animali).'),
  ('Ci sono costi o limiti per il cane?', 'Le condizioni per gli animali, compresi eventuali supplementi, sono indicate al momento della prenotazione. Il cane deve avere il microchip e il libretto veterinario, che possono essere richiesti in caso di controllo da parte delle autorità competenti. Senza la documentazione, l’ingresso può essere negato.'),
 ]),
 ('dintorni', 'Mare, posizione e dintorni', 'bird-watching', [
  ('Quanto dista il mare dal campeggio?', 'Il mare è a pochi passi: basta attraversare la pineta per arrivare alla lunga spiaggia di sabbia di Marina di Arborea, proprio davanti al campeggio. Sulla spiaggia c’è anche un tratto riservato ai cani. Dall’alloggio più lontano sono circa 400 metri.'),
  ('Ci sono lettini e ombrelloni in spiaggia?', 'No, la spiaggia davanti al campeggio è libera e non attrezzata: non c’è un servizio di noleggio di lettini e ombrelloni. Puoi portare i tuoi da casa e vivere il mare in piena libertà, sulla lunga spiaggia di sabbia di Marina di Arborea.'),
  ('Dove si trova il campeggio S’Ena Arrubia?', 'Siamo in Strada 29 Ovest ad Arborea, in provincia di Oristano, sulla costa ovest della Sardegna. Il campeggio si estende in una fitta pineta che conduce direttamente al mare. È situato a ridosso dell’omonimo stagno, un’oasi protetta nota per la presenza dei fenicotteri rosa e di numerose altre specie.'),
  ('Come si arriva al campeggio?', 'Si arriva facilmente in auto, moto, camper o bicicletta: imposta il navigatore su Strada 29 Ovest, Arborea (OR). Non è invece raggiungibile con i mezzi pubblici.'),
  ('Cosa si può vedere vicino al campeggio?', 'A piedi, tra i sentieri nel verde, raggiungi l’Oasi di S’Ena Arrubia, con lo stagno dei fenicotteri. Non distante arrivi anche nel Sinis, sulla Costa Verde e a Oristano, tra spiagge, natura e siti archeologici.\n\nSe ami la bici, vicino al campeggio passa la nuova Ciclovia della Sardegna, con l’itinerario Barumini-Oristano: un modo lento e sostenibile per scoprire il territorio, tra campagne, stagni e coste.'),
  ('Il campeggio è adatto alle famiglie con bambini?', 'Sì, è pensato per far vivere ai bambini una vacanza libera e sicura. Il campeggio è senza auto: ci si sposta a piedi o in bicicletta, così i bambini possono muoversi in tranquillità in tutta la struttura. Per i più piccoli c’è il parco giochi, riservato ai bambini sotto i 12 anni. Nei mesi di luglio e agosto c’è il miniclub per i bambini dai 6 anni, con giochi e attività, e la sera spettacoli e serate a tema per tutta la famiglia. C’è poi la piscina e, a pochi passi, il mare: il fondale scende gradualmente, e permette ai bambini di giocare in sicurezza sul bagnasciuga. Tutti gli alloggi hanno una veranda con cancelletto di sicurezza, comoda anche per chi viaggia con bambini piccoli.'),
  ('Ci sono zanzare in campeggio?', 'Come in ogni pineta vicino a una zona umida, può capitare di incontrare qualche zanzara, soprattutto all’imbrunire. Per questo, sia nell’oasi, da parte degli enti competenti, sia all’interno del campeggio vengono svolti regolari interventi di disinfestazione, così puoi goderti l’estate all’aria aperta in tranquillità. Per le serate più umide, un repellente è un utile alleato. Naturalmente non possiamo prevedere fenomeni straordinari legati a piogge o ad altre condizioni atmosferiche sfavorevoli, che in alcuni periodi possono far aumentare la presenza di zanzare.'),
  ('Cosa sono le “alghe” e le palle che si vedono in spiaggia?', 'La maggior parte di ciò che si accumula sulla riva non sono alghe, ma foglie di posidonia (Posidonia oceanica), una vera e propria pianta marina tipica del Mediterraneo. È il mare stesso a portarla a riva dopo le mareggiate, spesso insieme ad alcune alghe vere e alle caratteristiche “palle di mare” (chiamate egagropili), agglomerati sferici creati dal movimento delle onde che intrecciano le fibre della pianta.\n\nTrovare questi elementi in spiaggia è un ottimo segno: indica che il mare è in salute. Depositandosi sulla riva, le foglie di posidonia formano un cuscinetto naturale che protegge il litorale dall’erosione, attutendo la forza delle onde. La Posidonia oceanica è una specie protetta e tutelata per legge, ed è proprio per questo motivo che non viene rimossa.'),
 ]),
]

PIU = '<svg class="ic" aria-hidden="true"><use href="assets/icone/sistemazione.svg#piu"/></svg>'

def testo(s):
    def link(m):
        t, h = m.group(1), m.group(2)
        if h == '@motore': return '<a data-motore href="#" target="_blank" rel="noopener">%s</a>' % t
        est = ' target="_blank" rel="noopener"' if h.startswith('https://wa.me') else ''
        return '<a href="%s"%s>%s</a>' % (h, est, t)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, s)

def domande(lista, ind='        '):
    def corpo(r):
        return ''.join('<p>%s</p>' % testo(p.strip()) for p in r.split('\n\n') if p.strip())
    return '\n'.join('%s<details class="esteso faq"><summary>%s %s</summary><div class="esteso__testo">%s</div></details>' % (ind, d, PIU, corpo(r)) for d, r in lista)

# ------------------------------------------------------------ faq.html
indice = '\n'.join('      <a href="#%s"><img src="assets/icone/%s.svg" alt="">%s</a>' % (i, ic, t) for i, t, ic, _ in FAQ)
gruppi = '\n\n'.join('''      <section class="regola" id="%s" aria-labelledby="t-%s">
        <div class="regola__testa"><img src="assets/icone/%s.svg" alt=""><div><h2 id="t-%s">%s</h2></div></div>
        <div class="faq-lista">
%s
        </div>
      </section>''' % (i, i, ic, i, t, domande(l)) for i, t, ic, l in FAQ)

pagina = '''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script src="js/consenso.js"></script>
<title>Domande frequenti · S'Ena Arrubia Camping Village</title>
<meta name="description" content="Le domande frequenti sul campeggio S’Ena Arrubia: prenotazione e prezzi, arrivo e partenza, alloggi, piazzole, servizi, vacanza con il cane, mare e dintorni.">
<meta name="robots" content="noindex">
<!-- BOZZA V2 · GENERATA da genera-faq.py: non modificare qui, modifica i testi nello script.
     Testi da faq-aggiornate.md, 16/12/2026. -->
<link rel="icon" href="assets/brand/pittogramma-ufficiale.svg">
<link rel="stylesheet" href="assets/css/tokens.css">
<link rel="stylesheet" href="assets/css/sito.css">
<link rel="stylesheet" href="css/v2.css">
</head>
<body class="pagina-chiara">
<div data-testata></div>

<main>
  <section class="contenitore" style="padding-top:calc(var(--testata-h) + 36px);padding-bottom:clamp(40px,5vw,64px)">
    <nav class="briciole" aria-label="Sei qui" style="color:var(--se-fg-muted)"><a href="./">Home</a><span aria-hidden="true">/</span><span>Domande frequenti</span></nav>
    <p class="occhiello">Domande frequenti</p>
    <h1 class="titolo-xl" data-righe style="margin-bottom:12px">Tutto quello che ci chiedete, <em>in un posto solo</em></h1>
    <p class="sotto-titolo">Non trovi la risposta? Scrivici su <a href="%(WA)s" target="_blank" rel="noopener">WhatsApp</a> o chiamaci al <a href="%(TEL)s">+39 0783 809011</a>.</p>
  </section>

  <div class="contenitore regole-layout" style="padding-bottom:clamp(80px,10vw,140px)">
    <nav class="indice" aria-label="Argomenti" id="indice">
%(indice)s
    </nav>

    <div>
%(gruppi)s
    </div>
  </div>
</main>

<div data-piede></div>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/SplitText.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="js/catalogo.js"></script>
<script src="js/dati.js"></script>
<script src="js/sito.js"></script>
<script>
(function () {
  document.querySelectorAll('[data-motore]').forEach(a => { a.href = MOTORE.link(); });
  // indice: evidenzia l'argomento in vista, scorrimento morbido (come Info utili)
  const voci = [...document.querySelectorAll('#indice a')];
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) voci.forEach(a => a.classList.toggle('is-attivo', a.hash === '#' + e.target.id)); }), { rootMargin: '-30%% 0px -60%% 0px' });
  document.querySelectorAll('.regola').forEach(s => io.observe(s));
  voci.forEach(a => a.addEventListener('click', e => { if (!window.lenis) return; e.preventDefault(); lenis.scrollTo(a.hash, { offset: -110 }); history.replaceState(null, '', a.hash); }));
  document.querySelectorAll('details').forEach(d => d.addEventListener('toggle', () => window.ScrollTrigger?.refresh()));
  if (location.hash && window.lenis) setTimeout(() => lenis.scrollTo(location.hash, { offset: -110, immediate: true }), 300);
})();
</script>
</body>
</html>
''' % dict(WA=WA, TEL=TEL, indice=indice, gruppi=gruppi)
(QUI / 'faq.html').write_text(pagina)

# ------------------------------------------------------------ blocco in piazzole.html («Compare anche in: Piazzole»)
p = QUI / 'piazzole.html'; t = p.read_text()
blocco = '''  <!-- FAQ:INIZIO · generato da genera-faq.py -->
  <section class="sezione" aria-labelledby="t-faq-piaz">
    <div class="contenitore faq-blocco">
      <div>
        <p class="occhiello">Domande frequenti</p>
        <h2 class="titolo-l" id="t-faq-piaz" data-righe>Le domande <em>sulle piazzole</em></h2>
        <a class="link-freccia" href="faq">Tutte le domande frequenti <svg class="ic"><use href="assets/icone/sistemazione.svg#freccia"/></svg></a>
      </div>
      <div class="faq-lista">
%s
      </div>
    </div>
  </section>
  <!-- FAQ:FINE -->
''' % domande([l for i, _, _, l in FAQ if i == 'piazzole'][0])
if '<!-- FAQ:INIZIO' in t:
    t = re.sub(r'  <!-- FAQ:INIZIO.*?<!-- FAQ:FINE -->\n', lambda m: blocco, t, flags=re.S)
else:
    t = t.replace('  <section class="sezione sezione--cotto" aria-labelledby="t-prev">', blocco + '\n  <section class="sezione sezione--cotto" aria-labelledby="t-prev">', 1)
p.write_text(t)
print('faq.html + blocco piazzole:', sum(len(l) for *_, l in FAQ), 'domande')
