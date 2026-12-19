"""Catalogo dei testi e costruzione delle pagine inglesi e tedesche.

Uso:
  python3 lingue.py estrai
  python3 lingue.py costruisci
  python3 lingue.py costruisci --prova
  python3 lingue.py numeri

estrai legge le pagine elencate in lingue/config.json e le frasi t() degli
script, e aggiorna lingue/en.json e lingue/de.json. La chiave è il testo
italiano, il valore la traduzione. I testi già tradotti restano. Quelli nuovi
entrano vuoti. Quelli che non compaiono più restano nel file e vengono solo
segnalati. Dalle frasi degli script scrive anche js/catalogo-en.js e
js/catalogo-de.js, senza i testi che stanno già nell’HTML.
Prima di leggere, rilancia i generatori: se l’unica differenza è il blocco
LINGUE o data-radice, ripristina le pagine. L’ordine di lavoro è sempre
generatori, poi costruisci.

costruisci scrive en/ e de/ a partire dalle pagine italiane, aggiunge il blocco
LINGUE e data-radice anche in italiano, e scrive sitemap.xml. Il blocco LINGUE
ha canonical e hreflang, le anteprime dei link (Open Graph: titolo e
descrizione della pagina tradotta, foto della voce "condivisione" di
lingue/config.json, fatta da foto-condivisione.py) e, solo nella home, i dati
strutturati del campeggio presi dalla voce "campeggio" di lingue/config.json.
Sulle pagine inglesi e tedesche aggiunge lo script della lingua, subito dopo
js/catalogo.js. Con --prova le traduzioni mancanti nell’HTML restano in
italiano tra ⟦IT: …⟧. Negli script, se la traduzione manca, t() restituisce
la frase italiana.

In una frase restano solo i tag di formattazione: em, strong, b, i, u, small,
br, a. Span, svg, img e ogni altro elemento sono un confine: il testo prima e
dopo si traduce a parte. Gli elementi con data-stagione diventano {{nome}}.
costruisci rifiuta una traduzione già compilata se tag, href o segnaposto
{{…}} non sono gli stessi dell’italiano, nello stesso ordine. Span entra nel
controllo solo perché una frase degli script lo usa.

numeri confronta, in ogni traduzione già compilata, i numeri con quelli
dell’italiano: prezzi, orari, date, persone, metri, percentuali. Il formato
può cambiare (€30 e 30 €, 36.4 e 36,4, 13 May e 13. Mai). Un orario resta
nel formato 24 ore, con i due punti (16:30). Un’ora intera senza minuti
nell’italiano («alle 18») vale come la stessa ora con :00 («18:00»).
«19.30» e «19:30» sono la stessa ora. In «4 zampe» il 4 può diventare
«four-legged friend» o «Vierbeiner». Il telefono del ristorante può avere
il +39 davanti. Elenca le frasi che non tornano e non si ferma.
Nelle pagine inglesi ogni decimale usa il punto (36.4, 17.5), anche i
numeri che non passano dal catalogo. In tedesco resta la virgola. numeri
segnala le pagine inglesi in cui resta un decimale con la virgola. Le
migliaia in inglese (120,000) non contano.
"""
import difflib
import html as html_lib
import json
import re
import subprocess
import sys
import unicodedata
from decimal import Decimal
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

QUI = Path(__file__).parent
CONFIG = QUI / 'lingue' / 'config.json'
FORMATTAZIONE = {'em', 'strong', 'b', 'i', 'u', 'small', 'br', 'a'}
SALTA = {'script', 'style', 'noscript'}
VUOTI = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
TELEFONO = re.compile(r'\+?\d[\d\s().-]{5,}\d$')
CORTE = {'a', 'e', 'è', 'é', 'i', 'o'}
EMAIL = re.compile(r'[^\s@]+@[^\s@]+\.[^\s@]+$')
PERCORSO = re.compile(r'(https?:|mailto:|tel:)\S+$|[\w./-]+\.(?:html|jpg|jpeg|png|webp|svg|pdf|mp4|css|js)$', re.I)


class Nodo:
    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = attrs
        self.figli = []
        self.inizio = None
        self.fine_tag = None
        self.fine_el = None
        self.attr_pos = {}


class Testo(str):
    """Testo decodificato, con l’intervallo nel sorgente."""

    def __new__(cls, valore, inizio, fine):
        obj = str.__new__(cls, valore)
        obj.inizio = inizio
        obj.fine = fine
        return obj


class Albero(HTMLParser):
    def __init__(self, raw=None):
        super().__init__(convert_charrefs=True)
        self.raw = raw
        self.righe = [0]
        if raw:
            for i, c in enumerate(raw):
                if c == '\n':
                    self.righe.append(i + 1)
        self.radice = Nodo('documento', {})
        self.pila = [self.radice]

    def assoluta(self):
        linea, col = self.getpos()
        return self.righe[linea - 1] + col

    def fine_tag(self, inizio):
        raw = self.raw
        i = inizio
        quote = None
        while i < len(raw):
            c = raw[i]
            if quote:
                if c == quote:
                    quote = None
            elif c in '"\'':
                quote = c
            elif c == '>':
                return i + 1
            i += 1
        raise SystemExit('tag senza chiusura')

    def posizioni_attributi(self, inizio, fine):
        raw = self.raw
        i = inizio + 1
        while i < fine and raw[i] not in ' \t\n\r/>':
            i += 1
        trovati = {}
        while i < fine:
            while i < fine and raw[i] in ' \t\n\r/':
                i += 1
            if i >= fine or raw[i] == '>':
                break
            ns = i
            while i < fine and raw[i] not in ' \t\n\r=/>':
                i += 1
            nome = raw[ns:i].lower()
            while i < fine and raw[i] in ' \t\n\r':
                i += 1
            if i < fine and raw[i] == '=':
                i += 1
                while i < fine and raw[i] in ' \t\n\r':
                    i += 1
                if i < fine and raw[i] in '"\'':
                    quote = raw[i]
                    i += 1
                    vs = i
                    while i < fine and raw[i] != quote:
                        i += 1
                    trovati[nome] = (vs, i, quote)
                    i += 1
                else:
                    vs = i
                    while i < fine and raw[i] not in ' \t\n\r>':
                        i += 1
                    trovati[nome] = (vs, i, '')
            else:
                trovati[nome] = None
        return trovati

    def handle_starttag(self, tag, attrs):
        nodo = Nodo(tag, {k: (v if v is not None else '') for k, v in attrs})
        if self.raw is not None:
            inizio = self.assoluta()
            if self.raw[inizio] != '<':
                raise SystemExit(f'posizione del tag {tag} inattesa')
            fine = self.fine_tag(inizio)
            nodo.inizio = inizio
            nodo.fine_tag = fine
            nodo.attr_pos = self.posizioni_attributi(inizio, fine)
            if tag in VUOTI:
                nodo.fine_el = fine
        self.pila[-1].figli.append(nodo)
        if tag not in VUOTI:
            self.pila.append(nodo)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        fine = None
        if self.raw is not None:
            inizio = self.assoluta()
            fine = self.fine_tag(inizio)
        for i in range(len(self.pila) - 1, 0, -1):
            if self.pila[i].tag == tag:
                if fine is not None:
                    self.pila[i].fine_el = fine
                del self.pila[i:]
                return

    def fine_dato(self, inizio, data):
        raw = self.raw
        contenitore = self.pila[-1].tag
        if contenitore in ('script', 'style'):
            candidati = [raw.find(f'</{contenitore}', inizio), raw.find(f'</{contenitore.upper()}', inizio)]
            candidati = [i for i in candidati if i >= 0]
            fine = min(candidati) if candidati else len(raw)
            if html_lib.unescape(raw[inizio:fine]) == data:
                return fine
        fine = raw.find('<', inizio)
        if fine < 0:
            fine = len(raw)
        if html_lib.unescape(raw[inizio:fine]) == data:
            return fine
        i = inizio
        n = len(raw)
        while i <= n:
            pezzo = raw[inizio:i]
            if html_lib.unescape(pezzo) == data:
                j = pezzo.rfind('&')
                coda = pezzo[j + 1:] if j >= 0 else ''
                aperta = j >= 0 and ';' not in pezzo[j:] and (coda == '' or coda.startswith('#') or coda.isalpha())
                if not aperta:
                    return i
            i += 1
        raise SystemExit('testo non allineato al sorgente: ' + data[:40])

    def handle_data(self, data):
        if self.raw is None:
            self.pila[-1].figli.append(data)
            return
        inizio = self.assoluta()
        fine = self.fine_dato(inizio, data)
        self.pila[-1].figli.append(Testo(data, inizio, fine))


def spazio(testo):
    return re.sub(r'\s+', ' ', testo)


def semplice(testo):
    testo = re.sub(r'<[^>]+>', '', testo)
    testo = re.sub(r'\{\{[^}]+\}\}', '', testo)
    return spazio(testo).strip()


def lettera(carattere):
    return unicodedata.category(carattere).startswith('L')


def ha_parola(testo):
    """Almeno due lettere di fila. «m²» e «i» non contano; «minuti» e «Sì» sì."""
    n = 0
    for carattere in semplice(testo):
        if lettera(carattere):
            n += 1
            if n >= 2:
                return True
        else:
            n = 0
    return False


def solo_contatto(testo):
    t = semplice(testo)
    if not t:
        return True
    if EMAIL.fullmatch(t) or TELEFONO.fullmatch(t) or PERCORSO.fullmatch(t):
        return True
    return False


def tieni(testo, *, esatto=False):
    if not esatto:
        testo = spazio(testo).strip()
    if not testo or not ha_parola(testo) or solo_contatto(testo):
        return None
    return testo


def stagione(nodo):
    return nodo.attrs.get('data-stagione', '')


def ha_contenuto(nodo):
    if stagione(nodo) or nodo.tag == 'br':
        return True
    for figlio in nodo.figli:
        if isinstance(figlio, str) and spazio(figlio).strip():
            return True
        if not isinstance(figlio, str) and ha_contenuto(figlio):
            return True
    return False


def inline(nodo):
    if stagione(nodo):
        return True
    if nodo.tag not in FORMATTAZIONE:
        return False
    # Un <i> o <b> vuoto è un segnaposto grafico, non formattazione del testo.
    if nodo.tag != 'br' and not ha_contenuto(nodo):
        return False
    for figlio in nodo.figli:
        if not isinstance(figlio, str) and not inline(figlio):
            return False
    return True


def serializza(nodo):
    nome = stagione(nodo)
    if nome:
        return '{{' + nome + '}}'
    if nodo.tag == 'br':
        return '<br>'
    interno = ''.join(spazio(f) if isinstance(f, str) else serializza(f) for f in nodo.figli)
    if nodo.tag == 'a':
        href = html_lib.escape(nodo.attrs.get('href', ''), quote=True)
        return f'<a href="{href}">{interno}</a>'
    return f'<{nodo.tag}>{interno}</{nodo.tag}>'


def attributi(nodo, destinazione):
    for nome in ('alt', 'title', 'aria-label', 'placeholder'):
        valore = tieni(nodo.attrs.get(nome, ''))
        if valore:
            destinazione.append(valore)
    if nodo.tag == 'meta' and nodo.attrs.get('name') == 'description':
        valore = tieni(nodo.attrs.get('content', ''))
        if valore:
            destinazione.append(valore)
    suffisso = nodo.attrs.get('data-suffisso', '')
    if suffisso and ha_parola(suffisso):
        destinazione.append(suffisso)


def attributi_dentro(nodo, destinazione):
    attributi(nodo, destinazione)
    for figlio in nodo.figli:
        if not isinstance(figlio, str):
            attributi_dentro(figlio, destinazione)


def visita(nodo):
    if nodo.tag in SALTA:
        return []
    trovati = []
    attributi(nodo, trovati)
    buffer = []

    def chiudi():
        frase = tieni(''.join(buffer))
        buffer.clear()
        if frase:
            trovati.append(frase)

    for figlio in nodo.figli:
        if isinstance(figlio, str):
            buffer.append(spazio(figlio))
        elif inline(figlio):
            attributi_dentro(figlio, trovati)
            buffer.append(serializza(figlio))
        else:
            chiudi()
            trovati.extend(visita(figlio))
    chiudi()
    return trovati


def pagine():
    config = json.loads(CONFIG.read_text(encoding='utf-8'))
    return [(id_, voce['file']) for id_, voce in config['pagine'].items()]


def conta_parole(testo):
    n = 0
    lettere = []

    def chiudi():
        nonlocal n
        if len(lettere) >= 2 or (len(lettere) == 1 and lettere[0].casefold() in CORTE):
            n += 1
        lettere.clear()

    for carattere in semplice(testo):
        if lettera(carattere):
            lettere.append(carattere)
        elif carattere in "'’" and lettere:
            continue
        else:
            chiudi()
    chiudi()
    return n


def carica(percorso):
    if not percorso.exists():
        return {}
    dati = json.loads(percorso.read_text(encoding='utf-8'))
    if not isinstance(dati, dict):
        raise SystemExit(f'{percorso.name} non è un oggetto JSON')
    return {k: v if isinstance(v, str) else '' for k, v in dati.items()}


def scrivi(percorso, dati):
    percorso.write_text(json.dumps(dati, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def unisci(vecchio, ordine, presenti):
    nuovo = {}
    for chiave in vecchio:
        if chiave in presenti:
            nuovo[chiave] = vecchio[chiave]
    for chiave in ordine:
        if chiave not in nuovo:
            nuovo[chiave] = vecchio.get(chiave, '')
    assenti = []
    for chiave in vecchio:
        if chiave not in presenti:
            nuovo[chiave] = vecchio[chiave]
            assenti.append(chiave)
    return nuovo, assenti


PAGINE_GENERATE = [
    'casa-mobile-giglio.html',
    'casa-mobile-sunset-comfort.html',
    'casa-mobile-sunset-comfort-plus.html',
    'casa-mobile-fenicottero.html',
    'casa-mobile-fenicottero-plus.html',
    'tenda-lodge-safari.html',
    'tenda-lodge-oasi.html',
    'faq.html',
    'piazzole.html',
]
BLOCCO_RE = re.compile(r'<!-- LINGUE:INIZIO -->.*?<!-- LINGUE:FINE -->\n?', re.S)
RADICE_RE = re.compile(r'\sdata-radice="[^"]*"')
LIBERI = {
    'href', 'src', 'srcset', 'poster', 'action', 'alt', 'title', 'aria-label',
    'placeholder', 'data-suffisso', 'lang', 'data-radice',
}


def senza_meta_lingua(testo):
    """Toglie ciò che i generatori non conoscono: blocco LINGUE e data-radice."""
    return RADICE_RE.sub('', BLOCCO_RE.sub('', testo))


def controllo_generatori():
    """I generatori riscrivono le schede, le faq e il blocco faq delle piazzole.
    Il blocco LINGUE e data-radice spariscono: non è un errore, si ripristinano.
    Una differenza vera ferma estrai."""
    prima = {nome: (QUI / nome).read_text(encoding='utf-8') for nome in PAGINE_GENERATE}
    subprocess.run([sys.executable, 'genera-schede.py'], cwd=QUI, check=True)
    subprocess.run([sys.executable, 'genera-faq.py'], cwd=QUI, check=True)
    diversi = []
    for nome, vecchio in prima.items():
        nuovo = (QUI / nome).read_text(encoding='utf-8')
        if senza_meta_lingua(vecchio) != senza_meta_lingua(nuovo):
            diversi.append((nome, vecchio, nuovo))
        elif vecchio != nuovo:
            (QUI / nome).write_text(vecchio, encoding='utf-8')
    if diversi:
        print('I generatori hanno cambiato queste pagine, oltre al blocco LINGUE:', file=sys.stderr)
        for nome, vecchio, nuovo in diversi:
            print(f'  {nome}', file=sys.stderr)
            diff = difflib.unified_diff(
                senza_meta_lingua(vecchio).splitlines(),
                senza_meta_lingua(nuovo).splitlines(),
                fromfile=nome, tofile=nome, lineterm='', n=1,
            )
            for i, riga in enumerate(diff):
                if i >= 60:
                    print('  ...', file=sys.stderr)
                    break
                print(riga, file=sys.stderr)
        sys.exit(1)


def url_assoluto(sito, percorso):
    sito = sito.rstrip('/')
    if percorso == '/':
        return sito + '/'
    return sito + percorso


TITOLO_RE = re.compile(r'<title>(.*?)</title>', re.S)
DESCRIZIONE_RE = re.compile(r'<meta\s+name="description"\s+content="([^"]*)"')


def attributo(testo):
    """Testo semplice dentro un attributo tra virgolette doppie."""
    return testo.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')


def foto_condivisione(config, voce):
    nome = voce['condivisione']
    percorso = QUI / 'assets' / 'foto' / 'condivisione' / f'{nome}.jpg'
    if not percorso.exists():
        raise SystemExit(f'Manca {percorso.relative_to(QUI)}: lancia python3 foto-condivisione.py')
    return url_assoluto(config['sito'], f'/assets/foto/condivisione/{nome}.jpg')


def dati_campeggio(config, voce, lingua, descrizione, immagine):
    """Dati strutturati della home (schema.org Campground) per Google."""
    campeggio = config['campeggio']
    dati = {
        '@context': 'https://schema.org',
        '@type': 'Campground',
        '@id': url_assoluto(config['sito'], '/') + '#campeggio',
        'name': campeggio['nome'],
        'url': url_assoluto(config['sito'], voce[lingua]),
        'description': descrizione,
        'image': immagine,
        'telephone': campeggio['telefono'],
        'email': campeggio['email'],
        'address': {
            '@type': 'PostalAddress',
            'streetAddress': campeggio['via'],
            'postalCode': campeggio['cap'],
            'addressLocality': campeggio['comune'],
            'addressRegion': campeggio['provincia'],
            'addressCountry': campeggio['paese'],
        },
        'hasMap': campeggio['mappa'],
        'sameAs': campeggio['social'],
        'vatID': campeggio['partita_iva'],
        'petsAllowed': campeggio['animali'],
    }
    testo = json.dumps(dati, ensure_ascii=False, indent=2).replace('</', '<\\/')
    return f'<script type="application/ld+json">\n{testo}\n</script>'


def blocco_lingue(config, id_, voce, lingua, testo):
    """Canonical, hreflang e anteprime dei link (Open Graph) della pagina già
    tradotta. Nella home anche i dati strutturati del campeggio."""
    sito = config['sito']
    righe = [
        '<!-- LINGUE:INIZIO -->',
        f'<link rel="canonical" href="{url_assoluto(sito, voce[lingua])}">',
    ]
    for codice in ('it', 'en', 'de'):
        righe.append(f'<link rel="alternate" hreflang="{codice}" href="{url_assoluto(sito, voce[codice])}">')
    righe.append(
        f'<link rel="alternate" hreflang="x-default" href="{url_assoluto(sito, voce[config["x-default"]])}">'
    )
    titolo = TITOLO_RE.search(testo)
    descrizione = DESCRIZIONE_RE.search(testo)
    if not titolo or not descrizione:
        raise SystemExit(f'{voce["file"]} ({lingua}): manca il title o la meta description')
    titolo = html_lib.unescape(spazio(titolo.group(1)).strip())
    descrizione = html_lib.unescape(descrizione.group(1))
    immagine = foto_condivisione(config, voce)
    righe += [
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{attributo(config["campeggio"]["nome"])}">',
        f'<meta property="og:title" content="{attributo(titolo)}">',
        f'<meta property="og:description" content="{attributo(descrizione)}">',
        f'<meta property="og:url" content="{url_assoluto(sito, voce[lingua])}">',
        f'<meta property="og:image" content="{immagine}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:locale" content="{config["lingue"][lingua]["locale"]}">',
    ]
    for codice in ('it', 'en', 'de'):
        if codice != lingua:
            righe.append(f'<meta property="og:locale:alternate" content="{config["lingue"][codice]["locale"]}">')
    righe.append('<meta name="twitter:card" content="summary_large_image">')
    if id_ == 'index':
        righe.append(dati_campeggio(config, voce, lingua, descrizione, immagine))
    righe.append('<!-- LINGUE:FINE -->')
    return '\n'.join(righe) + '\n'


def metti_blocco(testo, blocco):
    testo = BLOCCO_RE.sub('', testo)
    ancora = re.search(r'<meta\s+name="description"[^>]*>\n?', testo)
    if not ancora:
        ancora = re.search(r'<meta\s+charset[^>]*>\n?', testo)
    if not ancora:
        raise SystemExit('non trovo dove inserire il blocco LINGUE')
    return testo[:ancora.end()] + blocco + testo[ancora.end():]


def file_tradotto(percorso):
    rel = percorso.strip('/')
    if not rel:
        return QUI / 'index.html'
    if '/' not in rel:
        return QUI / rel / 'index.html'
    return QUI / f'{rel}.html'


def normalizza_pagina(path):
    path = path.strip()
    if path in ('', '.', './'):
        return ''
    if path.startswith('./'):
        path = path[2:]
    if path.endswith('.html'):
        path = path[:-5]
    if path in ('', 'index'):
        return ''
    return path


def indice_pagine(config):
    indice = {}
    for id_, voce in config['pagine'].items():
        slug = '' if voce['it'] == '/' else voce['it'].lstrip('/')
        indice[slug] = id_
    return indice


def link_pagina(id_, config, lingua, query, fragment):
    percorso = config['pagine'][id_][lingua]
    base = '../' if percorso == '/' else '../' + percorso.lstrip('/')
    if query:
        base += '?' + query
    if fragment:
        base += '#' + fragment
    return base


def converti_url(valore, lingua, indice, config):
    if not valore or valore.startswith(('#', '?', 'mailto:', 'tel:', 'data:', 'javascript:')):
        return None
    parti = urlsplit(valore)
    if parti.scheme in ('http', 'https'):
        if 'traghettiper.it' in parti.netloc:
            coppie = [
                (k, lingua if k == 'locale' else v)
                for k, v in parse_qsl(parti.query, keep_blank_values=True)
            ]
            return urlunsplit((parti.scheme, parti.netloc, parti.path, urlencode(coppie), parti.fragment))
        return None
    if parti.scheme or parti.netloc:
        return None
    slug = normalizza_pagina(parti.path)
    if slug in indice:
        return link_pagina(indice[slug], config, lingua, parti.query, parti.fragment)
    if parti.path.startswith(('../', '/')):
        return None
    path = parti.path[2:] if parti.path.startswith('./') else parti.path
    nuovo = '../' + path
    if parti.query:
        nuovo += '?' + parti.query
    if parti.fragment:
        nuovo += '#' + parti.fragment
    return nuovo


def converti_srcset(valore):
    def uno(parte):
        parte = parte.strip()
        if not parte:
            return parte
        pezzi = parte.split()
        url = pezzi[0]
        if not url.startswith(('http://', 'https://', 'data:', '../', '/')):
            if url.startswith('./'):
                url = url[2:]
            pezzi[0] = '../' + url
        return ' '.join(pezzi)
    return ', '.join(uno(p) for p in valore.split(','))


def escape_attr(valore, quote):
    valore = valore.replace('&', '&amp;').replace('<', '&lt;')
    if quote == '"':
        return valore.replace('"', '&quot;')
    if quote == "'":
        return valore.replace("'", '&#39;')
    return valore


def scrivi_attr(nodo, nome, valore, cambi):
    pos = nodo.attr_pos.get(nome)
    if not pos:
        return
    vs, ve, quote = pos
    cambi.append((vs, ve, escape_attr(valore, quote or '"')))


def applica_cambi(testo, cambi):
    utili = []
    for inizio, fine, nuovo in cambi:
        if testo[inizio:fine] != nuovo:
            utili.append((inizio, fine, nuovo))
    for inizio, fine, _ in sorted(utili):
        if inizio > fine:
            raise SystemExit(f'intervallo rovesciato {inizio}:{fine}')
    precedente = -1
    for inizio, fine, _ in sorted(utili):
        if inizio < precedente:
            raise SystemExit(f'sovrapposizione a {inizio}')
        precedente = fine
    for inizio, fine, nuovo in sorted(utili, reverse=True):
        testo = testo[:inizio] + nuovo + testo[fine:]
    return testo


def pezzi_inline(nodo):
    nome = stagione(nodo)
    if nome:
        return [('m', '{{' + nome + '}}', nodo.inizio, nodo.fine_el)]
    if nodo.tag == 'br':
        return [('m', '<br>', nodo.inizio, nodo.fine_el or nodo.fine_tag)]
    if nodo.tag == 'a':
        aperto = f'<a href="{html_lib.escape(nodo.attrs.get("href", ""), quote=True)}">'
    else:
        aperto = f'<{nodo.tag}>'
    pezzi = [('m', aperto, nodo.inizio, nodo.fine_tag)]
    for figlio in nodo.figli:
        if isinstance(figlio, str):
            pezzi.append(('t', figlio))
        else:
            pezzi.extend(pezzi_inline(figlio))
    pezzi.append(('m', f'</{nodo.tag}>', nodo.fine_el, nodo.fine_el))
    return pezzi


def chiave_da_pezzi(pezzi):
    buf = []
    for pezzo in pezzi:
        if pezzo[0] == 't':
            buf.append(spazio(pezzo[1]))
        else:
            buf.append(pezzo[1])
    return tieni(''.join(buf))


def tokenizza(testo, marks):
    parti = []
    i = 0
    for mark in marks:
        j = testo.find(mark, i)
        if j < 0:
            return None
        parti.append(testo[i:j])
        i = j + len(mark)
    parti.append(testo[i:])
    return parti


def raccogli(nodo):
    """Stessa sequenza di visita(), con le frasi ricostruite dai pezzi."""
    if nodo.tag in SALTA:
        return []
    trovati = []
    attributi(nodo, trovati)
    buffer = []

    def chiudi():
        if not buffer:
            return
        pezzi = []
        for figlio in buffer:
            if isinstance(figlio, str):
                pezzi.append(('t', figlio))
            else:
                pezzi.extend(pezzi_inline(figlio))
        buffer.clear()
        frase = chiave_da_pezzi(pezzi)
        if frase:
            trovati.append(frase)

    for figlio in nodo.figli:
        if isinstance(figlio, str):
            buffer.append(figlio)
        elif inline(figlio):
            attributi_dentro(figlio, trovati)
            buffer.append(figlio)
        else:
            chiudi()
            trovati.extend(raccogli(figlio))
    chiudi()
    return trovati


def risolvi(chiave, catalogo, prova):
    valore = catalogo.get(chiave, '')
    if valore:
        return valore, False
    if prova:
        return '⟦IT: ' + chiave + '⟧', True
    return chiave, True


def assegna(pezzi, traduzione, cambi):
    marks = [p for p in pezzi if p[0] == 'm']
    testi = tokenizza(traduzione, [p[1] for p in marks])
    if testi is None:
        return False
    gruppi = []
    corrente = []
    for pezzo in pezzi:
        if pezzo[0] == 't':
            corrente.append(pezzo[1])
        else:
            gruppi.append(corrente)
            corrente = []
    gruppi.append(corrente)
    if len(gruppi) != len(testi):
        return False
    for i, (gruppo, nuovo) in enumerate(zip(gruppi, testi)):
        if not nuovo and not gruppo:
            continue
        if gruppo:
            primo = gruppo[0]
            cambi.append((primo.inizio, primo.fine, html_lib.escape(nuovo, quote=False)))
            for extra in gruppo[1:]:
                cambi.append((extra.inizio, extra.fine, ''))
        else:
            pos = marks[0][2] if i == 0 else marks[i - 1][3]
            if pos is None:
                return False
            cambi.append((pos, pos, html_lib.escape(nuovo, quote=False)))
    return True


def traduci_attributi(nodo, catalogo, prova, cambi, mancanti, pagina, lingua):
    for nome in ('alt', 'title', 'aria-label', 'placeholder'):
        chiave = tieni(nodo.attrs.get(nome, ''))
        if chiave:
            scrivi_traduzione(nodo, nome, chiave, catalogo, prova, cambi, mancanti, pagina, lingua)
    if nodo.tag == 'meta' and nodo.attrs.get('name') == 'description':
        chiave = tieni(nodo.attrs.get('content', ''))
        if chiave:
            scrivi_traduzione(nodo, 'content', chiave, catalogo, prova, cambi, mancanti, pagina, lingua)
    suffisso = nodo.attrs.get('data-suffisso', '')
    if suffisso and ha_parola(suffisso):
        scrivi_traduzione(nodo, 'data-suffisso', suffisso, catalogo, prova, cambi, mancanti, pagina, lingua)


def traduci_dentro(nodo, catalogo, prova, cambi, mancanti, pagina, lingua):
    traduci_attributi(nodo, catalogo, prova, cambi, mancanti, pagina, lingua)
    for figlio in nodo.figli:
        if not isinstance(figlio, str):
            traduci_dentro(figlio, catalogo, prova, cambi, mancanti, pagina, lingua)


def scrivi_traduzione(nodo, nome, chiave, catalogo, prova, cambi, mancanti, pagina, lingua):
    nuovo, manca = risolvi(chiave, catalogo, prova)
    if manca:
        mancanti.append((pagina, lingua, chiave))
    if nuovo == nodo.attrs.get(nome, ''):
        return
    scrivi_attr(nodo, nome, nuovo, cambi)


def elabora(nodo, catalogo, prova, cambi, mancanti, errori, pagina, lingua):
    if nodo.tag in SALTA:
        return
    traduci_attributi(nodo, catalogo, prova, cambi, mancanti, pagina, lingua)
    buffer = []

    def chiudi():
        if not buffer:
            return
        pezzi = []
        for figlio in buffer:
            if isinstance(figlio, str):
                pezzi.append(('t', figlio))
            else:
                pezzi.extend(pezzi_inline(figlio))
        buffer.clear()
        chiave = chiave_da_pezzi(pezzi)
        if not chiave:
            return
        nuovo, manca = risolvi(chiave, catalogo, prova)
        if manca:
            mancanti.append((pagina, lingua, chiave))
        if nuovo == chiave or assegna(pezzi, nuovo, cambi):
            return
        breve = chiave.replace('\n', ' ')
        errori.append(f'{pagina} ({lingua}): frase non applicata: {breve[:120]}')

    for figlio in nodo.figli:
        if isinstance(figlio, str):
            buffer.append(figlio)
        elif inline(figlio):
            traduci_dentro(figlio, catalogo, prova, cambi, mancanti, pagina, lingua)
            buffer.append(figlio)
        else:
            chiudi()
            elabora(figlio, catalogo, prova, cambi, mancanti, errori, pagina, lingua)
    chiudi()


def sistema_html(nodo, lingua, sottocartella, cambi):
    if nodo.tag != 'html':
        for figlio in nodo.figli:
            if not isinstance(figlio, str):
                sistema_html(figlio, lingua, sottocartella, cambi)
        return
    radice = '../' if sottocartella else ''
    if nodo.attrs.get('lang') != lingua:
        scrivi_attr(nodo, 'lang', lingua, cambi)
    if nodo.attr_pos.get('data-radice'):
        if nodo.attrs.get('data-radice') != radice:
            scrivi_attr(nodo, 'data-radice', radice, cambi)
    else:
        cambi.append((nodo.fine_tag - 1, nodo.fine_tag - 1, f' data-radice="{radice}"'))


def riscrivi_url(nodo, lingua, indice, config, cambi):
    for nome in ('href', 'src', 'poster', 'action'):
        if nome in nodo.attrs and nodo.attr_pos.get(nome):
            nuovo = converti_url(nodo.attrs[nome], lingua, indice, config)
            if nuovo is not None and nuovo != nodo.attrs[nome]:
                scrivi_attr(nodo, nome, nuovo, cambi)
    if 'srcset' in nodo.attrs and nodo.attr_pos.get('srcset'):
        nuovo = converti_srcset(nodo.attrs['srcset'])
        if nuovo != nodo.attrs['srcset']:
            scrivi_attr(nodo, 'srcset', nuovo, cambi)
    if nodo.tag in SALTA:
        return
    for figlio in nodo.figli:
        if not isinstance(figlio, str):
            riscrivi_url(figlio, lingua, indice, config, cambi)


def catalogo_lingua(nodo):
    """Lo script della lingua lo aggiunge costruisci solo su en/ e de/."""
    if isinstance(nodo, str) or nodo.tag != 'script':
        return False
    src = nodo.attrs.get('src', '')
    return src.endswith('catalogo-en.js') or src.endswith('catalogo-de.js')


def figli_elementi(nodo):
    return [f for f in nodo.figli if not isinstance(f, str) and not catalogo_lingua(f)]


def confronta(a, b, dove, errori):
    if a.tag != b.tag:
        errori.append(f'{dove}: <{a.tag}> / <{b.tag}>')
        return
    if set(a.attrs) != set(b.attrs):
        errori.append(f'{dove}: attributi {sorted(set(a.attrs) ^ set(b.attrs))}')
    for nome in set(a.attrs) & set(b.attrs):
        if nome in LIBERI:
            continue
        if nome == 'content' and a.tag == 'meta' and a.attrs.get('name') == 'description':
            continue
        if a.attrs[nome] != b.attrs[nome]:
            errori.append(f'{dove}: {nome} diverso')
    fa, fb = figli_elementi(a), figli_elementi(b)
    if len(fa) != len(fb):
        errori.append(
            f'{dove}: {len(fa)} elementi / {len(fb)} '
            f'({[x.tag for x in fa]} / {[x.tag for x in fb]})'
        )
    for i, (x, y) in enumerate(zip(fa, fb)):
        confronta(x, y, f'{dove}/{x.tag}[{i}]', errori)


def prima_differenza(attesi, ottenuti):
    for i, (a, b) in enumerate(zip(attesi, ottenuti)):
        if a != b:
            return i, a, b
    if len(attesi) != len(ottenuti):
        return min(len(attesi), len(ottenuti)), '', ''
    return None


TAG_NOTI = {'em', 'strong', 'b', 'i', 'u', 'small', 'br', 'a', 'span'}
MARCATORE = re.compile(r'\{\{[^{}]+\}\}|</?[A-Za-z][^>]*>')


def scheletro(frase):
    """Tag di formattazione, href e segnaposto, nell’ordine in cui compaiono."""
    out = []
    for trovato in MARCATORE.finditer(frase):
        pezzo = trovato.group(0)
        if pezzo.startswith('{{'):
            out.append(pezzo)
            continue
        chiusura = pezzo.startswith('</')
        corpo = pezzo[2:-1] if chiusura else pezzo[1:-1]
        corpo = corpo.strip()
        if corpo.endswith('/'):
            corpo = corpo[:-1].strip()
            chiusura = False
        nome = corpo.split()[0].lower()
        if nome not in TAG_NOTI:
            out.append(f'<{nome}?>')
            continue
        if nome == 'br':
            out.append('<br>')
            continue
        if chiusura:
            out.append(f'</{nome}>')
            continue
        if nome == 'a':
            href = re.search(r'href\s*=\s*"([^"]*)"', pezzo, re.I)
            out.append('<a href="%s">' % (href.group(1) if href else ''))
            continue
        out.append(f'<{nome}>')
    return out


def controlla_traduzioni(cataloghi):
    for lingua, catalogo in cataloghi.items():
        for chiave, valore in catalogo.items():
            if not valore:
                continue
            attesi, ottenuti = scheletro(chiave), scheletro(valore)
            if attesi == ottenuti:
                continue
            breve = chiave.replace('\n', ' ')
            if len(breve) > 160:
                breve = breve[:157] + '...'
            raise SystemExit(
                f'{lingua}: la traduzione non combacia con «{breve}»\n'
                f'  italiano: {attesi}\n'
                f'  {lingua}: {ottenuti}'
            )


NUMERO = re.compile(
    r'(?<!\d)(?:\d{1,2}:\d{2}(?!\d)|-?\d+(?:[.,]\d+)+|-?\d+\.(?!\d)|-?\d+)'
)


def testo_numeri(frase):
    """Toglie tag e segnaposto: i numeri si leggono nel testo visibile."""
    frase = html_lib.unescape(frase)
    frase = re.sub(r'\{\{[^{}]+\}\}', ' ', frase)
    return re.sub(r'<[^>]+>', ' ', frase)


def valore_numero(token):
    """Porta un numero al valore, indipendentemente dal formato."""
    if ':' in token:
        ora, minuto = token.split(':')
        ora, minuto = int(ora), int(minuto)
        # «alle 18» e «18:00» sono la stessa ora.
        if minuto == 0:
            return ('n', Decimal(ora))
        return ('ora', ora, minuto)
    negativo = token.startswith('-')
    corpo = token[1:] if negativo else token
    if corpo.endswith('.'):
        numero = Decimal(corpo[:-1])
    elif ',' in corpo and '.' in corpo:
        if corpo.rfind(',') > corpo.rfind('.'):
            corpo = corpo.replace('.', '').replace(',', '.')
        else:
            corpo = corpo.replace(',', '')
        numero = Decimal(corpo)
    elif ',' in corpo or '.' in corpo:
        sep = ',' if ',' in corpo else '.'
        parti = corpo.split(sep)
        if all(len(parte) == 3 for parte in parti[1:]):
            numero = Decimal(''.join(parti))
        else:
            numero = Decimal(parti[0] + '.' + ''.join(parti[1:]))
    else:
        numero = Decimal(corpo)
    if negativo:
        numero = -numero
    return ('n', numero)


def numeri(frase):
    return [valore_numero(token) for token in NUMERO.findall(testo_numeri(frase))]


def mostra_numero(numero):
    if numero[0] == 'ora':
        return f'{numero[1]}:{numero[2]:02d}'
    valore = numero[1]
    if valore == valore.to_integral():
        return str(int(valore))
    return format(valore.normalize(), 'f')


def mostra_numeri(lista):
    if not lista:
        return 'nessuno'
    return ', '.join(mostra_numero(n) for n in lista)


def equipara_numeri(lista):
    """«19.30» e «19:30» sono la stessa ora."""
    pari = []
    for numero in lista:
        if numero[0] == 'n' and numero[1] == Decimal('19.30'):
            pari.append(('ora', 19, 30))
        else:
            pari.append(numero)
    return pari


def numeri_accettati(chiave, attesi, ottenuti):
    """Le differenze volute dalla revisione non sono errori."""
    attesi, ottenuti = equipara_numeri(attesi), equipara_numeri(ottenuti)
    if attesi == ottenuti:
        return True
    if '4 zampe' in chiave and ottenuti == [n for n in attesi if n != ('n', Decimal(4))]:
        return True
    if '340 972 8571' in chiave and ottenuti == [('n', Decimal(39))] + attesi:
        return True
    return False


def controlla_numeri(cataloghi):
    """Elenca le traduzioni i cui numeri non sono quelli dell’italiano."""
    righe = []
    for lingua, catalogo in cataloghi.items():
        for chiave, valore in catalogo.items():
            if not valore:
                continue
            attesi, ottenuti = numeri(chiave), numeri(valore)
            if numeri_accettati(chiave, attesi, ottenuti):
                continue
            breve = chiave.replace('\n', ' ')
            if len(breve) > 160:
                breve = breve[:157] + '...'
            righe.append(
                f'{lingua}: «{breve}»\n'
                f'  italiano: {mostra_numeri(attesi)}\n'
                f'  {lingua}: {mostra_numeri(ottenuti)}'
            )
    return righe


FUORI_TESTO = re.compile(r'<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>', re.I | re.S)
VIRGOLA_DECIMALE = re.compile(r'\d+,(\d+)')


def punti_decimali(testo):
    """Virgola decimale → punto. 120,000 resta: in inglese è un migliaio."""
    def sostituisci(trovato):
        if len(trovato.group(1)) == 3:
            return trovato.group(0)
        return trovato.group(0).replace(',', '.', 1)
    return VIRGOLA_DECIMALE.sub(sostituisci, testo)


def decimali_inglesi(testo):
    """Converte i decimali nel testo della pagina, non dentro script e style."""
    pezzi = []
    i = 0
    for trovato in FUORI_TESTO.finditer(testo):
        pezzi.append(punti_decimali(testo[i:trovato.start()]))
        pezzi.append(trovato.group(0))
        i = trovato.end()
    pezzi.append(punti_decimali(testo[i:]))
    return ''.join(pezzi)


def virgole_decimali(testo):
    pulito = FUORI_TESTO.sub(' ', testo)
    trovati = []
    for trovato in VIRGOLA_DECIMALE.finditer(pulito):
        if len(trovato.group(1)) == 3:
            continue
        if trovato.group(0) not in trovati:
            trovati.append(trovato.group(0))
    return trovati


def controlla_decimali_inglesi():
    config = json.loads(CONFIG.read_text(encoding='utf-8'))
    righe = []
    for voce in config['pagine'].values():
        percorso = file_tradotto(voce['en'])
        if not percorso.exists():
            continue
        trovati = virgole_decimali(percorso.read_text(encoding='utf-8'))
        if trovati:
            nome = percorso.relative_to(QUI).as_posix()
            righe.append(f'{nome}: {", ".join(trovati)}')
    return righe


def comando_numeri():
    cataloghi = {lingua: carica(QUI / 'lingue' / f'{lingua}.json') for lingua in ('en', 'de')}
    righe = controlla_numeri(cataloghi)
    if not righe:
        print('Numeri: tutte le traduzioni tornano')
    else:
        print(f'Numeri: {len(righe)} frasi non tornano')
        for riga in righe:
            print(riga)
    pagine = controlla_decimali_inglesi()
    if not pagine:
        print('Decimali: nelle pagine inglesi non resta nessuna virgola')
        return
    print(f'Decimali: {len(pagine)} pagine inglesi hanno una virgola')
    for riga in pagine:
        print(riga)


def costruisci(prova):
    config = json.loads(CONFIG.read_text(encoding='utf-8'))
    controlla_tabella(config)
    scrivi_cataloghi(frasi_script())
    cataloghi = {lingua: carica(QUI / 'lingue' / f'{lingua}.json') for lingua in ('en', 'de')}
    controlla_traduzioni(cataloghi)
    indice = indice_pagine(config)
    mancanti = []
    errori = []
    struttura = []
    scritte = []
    for id_, voce in config['pagine'].items():
        originale = (QUI / voce['file']).read_text(encoding='utf-8')
        base = BLOCCO_RE.sub('', originale)
        parser = Albero(base)
        parser.feed(base)
        parser.close()
        attesi = visita(parser.radice)
        ottenuti = raccogli(parser.radice)
        diff = prima_differenza(attesi, ottenuti)
        if diff:
            i, a, b = diff
            raise SystemExit(
                f'{voce["file"]}: segmentazione diversa da estrai ({i})\n'
                f'  estrai: {a[:160]!r}\n'
                f'  costruisci: {b[:160]!r}'
            )
        for lingua in ('it', 'en', 'de'):
            sottocartella = lingua != 'it'
            cambi = []
            sistema_html(parser.radice, lingua, sottocartella, cambi)
            if sottocartella:
                catalogo = cataloghi[lingua]
                elabora(parser.radice, catalogo, prova, cambi, mancanti, errori, id_, lingua)
                riscrivi_url(parser.radice, lingua, indice, config, cambi)
            testo = applica_cambi(base, cambi)
            testo = metti_blocco(testo, blocco_lingue(config, id_, voce, lingua, testo))
            if sottocartella:
                testo = aggiungi_catalogo(testo, lingua, voce['file'])
            if lingua == 'en':
                testo = decimali_inglesi(testo)
            if lingua == 'it':
                destinazione = QUI / voce['file']
            else:
                destinazione = file_tradotto(voce[lingua])
                destinazione.parent.mkdir(parents=True, exist_ok=True)
            destinazione.write_text(testo, encoding='utf-8')
            scritte.append(destinazione.relative_to(QUI).as_posix())
        # Il blocco LINGUE cambia per lingua e si scrive da qui: si confronta il resto.
        italiano = Albero()
        italiano.feed(BLOCCO_RE.sub('', (QUI / voce['file']).read_text(encoding='utf-8')))
        italiano.close()
        for lingua in ('en', 'de'):
            altro = Albero()
            altro.feed(BLOCCO_RE.sub('', file_tradotto(voce[lingua]).read_text(encoding='utf-8')))
            altro.close()
            prima = len(struttura)
            confronta(italiano.radice, altro.radice, f'{id_} {lingua}', struttura)
            if len(struttura) > prima and len(struttura) > 40:
                break
    righe = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for voce in config['pagine'].values():
        for lingua in ('it', 'en', 'de'):
            righe.append('  <url>')
            righe.append(f'    <loc>{url_assoluto(config["sito"], voce[lingua])}</loc>')
            for codice in ('it', 'en', 'de'):
                href = url_assoluto(config['sito'], voce[codice])
                righe.append(f'    <xhtml:link rel="alternate" hreflang="{codice}" href="{href}"/>')
            xd = url_assoluto(config['sito'], voce[config['x-default']])
            righe.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{xd}"/>')
            righe.append('  </url>')
    righe.append('</urlset>')
    (QUI / 'sitemap.xml').write_text('\n'.join(righe) + '\n', encoding='utf-8')

    unici = []
    visti = set()
    for _, _, chiave in mancanti:
        if chiave not in visti:
            visti.add(chiave)
            unici.append(chiave)
    print(f'Pagine scritte: {len(scritte)}')
    print(f'Traduzioni mancanti: {len(unici)} testi, {len(mancanti)} occorrenze')
    if prova:
        print('Le mancanti sono segnate con ⟦IT: …⟧')
    elif unici:
        for chiave in unici:
            breve = chiave.replace('\n', ' ')
            print(f'  {breve[:120]}')
    print(f'Struttura: {len(struttura)} differenze')
    for riga in struttura[:40]:
        print(f'  {riga}')
    if errori:
        print(f'Frasi non applicate: {len(errori)}')
        for riga in errori[:20]:
            print(f'  {riga}')
    if struttura or errori:
        sys.exit(1)


def leggi_stringa(testo, i, fine):
    """i è sulla virgoletta di apertura. Ritorna (valore, indice dopo la chiusura)."""
    q = testo[i]
    i += 1
    pezzi = []
    speciali = {'n': '\n', 'r': '\r', 't': '\t', '\\': '\\', "'": "'", '"': '"'}
    while i < fine:
        c = testo[i]
        if c == '\\' and i + 1 < fine:
            pezzi.append(speciali.get(testo[i + 1], testo[i + 1]))
            i += 2
            continue
        if c == q:
            return ''.join(pezzi), i + 1
        pezzi.append(c)
        i += 1
    return ''.join(pezzi), i


def argomenti_chiamata(testo, i, fine, frasi):
    """i è subito dopo la parentesi aperta. Raccoglie gli argomenti, le stringhe come str."""
    args = []
    while i < fine:
        while i < fine and testo[i] in ' \t\r\n':
            i += 1
        if i >= fine or testo[i] == ')':
            return args, min(i + 1, fine)
        if testo[i] in ('"', "'"):
            frase, i = leggi_stringa(testo, i, fine)
            args.append(frase)
        else:
            depth = 0
            while i < fine:
                c = testo[i]
                if c in ('"', "'"):
                    _, i = leggi_stringa(testo, i, fine)
                    continue
                if c == '`':
                    i = salta_template(testo, i + 1, fine, frasi)
                    continue
                if c == '(':
                    depth += 1
                elif c == ')':
                    if depth == 0:
                        return args, i + 1
                    depth -= 1
                elif c == ',' and depth == 0:
                    i += 1
                    break
                else:
                    i += 1
            args.append(None)
            continue
        while i < fine and testo[i] in ' \t\r\n':
            i += 1
        if i < fine and testo[i] == ',':
            i += 1
            continue
        if i < fine and testo[i] == ')':
            return args, i + 1
        return args, i
    return args, i


def salta_template(testo, i, fine, frasi):
    while i < fine:
        c = testo[i]
        if c == '\\':
            i += 2
            continue
        if c == '`':
            return i + 1
        if c == '$' and i + 1 < fine and testo[i + 1] == '{':
            i = scansiona(testo, i + 2, fine, '}', frasi)
            continue
        i += 1
    return i


def scansiona(testo, i, fine, chiudi, frasi):
    while i < fine:
        if chiudi and testo[i] == chiudi:
            return i + 1
        c = testo[i]
        if c == '/' and i + 1 < fine and testo[i + 1] == '/':
            nl = testo.find('\n', i)
            i = fine if nl < 0 or nl >= fine else nl + 1
            continue
        if c == '/' and i + 1 < fine and testo[i + 1] == '*':
            j = testo.find('*/', i + 2)
            i = fine if j < 0 or j >= fine else j + 2
            continue
        if c in ('"', "'"):
            _, i = leggi_stringa(testo, i, fine)
            continue
        if c == '`':
            i = salta_template(testo, i + 1, fine, frasi)
            continue
        nome = 'tN' if testo.startswith('tN(', i) else 't' if testo.startswith('t(', i) else ''
        if nome and not (i and (testo[i - 1].isalnum() or testo[i - 1] in '_$.')):
            args, i = argomenti_chiamata(testo, i + len(nome) + 1, fine, frasi)
            if frasi is not None:
                if nome == 't' and args and isinstance(args[0], str):
                    frasi.append(args[0])
                elif nome == 'tN':
                    frasi.extend(a for a in args if isinstance(a, str))
            continue
        i += 1
    return i


def frasi_script():
    """Le frasi passate a t() e tN() negli script e nelle pagine italiane."""
    salta = {'catalogo-en.js', 'catalogo-de.js', 'foto-web.js'}
    percorsi = [p for p in sorted((QUI / 'js').glob('*.js')) if p.name not in salta]
    percorsi += sorted(QUI.glob('*.html'))
    ordine, visti = [], set()
    for percorso in percorsi:
        frasi = []
        testo = percorso.read_text(encoding='utf-8')
        # Nell’HTML le virgolette del testo farebbero perdere le frasi degli script.
        if percorso.suffix == '.html':
            blocchi = [
                m.group(1) for m in re.finditer(r'<script\b[^>]*>(.*?)</script>', testo, re.I | re.S)
            ]
        else:
            blocchi = [testo]
        for blocco in blocchi:
            scansiona(blocco, 0, len(blocco), None, frasi)
        for frase in frasi:
            if not ha_parola(frase) or frase in visti:
                continue
            visti.add(frase)
            ordine.append(frase)
    return ordine


def controlla_tabella(config):
    testo = (QUI / 'js' / 'catalogo.js').read_text(encoding='utf-8')
    for id_, voce in config['pagine'].items():
        if f"'{id_}':" not in testo:
            raise SystemExit(f'js/catalogo.js non elenca la pagina {id_}')
        for lingua in ('it', 'en', 'de'):
            if f"'{voce[lingua]}'" not in testo:
                raise SystemExit(f'js/catalogo.js non ha l’indirizzo {voce[lingua]} ({id_})')


def scrivi_cataloghi(chiavi):
    for lingua in ('en', 'de'):
        catalogo = carica(QUI / 'lingue' / f'{lingua}.json')
        corpo = {k: catalogo.get(k, '') for k in sorted(chiavi)}
        testo = (
            '/* Generato da lingue.py. Non modificare a mano:\n'
            f'   le traduzioni si scrivono in lingue/{lingua}.json. */\n'
            'window.CATALOGO = window.CATALOGO || {};\n'
            f'window.CATALOGO.{lingua} = '
            + json.dumps(corpo, ensure_ascii=False, indent=2)
            + ';\n'
        )
        (QUI / 'js' / f'catalogo-{lingua}.js').write_text(testo, encoding='utf-8')


def aggiungi_catalogo(testo, lingua, nome):
    tag = '<script src="../js/catalogo.js"></script>'
    extra = f'<script src="../js/catalogo-{lingua}.js"></script>'
    if tag not in testo:
        raise SystemExit(f'{nome}: manca il tag di js/catalogo.js')
    if extra in testo:
        return testo
    return testo.replace(tag, tag + '\n' + extra, 1)


def estrai():
    controllo_generatori()
    controlla_tabella(json.loads(CONFIG.read_text(encoding='utf-8')))
    per_pagina = {}
    ordine = []
    visti = set()
    dove = {}
    for id_, file in pagine():
        percorso = QUI / file
        if not percorso.exists():
            raise SystemExit(f'Manca la pagina {file}')
        parser = Albero()
        parser.feed(percorso.read_text(encoding='utf-8'))
        parser.close()
        testi = visita(parser.radice)
        unici = []
        gia = set()
        for testo in testi:
            dove.setdefault(testo, set()).add(id_)
            if testo not in gia:
                gia.add(testo)
                unici.append(testo)
            if testo not in visti:
                visti.add(testo)
                ordine.append(testo)
        per_pagina[file] = unici

    script = frasi_script()
    for testo in script:
        if testo not in visti:
            visti.add(testo)
            ordine.append(testo)
    presenti = set(ordine)
    assenti = []
    for lingua in ('en', 'de'):
        percorso = QUI / 'lingue' / f'{lingua}.json'
        nuovo, mancanti = unisci(carica(percorso), ordine, presenti)
        scrivi(percorso, nuovo)
        assenti = mancanti
    scrivi_cataloghi(script)

    print('Testi per pagina')
    for file, testi in per_pagina.items():
        print(f'  {file:<36} {len(testi):4}')
    ripetuti = [(t, sorted(dove[t])) for t in ordine if t in dove and len(dove[t]) > 1]
    print(f'\nRipetuti: {len(ripetuti)} (si traducono una volta sola)')
    for testo, ids in ripetuti:
        breve = testo.replace('\n', ' ')
        if len(breve) > 90:
            breve = breve[:87] + '...'
        print(f'  {len(ids):2}  {breve}')
    parole = sum(conta_parole(t) for t in ordine)
    print(f'\nParole da tradurre: {parole}')
    print(f'Testi nel catalogo: {len(ordine)}')
    print(f'Testi negli script: {len(script)}')
    if assenti:
        print(f'\nNon più usati: {len(assenti)}')
        for testo in assenti:
            print(f'  {testo}')
    else:
        print('Non più usati: 0')


def main():
    args = sys.argv[1:]
    if args == ['estrai']:
        estrai()
    elif args == ['costruisci'] or args == ['costruisci', '--prova']:
        costruisci('--prova' in args)
    elif args == ['numeri']:
        comando_numeri()
    else:
        print('Uso: python3 lingue.py estrai | python3 lingue.py costruisci [--prova] | python3 lingue.py numeri', file=sys.stderr)
        sys.exit(2)


if __name__ == '__main__':
    main()
