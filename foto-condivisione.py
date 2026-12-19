#!/usr/bin/env python3
"""Foto per le anteprime dei link (WhatsApp, Facebook, LinkedIn, X).

Ogni pagina in lingue/config.json ha la voce "condivisione": il nome di una
foto in assets/foto/, senza estensione. Da quell'originale crea

    assets/foto/condivisione/<nome>.jpg

larga 1200 e alta 630, ritagliata al centro, JPG qualità 78, senza metadati.
Le foto già fatte restano: con --tutto le rifà tutte.
lingue.py costruisci le mette nei tag og:image e si ferma se ne manca una.

    python3 foto-condivisione.py
    python3 foto-condivisione.py --tutto
"""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageOps

QUI = Path(__file__).parent
FOTO = QUI / 'assets' / 'foto'
USCITA = FOTO / 'condivisione'
LARGHEZZA, ALTEZZA = 1200, 630
QUALITA = 78


def ritaglia(foto):
    """Ritaglio centrale con le proporzioni 1200 × 630."""
    larghezza, altezza = foto.size
    if larghezza * ALTEZZA > altezza * LARGHEZZA:
        nuova = round(altezza * LARGHEZZA / ALTEZZA)
        sinistra = (larghezza - nuova) // 2
        return foto.crop((sinistra, 0, sinistra + nuova, altezza))
    nuova = round(larghezza * ALTEZZA / LARGHEZZA)
    alto = (altezza - nuova) // 2
    return foto.crop((0, alto, larghezza, alto + nuova))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--tutto', action='store_true', help='rifà anche le foto già fatte')
    tutto = parser.parse_args().tutto

    config = json.loads((QUI / 'lingue' / 'config.json').read_text(encoding='utf-8'))
    nomi = sorted({voce['condivisione'] for voce in config['pagine'].values()})
    USCITA.mkdir(parents=True, exist_ok=True)
    fatte = 0
    for nome in nomi:
        destinazione = USCITA / f'{nome}.jpg'
        if destinazione.exists() and not tutto:
            continue
        originale = FOTO / f'{nome}.jpg'
        if not originale.exists():
            raise SystemExit(f'Manca la foto {originale.relative_to(QUI)}')
        with Image.open(originale) as foto:
            foto = ImageOps.exif_transpose(foto).convert('RGB')
            if foto.width < LARGHEZZA or foto.height < ALTEZZA:
                raise SystemExit(f'{originale.name} è più piccola di {LARGHEZZA} × {ALTEZZA}')
            foto = ritaglia(foto).resize((LARGHEZZA, ALTEZZA), Image.LANCZOS)
            foto.save(destinazione, 'JPEG', quality=QUALITA, optimize=True, progressive=True)
        fatte += 1
    print(f'Foto per le anteprime: {len(nomi)}, nuove o rifatte: {fatte}')


if __name__ == '__main__':
    main()
