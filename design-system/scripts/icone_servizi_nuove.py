#!/usr/bin/env python3
"""Icone servizi · integrazione 2026: disegnate per la pagina Servizi del sito (1/12/2026, richiesta
di Alessio) nello stile delle 24 icone della mappa A3 (scripts/icone_mappa.py), perché lì c'è una sola
icona per ristorante, bar e corner shop e le voci si ripetevano.
Palette presa dagli SVG esistenti: contorno #A03D35, rosso #DA604D (ombra #CD5748), bianco #FFFDFE,
rosa #EFDDD7, pesca #EDB187 / #FCC899, azzurro #CCEBF2 / #67C9D9.
Uso: python3 scripts/icone_servizi_nuove.py  → public/brand/icone/servizi/ (SVG + PNG 512 px)
"""
import sys
from pathlib import Path

import fitz  # PyMuPDF, come icone_mappa.py

C, R, RS, B, P, PE, PC, AZ, AZS = '#A03D35', '#DA604D', '#CD5748', '#FFFDFE', '#EFDDD7', '#EDB187', '#FCC899', '#CCEBF2', '#67C9D9'
SW = 1.8  # spessore del contorno su 48 unità (come le icone della mappa)


def s(fill, d=None, extra='', **kw):
    """Forma con contorno."""
    st = f' stroke="{C}" stroke-width="{kw.get("w", SW)}" stroke-linejoin="round" stroke-linecap="round"' if kw.get('o', True) else ''
    if d is not None:
        return f'<path d="{d}" fill="{fill}"{st}{extra}/>'
    return ''


def el(tag, fill, o=True, w=SW, **a):
    st = f' stroke="{C}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if o else ''
    at = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in a.items())
    return f'<{tag} {at} fill="{fill}"{st}/>'


def linea(d, w=SW, col=C):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def tratto_doppio(d, w=6, dentro=R):
    """Linea spessa con il contorno, come i tubi e le maniglie delle icone della mappa."""
    return linea(d, w, C) + linea(d, w - 2 * SW, dentro)


ICONE = {}

# 1 · Piatti di terra e di mare: pesce sul piatto
ICONE['piatti-terra-mare'] = ('Piatti di terra e di mare', [
    el('ellipse', B, cx=24, cy=33, rx=21, ry=8),
    el('ellipse', P, o=False, cx=24, cy=33, rx=15, ry=5),
    s(R, 'M7 25 C13 15 27 14 34 24 C27 33 13 34 7 25 Z'),
    s(RS, 'M9 27 C15 31 26 31 33 25 C27 33 14 34 9 27 Z', o=False),
    s(R, 'M33 24 L43 16 L41 24 L43 32 Z'),
    linea('M15 19 C17 22 17 27 15 30'),
    el('circle', B, cx=11.5, cy=23, r=2.2, w=1.2),
    el('circle', C, o=False, cx=11.8, cy=23.2, r=1),
    linea('M20 21 L24 21 M21 26 L26 26', 1.2, B),
])

# 2 · Pizzeria: pizza intera
ICONE['pizza'] = ('Pizzeria', [
    el('circle', PE, cx=24, cy=24, r=20),
    s(PC, 'M24 6 A18 18 0 0 1 42 24 L39 24 A15 15 0 0 0 24 9 Z', o=False),
    el('circle', R, cx=24, cy=24, r=15.5),
    linea('M24 8.5 L24 39.5 M10.6 16.3 L37.4 31.7 M10.6 31.7 L37.4 16.3', 1.2, RS),
    s(B, 'M14 18 C16 14 21 15 20 19 C19 22 15 22 14 18 Z M27 13 C30 12 33 15 31 17 C29 19 26 16 27 13 Z M30 27 C33 25 37 28 35 31 C33 33 29 30 30 27 Z M16 30 C18 28 22 30 20 33 C18 35 15 33 16 30 Z', o=False),
    el('circle', RS, cx=27, cy=21, r=2.8, w=1.2), el('circle', RS, cx=20, cy=27, r=2.4, w=1.2), el('circle', RS, cx=31, cy=29, r=2.2, w=1.2),
    el('circle', B, o=False, cx=26.2, cy=20.2, r=.8), el('circle', B, o=False, cx=19.4, cy=26.3, r=.7),
])

# 3 · Vegetariano e vegano: ciotola di insalata
ICONE['vegetariano'] = ('Vegetariano e vegano', [
    s(P, 'M15 22 C8 18 7 10 12 6 C17 9 19 16 15 22 Z'),
    linea('M15 22 C13 17 12.5 12 12 7', 1.1),
    s(P, 'M33 22 C33 15 37 9 44 9 C44 16 40 21 33 22 Z'),
    linea('M33 22 C36 17 39 13 43 10', 1.1),
    s(B, 'M24 22 C19 15 20 7 26 3 C31 9 30 17 24 22 Z'),
    s(P, 'M26 3 C31 9 30 17 24 22 C27 16 28 9 26 3 Z', o=False),
    linea('M24 22 C19 15 20 7 26 3 C31 9 30 17 24 22 Z'),
    linea('M24 22 C24.5 15 25 9 26 4', 1.1),
    el('circle', R, cx=33, cy=21, r=3.2, w=1.4),
    el('circle', R, cx=17, cy=21, r=2.6, w=1.4),
    s(R, 'M5 22 L43 22 C43 33 35 41 24 41 C13 41 5 33 5 22 Z'),
    s(RS, 'M33 22 L43 22 C43 33 35 41 24 41 C31 37 34 30 33 22 Z', o=False),
    linea('M5 22 L43 22 C43 33 35 41 24 41 C13 41 5 33 5 22 Z'),
    s(R, 'M17 41 L31 41 L30 44 L18 44 Z'),
    linea('M10 27 C11 31 13 34 16 36', 1.4, B),
])

# 4 · Sala climatizzata: condizionatore a parete
ICONE['climatizzato'] = ('Sala climatizzata', [
    s(B, 'M4 9 H44 A3 3 0 0 1 47 12 V24 A3 3 0 0 1 44 27 H4 A3 3 0 0 1 1 24 V12 A3 3 0 0 1 4 9 Z'),
    s(P, 'M36 9 H44 A3 3 0 0 1 47 12 V24 A3 3 0 0 1 44 27 H36 Z', o=False),
    linea('M4 9 H44 A3 3 0 0 1 47 12 V24 A3 3 0 0 1 44 27 H4 A3 3 0 0 1 1 24 V12 A3 3 0 0 1 4 9 Z'),
    s(R, 'M6 21 H42 V27 H6 Z'),
    linea('M9 24 H39', 1.2, B),
    el('circle', AZS, cx=41, cy=14, r=1.6, w=1.1),
    linea('M10 32 C8 35 12 37 10 40 M24 32 C22 35 26 37 24 40 M38 32 C36 35 40 37 38 40', 2.4, AZS),
])

# 5 · Colazione: cornetto
ICONE['colazione'] = ('Colazione', [
    el('ellipse', PE, cx=8.5, cy=31, rx=3.6, ry=6.5, transform='rotate(-55 8.5 31)'),
    el('ellipse', PE, cx=39.5, cy=31, rx=3.6, ry=6.5, transform='rotate(55 39.5 31)'),
    el('ellipse', PE, cx=15, cy=27, rx=5.2, ry=9, transform='rotate(-32 15 27)'),
    el('ellipse', PE, cx=33, cy=27, rx=5.2, ry=9, transform='rotate(32 33 27)'),
    el('ellipse', PE, cx=24, cy=24.5, rx=7.5, ry=11),
    s(PC, 'M20 17 C21 15 24 14 26 15 C24 16 22 18 21 21 Z', o=False),
    linea('M18 30 C21 32 27 32 30 30 M19 22 C22 24 26 24 29 22', 1.4),
    linea('M11 25 C13 27 14 29 14 32 M37 25 C35 27 34 29 34 32', 1.4),
    linea('M10 42 H38', 2),
])

# 6 · Pranzi veloci: panino
ICONE['panino'] = ('Pranzi veloci', [
    s(PE, 'M7 33 H41 V37 A4 4 0 0 1 37 41 H11 A4 4 0 0 1 7 37 Z'),
    s(P, 'M5 30 C9 27 11 33 15 30 C19 27 21 33 25 30 C29 27 31 33 35 30 C39 27 41 33 43 30 L43 33 L5 33 Z'),
    s(R, 'M7 25 H41 V29 H7 Z'),
    s(PC, 'M6 22 H42 L39 25 L36 22 L33 25 L30 22 L27 25 L24 22 L21 25 L18 22 L15 25 L12 22 L9 25 Z'),
    s(PE, 'M6 22 C6 12 14 7 24 7 C34 7 42 12 42 22 Z'),
    s(PC, 'M11 17 C13 12 18 10 23 10 C18 12 15 14 14 18 Z', o=False),
    el('ellipse', B, cx=20, cy=14, rx=1.4, ry=.8, w=.9), el('ellipse', B, cx=28, cy=13, rx=1.4, ry=.8, w=.9),
    el('ellipse', B, cx=33, cy=17, rx=1.4, ry=.8, w=.9), el('ellipse', B, cx=24, cy=18, rx=1.4, ry=.8, w=.9),
])

# 7 · Snack e bibite: bicchiere con cannuccia
ICONE['bibite'] = ('Snack e bibite', [
    tratto_doppio('M27 14 L31 3 L37 3', 4.4, B),
    s(R, 'M11 14 H37 L34 44 H14 Z'),
    s(RS, 'M30 14 H37 L34 44 H29 Z', o=False),
    linea('M11 14 H37 L34 44 H14 Z'),
    s(B, 'M12.5 24 H35.5 L34.6 33 H13.4 Z', w=1.4),
    s(B, 'M9 10 H39 V14 H9 Z'),
    el('circle', R, cx=21, cy=28.5, r=2.4, w=1.2),
])

# 8 · Aperitivi: calice con spritz e fetta d'arancia
ICONE['aperitivo'] = ('Aperitivi', [
    s(B, 'M11 6 H33 C34 18 30 25 22 25 C14 25 10 18 11 6 Z'),
    s(PE, 'M11.4 12 H32.6 C32.6 19 28.5 23 22 23 C15.5 23 11.4 19 11.4 12 Z', o=False),
    s(R, 'M25 12 H32.6 C32.6 19 28.5 23 22 23 C26 21 26 16 25 12 Z', o=False),
    linea('M11 6 H33 C34 18 30 25 22 25 C14 25 10 18 11 6 Z'),
    linea('M11.4 12 H32.6', 1.2),
    tratto_doppio('M22 25 V39', 4.4, B),
    s(B, 'M13 42 C13 39 31 39 31 42 Z'),
    el('circle', PE, cx=34, cy=9, r=7),
    el('circle', PC, o=False, cx=34, cy=9, r=4.8),
    linea('M34 4.5 V13.5 M29.5 9 H38.5 M30.8 5.8 L37.2 12.2 M37.2 5.8 L30.8 12.2', 1, PE),
    el('circle', B, o=False, cx=16, cy=16, r=1.3), el('circle', B, o=False, cx=19, cy=20, r=.9),
])

# 9 · Prodotti base: pacco di pasta
ICONE['prodotti-base'] = ('Prodotti base', [
    s(R, 'M10 10 H38 L40 44 H8 Z'),
    s(RS, 'M31 10 H38 L40 44 H32 Z', o=False),
    linea('M10 10 H38 L40 44 H8 Z'),
    s(RS, 'M10 4 H38 V10 H10 Z'),
    linea('M14 7 H34', 1.2, B),
    s(B, 'M15 18 H33 A3 3 0 0 1 36 21 V33 A3 3 0 0 1 33 36 H15 A3 3 0 0 1 12 33 V21 A3 3 0 0 1 15 18 Z'),
    el('rect', PE, x=16, y=21, width=3.2, height=9, rx=1, transform='rotate(-25 17.6 25.5)', w=1.1),
    el('rect', PE, x=22, y=23, width=3.2, height=9, rx=1, transform='rotate(20 23.6 27.5)', w=1.1),
    el('rect', PE, x=28, y=21, width=3.2, height=9, rx=1, transform='rotate(-15 29.6 25.5)', w=1.1),
    el('rect', PC, x=19, y=26, width=3.2, height=8, rx=1, transform='rotate(60 20.6 30)', w=1.1),
    linea('M16 40 H32', 1.6, B),
])

# 10 · Prodotti freschi: cassetta di frutta e verdura
ICONE['frutta-verdura'] = ('Prodotti freschi', [
    el('circle', R, cx=14, cy=20, r=7),
    el('circle', PE, cx=33, cy=19, r=7.5),
    el('circle', R, cx=24, cy=16, r=7.5),
    s(B, 'M20 12 C21 10 23 10 24 10.5 C22 11.5 21 12.5 20.5 14 Z', o=False),
    s(B, 'M10.5 17 C11.5 15 13 14.5 14 14.5 C12.5 15.5 11.5 16.5 11 18 Z', o=False),
    linea('M24 8.5 C24 6 25 4 27 3 M14 13 L15 10 M33 11.5 L34 9', 1.6),
    s(R, 'M27 6 C30 3 34 4 35 6 C32 8 29 8 27 6 Z', w=1.4),
    s(PE, 'M4 24 H44 L41 44 H7 Z'),
    s(PC, 'M4 24 H44 L43.3 29 H4.7 Z', o=False),
    linea('M4 24 H44 L41 44 H7 Z'),
    linea('M5 30 H43 M6 37 H42', 1.4),
    linea('M18 30 V44 M30 30 V44', 1.4),
])

# 11 · Carne su richiesta: bistecca con l'osso
ICONE['carne'] = ('Carne su richiesta', [
    s(B, 'M9 16 C14 6 30 4 39 11 C46 17 44 30 37 36 C29 43 15 43 9 36 C4 30 5 22 9 16 Z'),
    s(R, 'M12 18 C16 10 29 8 36 13 C42 18 40 28 35 33 C28 39 17 39 12 34 C8 29 9 23 12 18 Z', w=1.3),
    s(RS, 'M30 10.5 C34 11 37 13 38 16 C41 22 39 29 35 33 C30 37 25 38 21 38 C29 34 34 27 33 20 C32.5 16 31.5 13 30 10.5 Z', o=False),
    el('circle', B, cx=19, cy=24, r=5),
    el('circle', P, o=False, cx=19, cy=24, r=2.4),
    linea('M26 17 C29 19 31 22 31 26 M24 31 C27 31 30 30 32 28', 1.2, PC),
])

# 12 · Igiene personale: flacone con dosatore e bolle
ICONE['igiene'] = ('Igiene personale', [
    tratto_doppio('M20 9 V5 H30', 4.4, R),
    s(R, 'M15 9 H25 V15 H15 Z'),
    s(B, 'M13 15 H27 A5 5 0 0 1 32 20 V40 A4 4 0 0 1 28 44 H12 A4 4 0 0 1 8 40 V20 A5 5 0 0 1 13 15 Z'),
    s(P, 'M25 15 H27 A5 5 0 0 1 32 20 V40 A4 4 0 0 1 28 44 H25 Z', o=False),
    linea('M13 15 H27 A5 5 0 0 1 32 20 V40 A4 4 0 0 1 28 44 H12 A4 4 0 0 1 8 40 V20 A5 5 0 0 1 13 15 Z'),
    s(AZ, 'M8 25 H32 V36 H8 Z', w=1.4),
    el('circle', AZ, cx=38, cy=22, r=4.5, w=1.4),
    el('circle', AZ, cx=41, cy=33, r=3, w=1.4),
    el('circle', AZ, cx=36, cy=11, r=2.4, w=1.2),
    el('circle', B, o=False, cx=36.6, cy=20.4, r=1.1),
])

# 13 · Caffè, bibite e gelati: cono gelato
ICONE['gelato'] = ('Caffè, bibite e gelati', [
    s(PE, 'M13 24 H35 L24 46 Z'),
    linea('M16 28 L28 40 M21 25 L31 35 M28 24 L33 29 M32 28 L20 40 M27 25 L17 35 M20 24 L15 29', 1.2),
    linea('M13 24 H35 L24 46 Z'),
    el('circle', B, cx=18, cy=19, r=7),
    el('circle', R, cx=30, cy=19, r=7),
    s(RS, 'M33 13 A7 7 0 0 1 30 26 C33 23 34 18 33 13 Z', o=False),
    el('circle', P, cx=24, cy=12, r=7),
    s(R, 'M24 5 C24 3 26 1.5 28 2', w=1.4),
    el('circle', R, cx=24, cy=4.5, r=2.4, w=1.4),
    s(B, 'M20 9.5 C21 7.8 22.5 7.2 24 7.3 C22.5 8 21.5 9 21 10.5 Z', o=False),
])

# 14 · Panini e pizzette: trancio di pizza
ICONE['pizzetta'] = ('Panini e pizzette', [
    s(PE, 'M6 12 C17 4 31 4 42 12 L24 45 Z'),
    s(R, 'M9.5 15 C19 9 29 9 38.5 15 L24 41 Z', w=1.3),
    s(PE, 'M6 12 C17 4 31 4 42 12 L39 16 C29 9 19 9 9 16 Z'),
    s(PC, 'M10 11 C18 6.5 30 6.5 38 11 C30 8.5 18 8.5 10 11 Z', o=False),
    s(B, 'M14 17 C17 15 20 17 19 20 C18 23 15 21 14 17 Z M27 15 C30 14 33 16 31 19 C29 21 26 18 27 15 Z M21 27 C24 25 27 28 25 31 C23 33 20 30 21 27 Z', o=False),
    el('circle', RS, cx=23, cy=19, r=2.8, w=1.2), el('circle', RS, cx=30, cy=24, r=2.2, w=1.2), el('circle', RS, cx=18, cy=24, r=2, w=1.2),
])

# 15 · Cocktail: coppa con ombrellino
ICONE['cocktail'] = ('Cocktail', [
    s(B, 'M6 9 H38 L22 26 Z'),
    s(AZS, 'M10 13 H34 L22 26 Z', o=False),
    s(AZ, 'M10 13 H17 L22 26 Z', o=False),
    linea('M6 9 H38 L22 26 Z'),
    tratto_doppio('M22 26 V40', 4.4, B),
    s(B, 'M13 43 C13 40 31 40 31 43 Z'),
    linea('M30 17 L40 4', 1.6),
    s(R, 'M33 6 C35 1 44 0 46 6 Z'),
    linea('M39.5 1.5 L36 6 M39.5 1.5 L42 6', 1.1, RS),
    el('circle', PE, cx=9, cy=9, r=4.5, w=1.4),
    el('circle', PC, o=False, cx=9, cy=9, r=2.8),
])

# 16 · Wi-Fi gratuito
ICONE['wifi'] = ('Wi-Fi gratuito', [
    tratto_doppio('M4 18 C15 7 33 7 44 18', 6.4, R),
    tratto_doppio('M10.5 25 C18 18 30 18 37.5 25', 6.4, R),
    tratto_doppio('M17 32 C21 28.5 27 28.5 31 32', 6.4, R),
    el('circle', R, cx=24, cy=39, r=4),
    s(B, 'M8 15.5 C12 12 16 10.6 20 10.2', o=False) if False else '',
    linea('M9 15 C13 12 17 10.8 20 10.4', 1.1, B),
])


def svg(nome, titolo, parti):
    corpo = '\n  '.join(p for p in parti if p)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" role="img" aria-label="{titolo}">\n'
            f'  <title>{titolo}</title>\n  {corpo}\n</svg>\n')


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / 'public/brand/icone/servizi'
    out.mkdir(parents=True, exist_ok=True)
    for nome, (titolo, parti) in ICONE.items():
        testo = svg(nome, titolo, parti)
        (out / f'{nome}.svg').write_text(testo, encoding='utf-8')
        pag = fitz.open(stream=testo.encode(), filetype='svg')[0]
        z = 512 / max(pag.rect.width, pag.rect.height)
        pag.get_pixmap(matrix=fitz.Matrix(z, z), alpha=True).save(out / f'{nome}.png')
    print(f'icone servizi nuove: {len(ICONE)} SVG + PNG in {out}')
