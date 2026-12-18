"""Tag <img> delle versioni WebP. I nomi dei file si leggono dal manifest.

    img_web(nome, alt, sizes, lazy=True, attributi='', fetchpriority='', srcset=True)
    sizes_cover(nome, tipo, orfana=False)
    percorso(nome, massima=False)

Aperture, pannelli e «Dove può stare il cane» non hanno srcset:
src è il file più grande. La foto grande del mosaico, la foto grande
dei servizi, Dove siamo e la foto delle piazzole hanno il srcset:
sul telefono sizes è la larghezza mostrata, sul computer un valore
sopra i 1600 px così il browser sceglie sempre il file più grande.

Negli altri riquadri sizes usa solo soglie (max-width: …px) e valori
in px o vw. Niente max(), min(), calc() né vh: con quelle funzioni
Chrome ignora sizes e scarica il file più grande. Il valore è almeno
la larghezza della foto mostrata, in px CSS, nel caso più stretto.
La mini-mappa ha le stesse proporzioni della foto.

percorso(..., massima=True) è il file più grande: lo usano le lightbox.

lazy e fetchpriority sono indipendenti.
- lazy=True: loading="lazy", senza priorità.
- lazy=False: la foto è già visibile, nessun loading="lazy".
- fetchpriority='high' si aggiunge solo quando viene passato.
  Sulle schede vale solo per la foto grande del mosaico.
  Le quattro foto piccole del mosaico sono visibili ma senza priorità.
  Nella home tutte le foto restano lazy e nessuna ha priorità:
  la prima cosa visibile è il video.
"""

import html
import json
from pathlib import Path

QUI = Path(__file__).parent
MANIFEST = json.loads((QUI / 'assets' / 'foto' / 'web' / 'manifest.json').read_text(encoding='utf-8'))


def _voce(nome):
    try:
        return MANIFEST[nome]
    except KeyError:
        raise KeyError(f'foto assente dal manifest: {nome}') from None


def _scegli(voce, massima):
    versioni = voce['versioni']
    if massima:
        return versioni[-1]
    entro = [v for v in versioni if v['w'] <= 1600]
    return entro[-1] if entro else versioni[0]


def _file(voce, versione):
    return f"{voce['base']}/{versione['file']}"


def percorso(nome, massima=False):
    voce = _voce(nome)
    return _file(voce, _scegli(voce, massima))


# Niente srcset: si carica il file più grande.
GRANDI = {'apertura', 'pannello', 'dovecane'}

# Soglie in px o vw, almeno la larghezza della foto mostrata nel caso più stretto.
# Le quattro foto grandi: sul telefono la larghezza della tabella (px CSS),
# sul computer oltre 1600 px così vince sempre il file più grande.
_SIZES = {
    'mosaico_grande': '(max-width: 760px) 386px, 1700px',
    'servizi': '(max-width: 900px) 322px, 1700px',
    'dove': '(max-width: 860px) 416px, 1700px',
    'piazzole': '(max-width: 860px) 390px, 1700px',
    'mosaico_piccola': '(max-width: 760px) 100vw, 520px',
    'servizi2': '(max-width: 900px) 75vw, 500px',
    'galleria': '(max-width: 900px) 85vw, 540px',
    'galleria_orfana': '(max-width: 900px) 100vw, 360px',
    'galleria3': '(max-width: 900px) 50vw, 480px',
    'galleria3_orfana': '(max-width: 900px) 100vw, 480px',
    'porta': '(max-width: 900px) 100vw, 460px',
    'forza': '(max-width: 600px) 160vw, (max-width: 900px) 620px, 760px',
    'forza_larga': '(max-width: 900px) 160vw, 840px',
    'spazio': '(max-width: 560px) 100vw, (max-width: 900px) 50vw, 360px',
    'ambiente': '(max-width: 640px) 100vw, 240px',
    # Stesse proporzioni della mappa: cover non allarga, niente 20%.
    'posizione': '(max-width: 860px) 100vw, (max-width: 1000px) 60vw, 430px',
    'card': '(max-width: 487px) 160vw, (max-width: 899px) 720px, 1100px',
    'card-altre': '(max-width: 500px) 146vw, (max-width: 900px) 780px, 470px',
}


def sizes_cover(nome, tipo, orfana=False):
    """sizes a soglie. Il 20% di cover è già nel valore, non in una funzione."""
    _voce(nome)
    if tipo in GRANDI:
        raise ValueError(f'{tipo} non usa sizes: src è il file più grande')
    chiave = tipo
    if orfana and tipo in ('galleria', 'galleria3'):
        chiave = tipo + '_orfana'
    try:
        return _SIZES[chiave]
    except KeyError:
        raise ValueError(f'riquadro senza sizes: {tipo}') from None


def img_web(nome, alt, sizes, lazy=True, attributi='', fetchpriority='', srcset=True):
    voce = _voce(nome)
    if srcset:
        att = [
            f'src="{html.escape(percorso(nome), quote=True)}"',
            'srcset="' + html.escape(', '.join(f"{_file(voce, v)} {v['w']}w" for v in voce['versioni']), quote=True) + '"',
            f'sizes="{html.escape(sizes, quote=True)}"',
        ]
    else:
        att = [f'src="{html.escape(percorso(nome, massima=True), quote=True)}"']
    att += [
        f'width="{voce["w"]}"',
        f'height="{voce["h"]}"',
        f'alt="{html.escape(alt, quote=True)}"',
    ]
    if fetchpriority:
        att.append(f'fetchpriority="{html.escape(fetchpriority, quote=True)}"')
    if lazy:
        att.append('loading="lazy"')
    att.append('decoding="async"')
    extra = attributi.strip()
    if extra:
        att.append(extra)
    return '<img ' + ' '.join(att) + '>'
