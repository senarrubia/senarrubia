#!/usr/bin/env python3
"""Versioni WebP delle foto e della mappa.

I JPG in assets/foto/ e img/mappa.jpg restano gli originali, intatti.
Per ciascuno crea, senza mai ingrandire:

    assets/foto/web/<nome>-800.webp
    assets/foto/web/<nome>-1600.webp
    assets/foto/web/<nome>-2400.webp
    img/web/mappa-800.webp  (e 1600, 2400)

Se l'originale è più stretto di una misura, quel file ha la larghezza
dell'originale. Se due misure uscirebbero uguali, resta solo il file
col suffisso più piccolo. Qualità 80, senza metadati, con l'orientamento
della foto già applicato.

Scrive anche assets/foto/web/manifest.json e js/foto-web.js
(window.FOTO_WEB): i nomi dei file si leggono da lì.

    python3 ottimizza-foto.py
    python3 ottimizza-foto.py --tutto
"""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageOps

QUI = Path(__file__).parent
FOTO = QUI / 'assets' / 'foto'
MAPPA = QUI / 'img' / 'mappa.jpg'
MISURE = (800, 1600, 2400)
QUALITA = 80


def misure_reali(larghezza):
    """Coppie (suffisso, larghezza reale), senza duplicati."""
    fatte = []
    viste = set()
    for misura in MISURE:
        w = min(misura, larghezza)
        if w in viste:
            continue
        viste.add(w)
        fatte.append((misura, w))
    return fatte


def apri(percorso):
    with Image.open(percorso) as im:
        im = ImageOps.exif_transpose(im)
        if im.mode != 'RGB':
            im = im.convert('RGB')
        return im.copy()


def ridimensiona(im, larghezza):
    if im.width == larghezza:
        return im
    altezza = max(1, round(im.height * larghezza / im.width))
    return im.resize((larghezza, altezza), Image.Resampling.LANCZOS)


def salva(im, destinazione):
    destinazione.parent.mkdir(parents=True, exist_ok=True)
    im.save(destinazione, format='WEBP', quality=QUALITA, method=6)


def da_aggiornare(originale, destinazione, tutto):
    if tutto or not destinazione.exists():
        return True
    return destinazione.stat().st_mtime < originale.stat().st_mtime


def versioni_di(originale, cartella, tutto, creati):
    im = apri(originale)
    attese = {}
    for suffisso, larghezza in misure_reali(im.width):
        nome = f'{originale.stem}-{suffisso}.webp'
        destinazione = cartella / nome
        if da_aggiornare(originale, destinazione, tutto):
            foto = ridimensiona(im, larghezza)
            salva(foto, destinazione)
            creati.append(destinazione)
            altezza = foto.height
        else:
            with Image.open(destinazione) as gia:
                altezza = gia.height
                larghezza = gia.width
        attese[nome] = {'file': nome, 'w': larghezza, 'h': altezza}
    for suffisso in MISURE:
        vecchio = cartella / f'{originale.stem}-{suffisso}.webp'
        if vecchio.name not in attese and vecchio.exists():
            vecchio.unlink()
    versione = sorted(attese.values(), key=lambda v: v['w'])
    return {
        'base': cartella.relative_to(QUI).as_posix(),
        'w': im.width,
        'h': im.height,
        'versioni': versione,
    }


def scrivi_dati(voci):
    manifest = FOTO / 'web' / 'manifest.json'
    manifest.parent.mkdir(parents=True, exist_ok=True)
    testo = json.dumps(voci, ensure_ascii=False, indent=2) + '\n'
    manifest.write_text(testo, encoding='utf-8')
    js = QUI / 'js' / 'foto-web.js'
    js.write_text(
        '/* Generato da ottimizza-foto.py. Non modificare a mano. */\n'
        f'window.FOTO_WEB = {testo};',
        encoding='utf-8',
    )


def main():
    parser = argparse.ArgumentParser(description='Genera le versioni WebP delle foto.')
    parser.add_argument('--tutto', action='store_true', help='rigenera anche i WebP già aggiornati')
    args = parser.parse_args()

    creati = []
    voci = {}
    for jpg in sorted(FOTO.glob('*.jpg')):
        voci[jpg.stem] = versioni_di(jpg, FOTO / 'web', args.tutto, creati)
        print(jpg.name, flush=True)
    if MAPPA.exists():
        voci['mappa'] = versioni_di(MAPPA, QUI / 'img' / 'web', args.tutto, creati)
        print(MAPPA.name, flush=True)
    scrivi_dati(voci)
    print(f'creati {len(creati)}', flush=True)


if __name__ == '__main__':
    main()
