#!/usr/bin/env python3
"""Schede alloggio della bozza V2, generate dallo stesso modello di casa-mobile-mirto.html.

Mirto resta fatta a mano. Le altre 6 si rigenerano con:
    python3 genera-schede.py
Testi presi dalle schede del sito attuale (senarrubia.com/sistemazioni/…, 13/11/2026).
Foto: mosaico, «Com'è fatta», la mini-mappa e la lightbox escono da foto_web.py.
"""
from pathlib import Path

from foto_web import img_web, percorso, sizes_cover
from piante import PIANTE  # piante ridisegnate dalle planimetrie del cliente (1/12/2026)

QUI = Path(__file__).parent
IC = 'assets/icone/sistemazione.svg'


def ic(n):
    return f'<svg class="ic" aria-hidden="true"><use href="{IC}#{n}"/></svg>'


def pill(n, t, sotto=''):
    testo = f'<span>{t}<small>{sotto}</small></span>' if sotto else t
    return f'<li><svg class="ic"><use href="{IC}#{n}"/></svg>{testo}</li>'


# mosaico e gallery: (file senza .jpg, testo alt). gallery è la lightbox, in ordine.
# ambienti: (titolo, (file, alt) oppure None se la foto manca, [(icona, testo)])
ALLOGGI = [
    # Giglio (4/12/2026): testo del cliente, foto e pianta in «00. MATERIALE DA CLIENTE». Sono due case non
    # identiche vendute come una sola tipologia: foto di entrambe. Ancora senza ID sul motore.
    dict(
        id='giglio', file='casa-mobile-giglio.html', tipo='Casa mobile', nome='Giglio', zona=300,
        metri=('250 m', '200 m', '100 m', '200 m'),
        persone=4, mq='26 m²', camere=2, camere_sotto='camere',
        quarto=('clima', 'Sì', 'aria condizionata'),
        lead='Soggiorno con angolo cottura attrezzato, una camera matrimoniale e una cameretta con due letti singoli. Fuori, una veranda in parte coperta.',
        desc='Casa mobile Giglio: 4 persone, due camere, aria condizionata e veranda semicoperta nella pineta di Arborea.',
        mosaico=[
            ('camping-village-sena-arrubia-casa-giglio-esterno-01', 'Casa Giglio: esterno con veranda in pineta'),
            ('camping-village-sena-arrubia-casa-giglio-zona-giorno-01', 'Casa Giglio: zona giorno con cucina'),
            ('camping-village-sena-arrubia-casa-giglio-cucina-01', 'Casa Giglio: cucina e tavolo'),
            ('camping-village-sena-arrubia-casa-giglio-esterno-02', 'Casa Giglio: veranda frontale'),
        ],
        gallery=[
            ('camping-village-sena-arrubia-casa-giglio-esterno-01', 'Casa Giglio: esterno con veranda in pineta'),
            ('camping-village-sena-arrubia-casa-giglio-zona-giorno-01', 'Casa Giglio: zona giorno con cucina'),
            ('camping-village-sena-arrubia-casa-giglio-cucina-01', 'Casa Giglio: cucina e tavolo'),
            ('camping-village-sena-arrubia-casa-giglio-esterno-02', 'Casa Giglio: veranda frontale'),
            ('camping-village-sena-arrubia-casa-giglio-camera-01', 'Casa Giglio: camera matrimoniale'),
            ('camping-village-sena-arrubia-casa-giglio-cameretta-01', 'Casa Giglio: cameretta con due letti singoli'),
            ('camping-village-sena-arrubia-casa-giglio-bagno-01', 'Casa Giglio: bagno con doccia, WC e lavabo'),
        ],
        ambienti=[
            ('Soggiorno e cucina', ('camping-village-sena-arrubia-casa-giglio-zona-giorno-01', 'Casa Giglio: zona giorno con cucina'), [('cucina', 'Angolo cottura attrezzato'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('clima', 'Aria condizionata')]),
            ('Camera matrimoniale', ('camping-village-sena-arrubia-casa-giglio-camera-01', 'Casa Giglio: camera matrimoniale'), [('matrimoniale', 'Letto matrimoniale')]),
            ('Cameretta', ('camping-village-sena-arrubia-casa-giglio-cameretta-01', 'Casa Giglio: cameretta con due letti singoli'), [('singolo', '2 letti singoli')]),
            ('Bagno', ('camping-village-sena-arrubia-casa-giglio-bagno-01', 'Casa Giglio: bagno con doccia, WC e lavabo'), [('doccia', 'Doccia e lavabo'), ('wc', 'WC')]),
            ('Veranda', ('camping-village-sena-arrubia-casa-giglio-esterno-01', 'Casa Giglio: esterno con veranda in pineta'), [('veranda', 'Semicoperta'), ('tavolo', 'Tavolo e sedie')]),
        ],
        dotazioni=dict(
            cucina=[('cucina', 'Angolo cottura attrezzato'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('stoviglie', 'Stoviglie per 4 persone')],
            dormire=[('matrimoniale', 'Letto matrimoniale'), ('singolo', '2 letti singoli'), ('coperta', 'Cuscini e coperte')],
            bagno=[('doccia', 'Doccia e lavabo'), ('wc', 'WC')],
            fuori=[('clima', 'Aria condizionata', 'Mai condizionatori accesi senza nessuno dentro.'), ('veranda', 'Veranda semicoperta'), ('tavolo', 'Tavolo e sedie'), ('scopa', 'Kit pulizie'), ('stendino', 'Stendino')],
        ),
    ),
    dict(
        id='sunset-comfort', file='casa-mobile-sunset-comfort.html', tipo='Casa mobile', nome='Sunset Comfort',
        metri=('250 m', '200 m', '130 m', '200 m'),
        persone=5, mq='24 m²', camere=2, camere_sotto='camere, più letto a soppalco',
        quarto=('clima', 'Sì', 'aria condizionata'),
        lead='Soggiorno con divano e angolo cottura, una camera matrimoniale e una cameretta con due letti singoli e un letto a soppalco. Fuori, una veranda coperta.',
        desc='Casa mobile Sunset Comfort: 5 persone, 24 m², due camere, aria condizionata e veranda coperta nella pineta di Arborea.',
        mosaico=[
            ('camping-village-sena-arrubia-sunset-comfort-esterno-01', 'Sunset Comfort: esterno con veranda'),
            ('camping-village-sena-arrubia-sunset-comfort-esterno-02', 'Sunset Comfort: esterno, campo largo'),
            ('camping-village-sena-arrubia-sunset-comfort-veranda-01', 'Sunset Comfort: veranda'),
            ('camping-village-sena-arrubia-sunset-comfort-cucina-01', 'Sunset Comfort: cucina'),
            ('camping-village-sena-arrubia-sunset-comfort-camera-01', 'Sunset Comfort: camera matrimoniale'),
        ],
        gallery=[
            ('camping-village-sena-arrubia-sunset-comfort-esterno-01', 'Sunset Comfort: esterno con veranda'),
            ('camping-village-sena-arrubia-sunset-comfort-esterno-02', 'Sunset Comfort: esterno, campo largo'),
            ('camping-village-sena-arrubia-sunset-comfort-veranda-01', 'Sunset Comfort: veranda'),
            ('camping-village-sena-arrubia-sunset-comfort-cucina-01', 'Sunset Comfort: cucina'),
            ('camping-village-sena-arrubia-sunset-comfort-camera-01', 'Sunset Comfort: camera matrimoniale'),
            ('camping-village-sena-arrubia-sunset-comfort-cameretta-01', 'Sunset Comfort: cameretta con letto a castello'),
            ('camping-village-sena-arrubia-sunset-comfort-bagno-01', 'Sunset Comfort: bagno'),
            ('camping-village-sena-arrubia-sunset-comfort-veranda-02', 'Sunset Comfort: veranda con pianta'),
            ('camping-village-sena-arrubia-sunset-comfort-zona-giorno-01', 'Sunset Comfort: zona giorno'),
            ('camping-village-sena-arrubia-sunset-comfort-camera-02', 'Sunset Comfort: camera, variante'),
            ('camping-village-sena-arrubia-sunset-comfort-esterno-03', 'Sunset Comfort: esterno, variante'),
            ('camping-village-sena-arrubia-sunset-comfort-cameretta-02', 'Sunset Comfort: cameretta, variante'),
            ('camping-village-sena-arrubia-sunset-comfort-zona-giorno-02', 'Sunset Comfort: zona giorno, variante'),
        ],
        ambienti=[
            ('Soggiorno e cucina', ('camping-village-sena-arrubia-sunset-comfort-zona-giorno-01', 'Sunset Comfort: zona giorno'), [('cucina', 'Angolo cottura attrezzato'), ('frigorifero', 'Frigo medio con ghiacciaia altezza 80 cm'), ('microonde', 'Forno a microonde'), ('clima', 'Aria condizionata')]),
            ('Camera matrimoniale', ('camping-village-sena-arrubia-sunset-comfort-camera-02', 'Sunset Comfort: camera, variante'), [('matrimoniale', 'Letto matrimoniale'), ('zanzariera', 'Zanzariere')]),
            ('Cameretta', ('camping-village-sena-arrubia-sunset-comfort-cameretta-02', 'Sunset Comfort: cameretta, variante'), [('singolo', '2 letti singoli'), ('castello', 'Letto a soppalco 175 × 65 cm'), ('zanzariera', 'Zanzariere')]),
            ('Bagno', ('camping-village-sena-arrubia-sunset-comfort-bagno-01', 'Sunset Comfort: bagno'), [('doccia', 'Box doccia e lavabo'), ('wc', 'WC')]),
            ('Veranda', ('camping-village-sena-arrubia-sunset-comfort-veranda-02', 'Sunset Comfort: veranda con pianta'), [('veranda', 'Coperta'), ('tavolo', 'Tavolo e sedie'), ('chiave', 'Cancelletto di sicurezza')]),
        ],
        dotazioni=dict(
            cucina=[('cucina', 'Angolo cottura attrezzato'), ('frigorifero', 'Frigo medio con ghiacciaia altezza 80 cm'), ('microonde', 'Forno a microonde'), ('stoviglie', 'Stoviglie per 5 persone')],
            dormire=[('matrimoniale', 'Letto matrimoniale'), ('singolo', '2 letti singoli'), ('castello', 'Letto a soppalco 175 × 65 cm'), ('coperta', 'Cuscini e coperte'), ('zanzariera', 'Zanzariere')],
            bagno=[('doccia', 'Box doccia e lavabo'), ('wc', 'WC')],
            fuori=[('clima', 'Aria condizionata', 'Mai condizionatori accesi senza nessuno dentro.'), ('veranda', 'Veranda coperta'), ('tavolo', 'Tavolo e sedie'), ('chiave', 'Cancelletto di sicurezza'), ('scopa', 'Kit pulizie'), ('stendino', 'Stendino')],
        ),
    ),
    dict(
        id='sunset-comfort-plus', file='casa-mobile-sunset-comfort-plus.html', tipo='Casa mobile', nome='Sunset Comfort Plus',
        metri=('250 m', '200 m', '120 m', '200 m'),
        persone=6, mq='30 m²', camere=3, camere_sotto='camere',
        quarto=('veranda', '18 m²', 'veranda coperta'),
        lead='Soggiorno con divano e angolo cottura, una camera matrimoniale, una cameretta con due letti singoli e una con letto a castello. Fuori, una veranda coperta di 18 m².',
        desc='Casa mobile Sunset Comfort Plus: 6 persone, 30 m², tre camere, aria condizionata e veranda coperta di 18 m² nella pineta di Arborea.',
        mosaico=[
            ('camping-village-sena-arrubia-sunset-comfort-plus-esterno-01', 'Sunset Comfort Plus: esterno sotto il pino'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-veranda-01', 'Sunset Comfort Plus: veranda con tavolo'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-camera-01', 'Sunset Comfort Plus: camera matrimoniale'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-cameretta-01', 'Sunset Comfort Plus: cameretta'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-zona-giorno-03', 'Sunset Comfort Plus: disimpegno verso le camere'),
        ],
        gallery=[
            ('camping-village-sena-arrubia-sunset-comfort-plus-esterno-01', 'Sunset Comfort Plus: esterno sotto il pino'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-veranda-01', 'Sunset Comfort Plus: veranda con tavolo'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-camera-01', 'Sunset Comfort Plus: camera matrimoniale'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-cameretta-01', 'Sunset Comfort Plus: cameretta'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-zona-giorno-03', 'Sunset Comfort Plus: disimpegno verso le camere'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-zona-giorno-01', 'Sunset Comfort Plus: zona giorno'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-zona-giorno-02', 'Sunset Comfort Plus: zona giorno, variante'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-cucina-01', 'Sunset Comfort Plus: cucina'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-cameretta-02', 'Sunset Comfort Plus: cameretta, variante'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-cucina-02', 'Sunset Comfort Plus: cucina e bagno'),
            ('camping-village-sena-arrubia-sunset-comfort-plus-bagno-01', 'Sunset Comfort Plus: bagno'),
        ],
        ambienti=[
            ('Soggiorno e cucina', ('camping-village-sena-arrubia-sunset-comfort-plus-zona-giorno-01', 'Sunset Comfort Plus: zona giorno'), [('cucina', 'Angolo cottura con lavello'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('microonde', 'Forno a microonde'), ('clima', 'Aria condizionata')]),
            ('Camera matrimoniale', ('camping-village-sena-arrubia-sunset-comfort-plus-camera-01', 'Sunset Comfort Plus: camera matrimoniale'), [('matrimoniale', 'Letto matrimoniale'), ('zanzariera', 'Zanzariere')]),
            ('Cameretta con due letti', ('camping-village-sena-arrubia-sunset-comfort-plus-cameretta-02', 'Sunset Comfort Plus: cameretta, variante'), [('singolo', '2 letti singoli'), ('zanzariera', 'Zanzariere')]),
            ('Cameretta con letto a castello', ('camping-village-sena-arrubia-sunset-comfort-plus-zona-giorno-03', 'Sunset Comfort Plus: disimpegno verso le camere'), [('castello', 'Letto a castello'), ('zanzariera', 'Zanzariere')]),
            ('Bagno', ('camping-village-sena-arrubia-sunset-comfort-plus-bagno-01', 'Sunset Comfort Plus: bagno'), [('doccia', 'Box doccia e lavabo'), ('wc', 'WC')]),
            ('Veranda', ('camping-village-sena-arrubia-sunset-comfort-plus-veranda-01', 'Sunset Comfort Plus: veranda con tavolo'), [('veranda', 'Coperta, 18 m²'), ('tavolo', 'Tavolo e sedie'), ('chiave', 'Cancelletto di sicurezza')]),
        ],
        dotazioni=dict(
            cucina=[('cucina', 'Angolo cottura con lavello'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('microonde', 'Forno a microonde'), ('stoviglie', 'Stoviglie per 6 persone')],
            dormire=[('matrimoniale', 'Letto matrimoniale'), ('singolo', '2 letti singoli'), ('castello', 'Letto a castello'), ('coperta', 'Cuscini e coperte'), ('zanzariera', 'Zanzariere')],
            bagno=[('doccia', 'Box doccia e lavabo'), ('wc', 'WC')],
            fuori=[('clima', 'Aria condizionata', 'Mai condizionatori accesi senza nessuno dentro.'), ('veranda', 'Veranda coperta di 18 m²'), ('tavolo', 'Tavolo e sedie'), ('chiave', 'Cancelletto di sicurezza'), ('scopa', 'Kit pulizie'), ('stendino', 'Stendino')],
        ),
    ),
    dict(
        id='fenicottero', file='casa-mobile-fenicottero.html', tipo='Casa mobile', nome='Fenicottero',
        metri=('250 m', '200 m', '100 m', '200 m'),
        persone=6, mq='34 m²', camere=3, camere_sotto='camere',
        quarto=('separato', 'Sì', 'WC separato dal bagno'),
        lead='Zona giorno di 15 m² con divano e angolo cottura, due camere con letti singoli e una matrimoniale con accesso diretto al bagno. Il bagno è diviso in due ambienti: doccia e lavabo da una parte, WC dall’altra.',
        desc='Casa mobile Fenicottero: 6 persone, 34 m², tre camere, WC separato, aria condizionata e veranda coperta nella pineta di Arborea.',
        mosaico=[
            ('camping-village-sena-arrubia-casa-fenicottero-esterno-01', 'Casa Fenicottero: casa mobile con veranda in pineta'),
            ('camping-village-sena-arrubia-casa-fenicottero-zona-giorno-01', 'Casa Fenicottero: zona giorno'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-camera-01', 'Fenicottero Plus: camera matrimoniale'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-cameretta-03', 'Fenicottero Plus: cameretta, variante'),
            ('camping-village-sena-arrubia-casa-fenicottero-zona-giorno-03', 'Casa Fenicottero: zona giorno, variante'),
        ],
        gallery=[
            ('camping-village-sena-arrubia-casa-fenicottero-esterno-01', 'Casa Fenicottero: casa mobile con veranda in pineta'),
            ('camping-village-sena-arrubia-casa-fenicottero-zona-giorno-01', 'Casa Fenicottero: zona giorno'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-camera-01', 'Fenicottero Plus: camera matrimoniale'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-cameretta-03', 'Fenicottero Plus: cameretta, variante'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-bagno-01', 'Fenicottero Plus: bagno con doccia'),
            ('camping-village-sena-arrubia-casa-fenicottero-zona-giorno-03', 'Casa Fenicottero: zona giorno, variante'),
            ('camping-village-sena-arrubia-casa-fenicottero-esterno-05', 'Fenicottero (2023): case in pineta, campo largo'),
            ('camping-village-sena-arrubia-casa-fenicottero-esterno-06', 'Fenicottero (2023): case mobili sotto i pini'),
            ('camping-village-sena-arrubia-casa-fenicottero-esterno-sera-01', 'Fenicottero (2023): casa illuminata la sera'),
            ('camping-village-sena-arrubia-casa-fenicottero-veranda-02', 'Casa Fenicottero: veranda coperta'),
            ('camping-village-sena-arrubia-casa-fenicottero-cucina-01', 'Casa Fenicottero: cucina e divano'),
            ('camping-village-sena-arrubia-casa-fenicottero-esterno-02', 'Casa Fenicottero: esterno in pineta'),
            ('camping-village-sena-arrubia-casa-fenicottero-esterno-03', 'Casa Fenicottero: veranda con scalini'),
            ('camping-village-sena-arrubia-casa-fenicottero-veranda-01', 'Casa Fenicottero: veranda in legno con fioriere'),
            ('camping-village-sena-arrubia-casa-fenicottero-esterno-04', 'Fenicottero (2023): case mobili in pineta'),
        ],
        ambienti=[
            ('Zona giorno', ('camping-village-sena-arrubia-casa-fenicottero-cucina-01', 'Casa Fenicottero: cucina e divano'), [('divano-letto', 'Divano'), ('cucina', 'Angolo cottura attrezzato'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('microonde', 'Forno a microonde'), ('clima', 'Aria condizionata'), ('tv', 'TV'), ('wifi', 'Wi-Fi')]),
            ('Camera matrimoniale', ('camping-village-sena-arrubia-casa-fenicottero-plus-camera-01', 'Fenicottero Plus: camera matrimoniale'), [('matrimoniale', 'Letto matrimoniale'), ('doccia', 'Accesso diretto al bagno'), ('zanzariera', 'Zanzariere')]),
            ('Due camere con letti singoli', ('camping-village-sena-arrubia-casa-fenicottero-plus-cameretta-03', 'Fenicottero Plus: cameretta, variante'), [('singolo', '2 letti singoli 80 × 190 cm per camera'), ('zanzariera', 'Zanzariere')]),
            ('Bagno e WC separati', ('camping-village-sena-arrubia-casa-fenicottero-plus-bagno-01', 'Fenicottero Plus: bagno con doccia'), [('doccia', 'Box doccia e lavabo'), ('wc', 'WC in un ambiente a parte')]),
            ('Veranda', ('camping-village-sena-arrubia-casa-fenicottero-veranda-02', 'Casa Fenicottero: veranda coperta'), [('veranda', 'In legno, coperta'), ('tavolo', 'Tavolo e sedie'), ('chiave', 'Cancelletto di sicurezza')]),
        ],
        evidenza='<strong>WC separato dal bagno.</strong> Doccia e lavabo da una parte, WC dall’altra: due persone possono usarli insieme.',
        dotazioni=dict(
            cucina=[('cucina', 'Angolo cottura attrezzato'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('microonde', 'Forno a microonde'), ('stoviglie', 'Stoviglie per 6 persone')],
            dormire=[('matrimoniale', 'Letto matrimoniale'), ('singolo', '4 letti singoli 80 × 190 cm'), ('coperta', 'Cuscini e coperte'), ('zanzariera', 'Zanzariere')],
            bagno=[('doccia', 'Box doccia e lavabo'), ('wc', 'WC in un ambiente a parte')],
            fuori=[('clima', 'Aria condizionata', 'Mai condizionatori accesi senza nessuno dentro.'), ('veranda', 'Veranda in legno coperta'), ('tavolo', 'Tavolo e sedie'), ('chiave', 'Cancelletto di sicurezza'), ('scopa', 'Kit pulizie'), ('stendino', 'Stendino'), ('tv', 'TV'), ('wifi', 'Wi-Fi')],
        ),
    ),
    dict(
        id='fenicottero-plus', file='casa-mobile-fenicottero-plus.html', tipo='Casa mobile', nome='Fenicottero Plus',
        metri=('250 m', '200 m', '100 m', '200 m'),
        persone=6, mq='36,4 m²', camere=3, camere_sotto='camere',
        quarto=('separato', 'Sì', 'WC separato dal bagno'),
        lead='La più grande: zona giorno di 17,5 m² con divano e angolo cottura, due camere con letti singoli e una matrimoniale con accesso diretto al bagno. Il bagno è diviso in due ambienti.',
        desc='Casa mobile Fenicottero Plus: 6 persone, 36,4 m², tre camere, WC separato, aria condizionata e veranda coperta nella pineta di Arborea.',
        mosaico=[
            ('camping-village-sena-arrubia-casa-fenicottero-plus-esterno-02', 'Fenicottero Plus: esterno con veranda coperta'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-02', 'Fenicottero Plus: zona giorno luminosa'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-camera-01', 'Fenicottero Plus: camera matrimoniale'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-cameretta-01', 'Fenicottero Plus: cameretta con due letti'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-cucina-01', 'Fenicottero Plus: cucina e soggiorno'),
        ],
        gallery=[
            ('camping-village-sena-arrubia-casa-fenicottero-plus-esterno-02', 'Fenicottero Plus: esterno con veranda coperta'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-veranda-01', 'Fenicottero Plus: veranda coperta'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-01', 'Fenicottero Plus: zona giorno con divano blu'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-camera-01', 'Fenicottero Plus: camera matrimoniale'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-cameretta-01', 'Fenicottero Plus: cameretta con due letti'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-cucina-01', 'Fenicottero Plus: cucina e soggiorno'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-03', 'Fenicottero Plus: divano e cucina'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-04', 'Fenicottero Plus: tavolo e disimpegno'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-cameretta-02', 'Fenicottero Plus: cameretta, luce scura'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-05', 'Fenicottero Plus: zona giorno, campo largo'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-camera-02', 'Fenicottero Plus: camera matrimoniale, variante'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-06', 'Fenicottero Plus: zona pranzo e bagno'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-07', 'Fenicottero Plus: soggiorno con orchidea'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-bagno-01', 'Fenicottero Plus: bagno con doccia'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-cameretta-03', 'Fenicottero Plus: cameretta, variante'),
            ('camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-02', 'Fenicottero Plus: zona giorno luminosa'),
        ],
        ambienti=[
            ('Zona giorno', ('camping-village-sena-arrubia-casa-fenicottero-plus-zona-giorno-07', 'Fenicottero Plus: soggiorno con orchidea'), [('divano-letto', 'Divano'), ('cucina', 'Angolo cottura attrezzato'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('microonde', 'Forno a microonde'), ('clima', 'Aria condizionata'), ('tv', 'TV'), ('wifi', 'Wi-Fi')]),
            ('Camera matrimoniale', ('camping-village-sena-arrubia-casa-fenicottero-plus-camera-01', 'Fenicottero Plus: camera matrimoniale'), [('matrimoniale', 'Letto matrimoniale'), ('doccia', 'Accesso diretto al bagno'), ('zanzariera', 'Zanzariere')]),
            ('Due camere con letti singoli', ('camping-village-sena-arrubia-casa-fenicottero-plus-cameretta-03', 'Fenicottero Plus: cameretta, variante'), [('singolo', '2 letti singoli 80 × 190 cm per camera'), ('zanzariera', 'Zanzariere')]),
            ('Bagno e WC separati', ('camping-village-sena-arrubia-casa-fenicottero-plus-bagno-01', 'Fenicottero Plus: bagno con doccia'), [('doccia', 'Box doccia e lavabo'), ('wc', 'WC in un ambiente a parte')]),
            ('Veranda', ('camping-village-sena-arrubia-casa-fenicottero-plus-veranda-01', 'Fenicottero Plus: veranda coperta'), [('veranda', 'In legno, coperta'), ('tavolo', 'Tavolo e sedie'), ('chiave', 'Cancelletto di sicurezza')]),
        ],
        evidenza='<strong>WC separato dal bagno.</strong> Doccia e lavabo da una parte, WC dall’altra: due persone possono usarli insieme.',
        dotazioni=dict(
            cucina=[('cucina', 'Angolo cottura attrezzato'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('microonde', 'Forno a microonde'), ('stoviglie', 'Stoviglie per 6 persone')],
            dormire=[('matrimoniale', 'Letto matrimoniale'), ('singolo', '4 letti singoli 80 × 190 cm'), ('coperta', 'Cuscini e coperte'), ('zanzariera', 'Zanzariere')],
            bagno=[('doccia', 'Box doccia e lavabo'), ('wc', 'WC in un ambiente a parte')],
            fuori=[('clima', 'Aria condizionata', 'Mai condizionatori accesi senza nessuno dentro.'), ('veranda', 'Veranda in legno coperta'), ('tavolo', 'Tavolo e sedie'), ('chiave', 'Cancelletto di sicurezza'), ('scopa', 'Kit pulizie'), ('stendino', 'Stendino'), ('tv', 'TV'), ('wifi', 'Wi-Fi')],
        ),
    ),
    dict(
        id='tenda-safari', file='tenda-lodge-safari.html', tipo='Tenda lodge', nome='Safari',
        metri=('350 m', '280 m', '200 m', '100 m'),
        persone=5, mq='27 m²', camere=2, camere_sotto='camere',
        quarto=('tavolo', 'Sì', 'tavolo e sedie fuori'),
        lead='I comfort di una casa per chi ama la vita all’aria aperta. Una camera matrimoniale, una cameretta con letto singolo e letto a castello, cucina attrezzata e bagno con doccia. L’ingresso si chiude con la zip.',
        desc='Tenda Lodge Safari: 5 persone, 27 m², due camere, cucina e bagno privato, nella pineta di Arborea.',
        mosaico=[
            ('camping-village-sena-arrubia-tenda-safari-esterno-01', 'Tenda Safari: esterno tra i pini'),
            ('camping-village-sena-arrubia-tenda-safari-zona-giorno-01', 'Tenda Safari: zona pranzo'),
            ('camping-village-sena-arrubia-tenda-safari-cucina-01', 'Tenda Safari: angolo cottura'),
            ('camping-village-sena-arrubia-tenda-safari-camera-01', 'Tenda Safari: camera matrimoniale'),
            ('camping-village-sena-arrubia-tenda-safari-cameretta-01', 'Tenda Safari: cameretta con letto a castello'),
        ],
        gallery=[
            ('camping-village-sena-arrubia-tenda-safari-esterno-01', 'Tenda Safari: esterno tra i pini'),
            ('camping-village-sena-arrubia-tenda-safari-zona-giorno-01', 'Tenda Safari: zona pranzo'),
            ('camping-village-sena-arrubia-tenda-safari-cucina-01', 'Tenda Safari: angolo cottura'),
            ('camping-village-sena-arrubia-tenda-safari-camera-01', 'Tenda Safari: camera matrimoniale'),
            ('camping-village-sena-arrubia-tenda-safari-cameretta-01', 'Tenda Safari: cameretta con letto a castello'),
            ('camping-village-sena-arrubia-tenda-safari-veranda-02', 'Tenda Safari: ingresso e veranda in legno'),
            ('camping-village-sena-arrubia-tenda-safari-esterno-02', 'Tenda Safari: esterno in pineta, controluce'),
            ('camping-village-sena-arrubia-tenda-safari-bagno-01', 'Tenda Safari: bagno'),
        ],
        ambienti=[
            ('Cucina', ('camping-village-sena-arrubia-tenda-safari-cucina-01', 'Tenda Safari: angolo cottura'), [('cucina', 'Piano cottura e lavello'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('stoviglie', 'Stoviglie')]),
            ('Camera matrimoniale', ('camping-village-sena-arrubia-tenda-safari-camera-01', 'Tenda Safari: camera matrimoniale'), [('matrimoniale', 'Letto matrimoniale')]),
            ('Cameretta', ('camping-village-sena-arrubia-tenda-safari-cameretta-01', 'Tenda Safari: cameretta con letto a castello'), [('singolo', 'Letto singolo'), ('castello', 'Letto a castello')]),
            ('Bagno', ('camping-village-sena-arrubia-tenda-safari-bagno-01', 'Tenda Safari: bagno'), [('doccia', 'Doccia e lavabo'), ('wc', 'WC')]),
            ('Fuori', ('camping-village-sena-arrubia-tenda-safari-esterno-01', 'Tenda Safari: esterno tra i pini'), [('tavolo', 'Tavolo e sedie'), ('chiave', 'Ingresso con chiusura a zip')]),
        ],
        dotazioni=dict(
            cucina=[('cucina', 'Piano cottura e lavello'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('stoviglie', 'Stoviglie per 5 persone')],
            dormire=[('matrimoniale', 'Letto matrimoniale'), ('singolo', 'Letto singolo'), ('castello', 'Letto a castello'), ('coperta', 'Cuscini e coperte')],
            bagno=[('doccia', 'Doccia e lavabo'), ('wc', 'WC')],
            fuori=[('tavolo', 'Tavolo e sedie all’esterno'), ('chiave', 'Ingresso con chiusura a zip'), ('scopa', 'Kit pulizie'), ('stendino', 'Stendino')],
        ),
    ),
    dict(
        id='tenda-oasi', file='tenda-lodge-oasi.html', tipo='Tenda lodge', nome='Oasi',
        metri=('300 m', '200 m', '150 m', '100 m'),
        persone=5, mq='27 m²', camere=2, camere_sotto='camere',
        quarto=('chiave', 'Sì', 'si chiude a chiave'),
        lead='L’atmosfera del campeggio senza rinunciare ai comfort di casa. Una camera matrimoniale, una cameretta con letto singolo e letto a castello, cucina attrezzata e bagno privato. Si chiude a chiave.',
        desc='Tenda Lodge Oasi: 5 persone, 27 m², due camere, cucina e bagno privato, chiudibile a chiave, nella pineta di Arborea.',
        mosaico=[
            ('camping-village-sena-arrubia-tenda-oasi-esterno-01', 'Tenda Oasi: veranda con bicicletta sotto il pino'),
            ('camping-village-sena-arrubia-tenda-oasi-cucina-01', 'Tenda Oasi: cucina e zona pranzo'),
            ('camping-village-sena-arrubia-tenda-oasi-camera-01', 'Tenda Oasi: camera'),
            ('camping-village-sena-arrubia-tenda-oasi-cameretta-01', 'Tenda Oasi: cameretta con letto a castello'),
            ('camping-village-sena-arrubia-tenda-oasi-bagno-01', 'Tenda Oasi: bagno'),
        ],
        gallery=[
            ('camping-village-sena-arrubia-tenda-oasi-esterno-01', 'Tenda Oasi: veranda con bicicletta sotto il pino'),
            ('camping-village-sena-arrubia-tenda-oasi-cucina-01', 'Tenda Oasi: cucina e zona pranzo'),
            ('camping-village-sena-arrubia-tenda-oasi-camera-01', 'Tenda Oasi: camera'),
            ('camping-village-sena-arrubia-tenda-oasi-cameretta-01', 'Tenda Oasi: cameretta con letto a castello'),
            ('camping-village-sena-arrubia-tenda-oasi-bagno-01', 'Tenda Oasi: bagno'),
            ('camping-village-sena-arrubia-tenda-oasi-esterno-02', 'Tenda Oasi: esterno in pineta'),
        ],
        ambienti=[
            ('Cucina', ('camping-village-sena-arrubia-tenda-oasi-cucina-01', 'Tenda Oasi: cucina e zona pranzo'), [('cucina', 'Cucina attrezzata'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('stoviglie', 'Stoviglie')]),
            ('Camera matrimoniale', ('camping-village-sena-arrubia-tenda-oasi-camera-01', 'Tenda Oasi: camera'), [('matrimoniale', 'Letto matrimoniale')]),
            ('Cameretta', ('camping-village-sena-arrubia-tenda-oasi-cameretta-01', 'Tenda Oasi: cameretta con letto a castello'), [('singolo', 'Letto singolo'), ('castello', 'Letto a castello')]),
            ('Bagno', ('camping-village-sena-arrubia-tenda-oasi-bagno-01', 'Tenda Oasi: bagno'), [('doccia', 'Doccia e lavabo'), ('wc', 'WC')]),
            ('Fuori', ('camping-village-sena-arrubia-tenda-oasi-esterno-01', 'Tenda Oasi: veranda con bicicletta sotto il pino'), [('ombrellone', 'Ombrellone'), ('tavolo', 'Tavolo e sedie'), ('chiave', 'Cancelletto di sicurezza')]),
        ],
        dotazioni=dict(
            cucina=[('cucina', 'Cucina attrezzata'), ('frigorifero', 'Frigo grande con freezer altezza 140 cm'), ('stoviglie', 'Stoviglie per 5 persone')],
            dormire=[('matrimoniale', 'Letto matrimoniale'), ('singolo', 'Letto singolo'), ('castello', 'Letto a castello'), ('coperta', 'Cuscini e coperte')],
            bagno=[('doccia', 'Doccia e lavabo'), ('wc', 'WC')],
            fuori=[('chiave', 'Si chiude a chiave'), ('ombrellone', 'Ombrellone, tavolo e sedie'), ('veranda', 'Veranda con cancelletto di sicurezza'), ('scopa', 'Kit pulizie'), ('stendino', 'Stendino')],
        ),
    ),
]


# Ellissi sulla mappa nuova (Mappa/posizione-alloggi-codice.txt). Una per scheda; la Oasi ne ha due.
POSIZIONI = {
    'giglio': '<svg aria-hidden="true"><mask id="posizione"><rect width="100%" height="100%" fill="#fff"/><ellipse cx="38.4%" cy="62.7%" rx="12.7%" ry="14.2%"/></mask><rect width="100%" height="100%" fill="#280e0a" opacity=".38" mask="url(#posizione)"/><ellipse cx="38.4%" cy="62.7%" rx="12.7%" ry="14.2%" fill="none" stroke="var(--se-cotto)" stroke-width="3"/></svg>',
    'fenicottero': '<svg aria-hidden="true"><mask id="posizione"><rect width="100%" height="100%" fill="#fff"/><ellipse cx="40.7%" cy="66.3%" rx="9.8%" ry="11.45%"/></mask><rect width="100%" height="100%" fill="#280e0a" opacity=".38" mask="url(#posizione)"/><ellipse cx="40.7%" cy="66.3%" rx="9.8%" ry="11.45%" fill="none" stroke="var(--se-cotto)" stroke-width="3"/></svg>',
    'fenicottero-plus': '<svg aria-hidden="true"><mask id="posizione"><rect width="100%" height="100%" fill="#fff"/><ellipse cx="40.7%" cy="66.3%" rx="9.8%" ry="11.45%"/></mask><rect width="100%" height="100%" fill="#280e0a" opacity=".38" mask="url(#posizione)"/><ellipse cx="40.7%" cy="66.3%" rx="9.8%" ry="11.45%" fill="none" stroke="var(--se-cotto)" stroke-width="3"/></svg>',
    'sunset-comfort': '<svg aria-hidden="true"><mask id="posizione"><rect width="100%" height="100%" fill="#fff"/><ellipse cx="39.8%" cy="73%" rx="7.7%" ry="8.55%"/></mask><rect width="100%" height="100%" fill="#280e0a" opacity=".38" mask="url(#posizione)"/><ellipse cx="39.8%" cy="73%" rx="7.7%" ry="8.55%" fill="none" stroke="var(--se-cotto)" stroke-width="3"/></svg>',
    'sunset-comfort-plus': '<svg aria-hidden="true"><mask id="posizione"><rect width="100%" height="100%" fill="#fff"/><ellipse cx="40.1%" cy="69.4%" rx="9.7%" ry="10%"/></mask><rect width="100%" height="100%" fill="#280e0a" opacity=".38" mask="url(#posizione)"/><ellipse cx="40.1%" cy="69.4%" rx="9.7%" ry="10%" fill="none" stroke="var(--se-cotto)" stroke-width="3"/></svg>',
    'tenda-safari': '<svg aria-hidden="true"><mask id="posizione"><rect width="100%" height="100%" fill="#fff"/><ellipse cx="69.5%" cy="59.4%" rx="10.15%" ry="13.35%"/></mask><rect width="100%" height="100%" fill="#280e0a" opacity=".38" mask="url(#posizione)"/><ellipse cx="69.5%" cy="59.4%" rx="10.15%" ry="13.35%" fill="none" stroke="var(--se-cotto)" stroke-width="3"/></svg>',
    'tenda-oasi': '<svg aria-hidden="true"><mask id="posizione"><rect width="100%" height="100%" fill="#fff"/><ellipse cx="63.9%" cy="61.5%" rx="7.1%" ry="9.15%"/><ellipse cx="49.9%" cy="74.2%" rx="8.05%" ry="7.3%"/></mask><rect width="100%" height="100%" fill="#280e0a" opacity=".38" mask="url(#posizione)"/><ellipse cx="63.9%" cy="61.5%" rx="7.1%" ry="9.15%" fill="none" stroke="var(--se-cotto)" stroke-width="3"/><ellipse cx="49.9%" cy="74.2%" rx="8.05%" ry="7.3%" fill="none" stroke="var(--se-cotto)" stroke-width="3"/></svg>',
}


def scheda(a):
    nome_pieno = f'{a["tipo"]} {a["nome"]}'
    art = 'della casa mobile' if a['tipo'] == 'Casa mobile' else 'della tenda lodge'
    gallery = a['gallery']
    pos = {}
    for i, (f, _) in enumerate(gallery):
        pos.setdefault(f, i)
    mos = ''
    for i, (f, d) in enumerate(a['mosaico']):
        if i == 0:
            tag = img_web(f, d, sizes_cover(f, 'mosaico_grande'), lazy=False, fetchpriority='high')
        else:
            tag = img_web(f, d, sizes_cover(f, 'mosaico_piccola'), lazy=False)
        mos += f'\n      <button type="button" data-foto="{pos[f]}">{tag}</button>'
    amb = ''
    for n, (t, fi, voci) in enumerate(a['ambienti'], 1):
        if fi is None:
            fo = '<div class="ambiente__foto ambiente__foto--vuota"></div>'
        else:
            f, alt = fi
            fo = f'<div class="ambiente__foto">{img_web(f, alt, sizes_cover(f, "ambiente"))}</div>'
        amb += f'''
          <div class="ambiente appare">
            {fo}
            <div><h3 data-n="{n}"><span class="num">{n}</span>{t}</h3>
              <ul>{''.join(pill(*v) for v in voci)}</ul></div>
          </div>'''
    ev = (f'\n            <div class="pianta__evidenza">{ic("separato")}<span>{a["evidenza"]}</span></div>'
          if a.get('evidenza') else '')
    lodge = a['tipo'] == 'Tenda lodge'
    leg = '<span><i style="background:var(--se-bianco)"></i>Ambienti</span>'
    if a.get('evidenza'):
        leg += '<span><i style="background:color-mix(in srgb,var(--se-cielo) 18%,var(--se-bianco))"></i>WC indipendente</span>'
    if lodge:
        leg += '<span><i style="background:repeating-linear-gradient(45deg,var(--se-sabbia) 0 3px,var(--se-bianco) 3px 6px)"></i>Pedana</span>'
    leg += '<span>Tocca un ambiente per vedere cosa c’è</span><span>Schema indicativo dalla pianta del produttore</span>'
    pianta = f'''
        <figure class="pianta{' pianta--verticale' if lodge else ''} appare" style="margin:0 0 18px" aria-label="Pianta {art} {a['nome']}">
          {PIANTE[a['id']]()}
          <figcaption>{ev}
            <div class="pianta__legenda">{leg}</div>
          </figcaption>
        </figure>'''
    d = a['dotazioni']
    dot = ''.join(f'<h3>{t}</h3><ul class="dotazioni-l">{"".join(pill(*v) for v in d[k])}</ul>\n    '
                  for k, t in [('cucina', 'Cucina'), ('dormire', 'Dormire'), ('bagno', 'Bagno'), ('fuori', 'Casa e fuori')])
    fl = ',\n    '.join(
        "['{p}', t('{c}')]".format(
            p=percorso(f, massima=True),
            c=c.replace('\\', '\\\\').replace("'", "\\'"),
        )
        for f, c in gallery)
    qi, qs, qt = a['quarto']
    dove = {
        100: 'Sul lato dello stagno, dove si fa colazione con i fenicotteri.',
        200: 'Al centro del campeggio, all’ombra della pineta.',
        300: 'Verso il mare, la più vicina a piscina e spiaggia.',
        400: 'Vicino al parcheggio interno e all’ingresso del campeggio.',
    }
    spiaggia, piscina, sport, ristorante = a['metri']
    pin = POSIZIONI[a['id']]
    alt_mappa = 'Mappa del campeggio con la zona della casa mobile' if a['tipo'] == 'Casa mobile' else 'Mappa del campeggio con la zona della tenda'
    zona = a.get('zona')
    nota_zona = f'<p style="margin:14px 0 0">Zona {zona}. {dove[zona]}</p>' if zona else ''
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{nome_pieno} · S'Ena Arrubia Camping Village</title>
<meta name="description" content="{a['desc']}">
<meta name="robots" content="noindex">
<!-- BOZZA V2: generata da genera-schede.py, non modificare a mano -->
<link rel="icon" href="assets/brand/pittogramma-ufficiale.svg">
<link rel="stylesheet" href="assets/css/tokens.css">
<link rel="stylesheet" href="assets/css/sito.css">
<link rel="stylesheet" href="css/v2.css">
</head>
<body class="pagina-chiara">
<div data-testata></div>

<main>
  <!-- FOTO ----------------------------------------------------------->
  <section class="scheda-apertura contenitore" aria-label="Foto">
    <nav class="briciole" aria-label="Sei qui" style="color:var(--se-fg-muted)"><a href="./">Home</a><span aria-hidden="true">/</span><a href="alloggi">Alloggi</a><span aria-hidden="true">/</span><span>{a['nome']}</span></nav>
    <div class="mosaico" id="mosaico">{mos}
      <div class="mosaico__tutte"><button type="button" class="btn" data-foto="0">{ic('griglia')}Tutte le {len(gallery)} foto</button></div>
    </div>
  </section>

  <div class="contenitore scheda">
    <div class="scheda__principale">
      <!-- TESTA ------------------------------------------------------->
      <header class="scheda__testa">
        <p class="occhiello">{a['tipo']}</p>
        <h1>{a['nome']}</h1>
        <p class="lead">{a['lead']}</p>
        <div class="in-breve">
          <div class="appare">{ic('persone')}<strong>{a['persone']}</strong><span>persone</span></div>
          <div class="appare">{ic('superficie')}<strong>{a['mq']}</strong><span>più la veranda</span></div>
          <div class="appare">{ic('camera')}<strong>{a['camere']}</strong><span>{a['camere_sotto']}</span></div>
          <div class="appare">{ic(qi)}<strong>{qs}</strong><span>{qt}</span></div>
        </div>
        <div class="bottoni-i">
          <button type="button" class="chip-i" data-apri="cassetto-condizioni"><span class="chip-i__i" aria-hidden="true">i</span>Condizioni di prenotazione</button>
          <button type="button" class="chip-i" data-apri="cassetto-dotazioni"><span class="chip-i__i" aria-hidden="true">i</span>Tutte le dotazioni</button>
          <a class="chip-i" href="#t-amb"><span class="chip-i__i" aria-hidden="true" style="font-style:normal">⌂</span>Guarda la pianta</a>
        </div>
      </header>

      <!-- COM'È FATTA ------------------------------------------------->
      <section class="scheda__blocco" aria-labelledby="t-amb">
        <h2 id="t-amb" data-righe>Com’è fatta</h2>
        <p class="sotto">La pianta e, ambiente per ambiente, cosa trovi.</p>{pianta}
        <div class="ambienti">{amb}
        </div>
      </section>

      <!-- V2 · COMPRESO E NON COMPRESO ----------------------------------->
      <section class="scheda__blocco" aria-labelledby="t-tar">
        <h2 id="t-tar" data-righe>Cosa è compreso, <em>e cosa no</em></h2>
        <p class="sotto">Così sai prima cosa portare da casa e cosa si paga a parte.</p>
        <div class="compreso" id="compreso"></div>
      </section>

      <!-- ORARI ----------------------------------------------------->
      <section class="scheda__blocco" aria-labelledby="t-ora">
        <h2 id="t-ora" data-righe>Orari di arrivo e partenza</h2>
        <p class="sotto">La giornata dalle 8 alle 22.</p>
        <div class="orari" id="orari" aria-hidden="true">
          <div class="orari__linea">
            <span class="orari__tratto orari__tratto--out" style="left:0;width:17.86%"></span>
            <span class="orari__tratto orari__tratto--late" style="left:17.86%;width:53.57%"></span>
            <span class="orari__tratto orari__tratto--in" style="left:60.71%;width:25%"></span>
          </div>
          <div class="orari__ore"><span style="left:0%">8:00</span><span style="left:17.86%">10:30</span><span style="left:35.7%">13:00</span><span style="left:60.71%">16:30</span><span style="left:71.43%">18:00</span><span style="left:85.71%">20:00</span><span style="left:100%">22:00</span></div>
        </div>
        <div class="orari__voci">
          <div class="appare"><span class="pallino" style="background:var(--se-minio)"><svg class="ic"><use href="{IC}#arrivo"/></svg></span><div><strong>16:30 – 20:00</strong><span>Check-in. L’alloggio è pronto dalle 16:30.</span></div></div>
          <div class="appare"><span class="pallino" style="background:var(--se-cotto)"><svg class="ic"><use href="{IC}#partenza"/></svg></span><div><strong>Entro le 10:30</strong><span>Check-out, il giorno della partenza.</span></div></div>
          <div class="appare"><span class="pallino" style="background:var(--se-sabbia);color:var(--se-cotto)"><svg class="ic"><use href="{IC}#orologio"/></svg></span><div><strong>Fino alle 18:00 · € 30</strong><span>Late check-out, se disponibile. Si chiede in reception il giorno prima.</span></div></div>
        </div>
      </section>

      <!-- V2 · DOVE SI TROVA ---------------------------------------------->
      <section class="scheda__blocco" aria-labelledby="t-pos">
        <h2 id="t-pos" data-righe>Dove si trova nel campeggio</h2>
        <p class="sotto">La zona e quanto cammini per arrivare a mare, piscina e servizi.</p>
        <div class="posizione">
          <a class="posizione__mappa appare" href="mappa" aria-label="Apri la mappa del campeggio">{img_web('mappa', alt_mappa, sizes_cover('mappa', 'posizione'))}{pin}</a>
          <div class="appare">
            <ul class="distanze">
              <li><img src="assets/icone/spiaggia-cani.svg" alt=""><span>Spiaggia</span><strong>{spiaggia}</strong></li>
              <li><img src="assets/icone/piscina.svg" alt=""><span>Piscina</span><strong>{piscina}</strong></li>
              <li><img src="assets/icone/campo-calcio.svg" alt=""><span>Area sportiva</span><strong>{sport}</strong></li>
              <li><img src="assets/icone/ristorante.svg" alt=""><span>Ristorante e bar</span><strong>{ristorante}</strong></li>
            </ul>
            {nota_zona}
          </div>
        </div>
      </section>

      <!-- SERVIZI GRATUITI ------------------------------------------>
      <section class="scheda__blocco" aria-labelledby="t-grat">
        <h2 id="t-grat" data-righe>Gratis nel campeggio</h2>
        <p class="sotto">Per tutti gli ospiti, senza costi in più.</p>
        <ul class="griglia-ic">
          <li class="appare"><span><svg class="ic"><use href="{IC}#wifi"/></svg></span><span>Wi-Fi<small>Al ristorante e al Chiosco bar in piscina</small></span></li>
          <li class="appare"><img src="assets/icone/spiaggia-cani.svg" alt=""><span>Spiaggia libera e Dog Beach</span></li>
          <li class="appare"><img src="assets/icone/campo-calcio.svg" alt=""><span>Calcetto</span></li>
          <li class="appare"><img src="assets/icone/beach-tennis-volley.svg" alt=""><span>Beach volley</span></li>
          <li class="appare"><img src="assets/icone/area-cani.svg" alt=""><span>Dog Area</span></li>
          <li class="appare"><img src="assets/icone/doccia-cani.svg" alt=""><span>Doccia per cani</span></li>
          <li class="appare"><img src="assets/icone/parco-giochi.svg" alt=""><span>Area giochi bambini</span></li>
          <li class="appare"><img src="assets/icone/barbecue.svg" alt=""><span>Aree barbecue<small>Solo carbonella</small></span></li>
        </ul>
        <h3 style="margin:36px 0 14px;font-size:1.05rem;font-weight:800">Da scaricare</h3>
        <ul class="documenti" id="documenti"></ul>
      </section>
    </div>

    <!-- PRENOTA (laterale) ----------------------------------------->
    <aside class="scheda__lato">
      <form class="box-prenota" id="box-prenota" data-prenota="{a['id']}" novalidate aria-label="Verifica disponibilità {art} {a['nome']}">
        <div class="box-prenota__testa"><strong>{nome_pieno}</strong><span>Fino a {a['persone']} persone</span></div>
        <div class="box-prenota__date">
          <label>Arrivo<input type="date" data-arrivo required></label>
          <label>Partenza<input type="date" data-partenza required></label>
        </div>
        <div class="contatore" data-conta="adulti">
          <span class="contatore__nome">Adulti<small>Dai 18 anni</small></span>
          <span class="contatore__ctrl"><button type="button" class="tondo" data-meno aria-label="Meno adulti"><svg class="ic"><use href="{IC}#meno"/></svg></button><output>2</output><button type="button" class="tondo" data-piu aria-label="Più adulti"><svg class="ic"><use href="{IC}#piu"/></svg></button></span>
        </div>
        <div class="contatore" data-conta="bambini">
          <span class="contatore__nome">Bambini<small>Da 0 a 17 anni</small></span>
          <span class="contatore__ctrl"><button type="button" class="tondo" data-meno aria-label="Meno bambini"><svg class="ic"><use href="{IC}#meno"/></svg></button><output>0</output><button type="button" class="tondo" data-piu aria-label="Più bambini"><svg class="ic"><use href="{IC}#piu"/></svg></button></span>
        </div>
        <div class="eta-bimbi" data-eta hidden></div>
        <p class="box-prenota__errore" data-errore role="alert"></p>
        <button type="submit" class="btn btn--pieno">Verifica disponibilità e prezzi</button>
        <p class="box-prenota__nota">Si apre il nostro sistema di prenotazione.<br>Preferisci parlarci? <a href="https://www.senarrubia.com/richiesta-disponibilita/" target="_blank" rel="noopener">Richiedi un preventivo</a></p>
        <div class="box-prenota__contatti"><a href="tel:+390783809011"><svg class="ic"><use href="{IC}#telefono"/></svg>Chiama</a><span aria-hidden="true">·</span><a href="https://wa.me/393456191288"><svg class="ic"><use href="{IC}#mail"/></svg>WhatsApp</a></div>
      </form>
    </aside>
  </div>

  <!-- ALTRE --------------------------------------------------------->
  <section class="sezione sezione--sabbia" aria-labelledby="t-altre">
    <div class="contenitore">
      <div class="intesta">
        <div><p class="occhiello">Anche per {a['persone']} persone</p><h2 class="titolo-l" id="t-altre" data-righe>Potrebbero piacerti anche</h2></div>
        <a class="link-freccia" href="alloggi?ospiti={a['persone']}">Confrontali tutti {ic('freccia')}</a>
      </div>
      <div class="altre" id="altre" data-alloggio="{a['id']}" data-ospiti="{a['persone']}"></div>
    </div>
  </section>
</main>

<div data-piede></div>

<aside class="cassetto" id="cassetto-condizioni" role="dialog" aria-modal="true" aria-labelledby="t-cond" hidden>
  <div class="cassetto__testa"><h2 id="t-cond"><span class="chip-i__i" aria-hidden="true">i</span>Condizioni di prenotazione</h2><button type="button" class="tondo cassetto__chiudi" aria-label="Chiudi"><svg class="ic"><use href="{IC}#chiudi"/></svg></button></div>
  <div class="cassetto__corpo"><dl class="lista-def" id="condizioni"></dl><h3>Il regolamento completo</h3><ul class="documenti" data-documenti="regolamento"></ul></div>
</aside>
<aside class="cassetto" id="cassetto-dotazioni" role="dialog" aria-modal="true" aria-labelledby="t-dot" hidden>
  <div class="cassetto__testa"><h2 id="t-dot"><span class="chip-i__i" aria-hidden="true">i</span>Dotazioni {art} {a['nome']}</h2><button type="button" class="tondo cassetto__chiudi" aria-label="Chiudi"><svg class="ic"><use href="{IC}#chiudi"/></svg></button></div>
  <div class="cassetto__corpo">
    {dot}<h3>Non compreso</h3><ul class="dotazioni-l">{pill('biancheria', 'Lenzuola e asciugamani')}{pill('no', 'Teli mare, carta igienica')}</ul>
  </div>
</aside>

<!-- barra prenota su telefono -->
<div class="barra-mobile" id="barra-mobile">
  <div><strong>{nome_pieno}</strong><span>{a['persone']} persone · {a['mq']}</span></div>
  <a class="btn btn--pieno" href="#box-prenota">Verifica date</a>
</div>

<!-- lightbox -->
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Foto {art} {a['nome']}" hidden>
  <div class="lightbox__testa"><span id="lb-n"></span><button type="button" data-lb="chiudi" aria-label="Chiudi"><svg class="ic"><use href="{IC}#chiudi"/></svg></button></div>
  <div class="lightbox__scena"><img id="lb-img" alt=""></div>
  <div>
    <p class="lightbox__didascalia" id="lb-dida"></p>
    <div class="lightbox__nav"><button type="button" data-lb="-1" aria-label="Foto precedente"><svg class="ic" style="transform:scaleX(-1)"><use href="{IC}#freccia"/></svg></button><button type="button" data-lb="1" aria-label="Foto successiva"><svg class="ic"><use href="{IC}#freccia"/></svg></button></div>
  </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/SplitText.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="js/catalogo.js"></script>
<script src="js/dati.js"></script>
<script src="js/foto-web.js"></script>
<script src="js/foto-tag.js"></script>
<script>window.FOTO_SCHEDA = [
    {fl},
  ];</script>
<script src="js/scheda.js"></script>
<script src="js/sito.js"></script>
<script src="js/v2.js"></script>
</body>
</html>
'''


for a in ALLOGGI:
    (QUI / a['file']).write_text(scheda(a), encoding='utf-8')
    print('scritta', a['file'])
