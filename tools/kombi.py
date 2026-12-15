"""Fasst Sektions-Demos zusammen, entfernt gestrichene und schreibt die geordnete Liste
für die Übersicht (tools/sektionen.json).

Läuft NACH den Generatoren sektionen_a–d.py (die erzeugen pro Figma-Sektion eine Seite):
    cd tools && for f in sektionen_?.py; do python3 $f; done && python3 kombi.py && python3 uebersicht.py

Pro Gruppe: Markup + Notizen der Quellseiten werden untereinander auf eine Seite gesetzt,
CSS/PHP/JS der Quellen in den Zielordner verschoben, die Quellordner gelöscht.
"""
import json, os, re, shutil
from seite import seite, ROOT

S = os.path.join(ROOT, 'sektionen')

# Ziel-Slug, Titel, Beschreibung, [(Quell-Slug, Variantenname)]
GRUPPEN = [
    ('hero-text-karte', 'Hero', 'Startseiten-Hero: Bild, Titel, Button und Info-Karte.', [('hero-text-karte', None)]),
    ('hero-2nd-level', 'Hero 2nd Level', 'Einstieg für Unterseiten: Seitentitel, Lead, Bild mit Kennzahlen.', [('hero-2nd-level', None)]),
    ('bild-und-text', 'Bild und Text', 'Bild und Text nebeneinander – Bild links oder rechts.',
     [('bild-text-rechts', 'Bild rechts, Text links'), ('bild-text-links', 'Bild links, Text rechts')]),
    ('bild-text-telefon', 'Bild und Text mit Telefon', 'Dunkle Sektion mit Bild und Telefonnummer.', [('bild-text-telefon', None)]),
    ('bild-mit-karte', 'Bild mit Karte', 'Grosses Bild mit überlappender Karte.', [('bild-mit-karte', None)]),
    ('bild-mit-karte-kompakt', 'Bild mit Karte – kompakt', 'Kompakte Variante mit Karte im Bild.', [('bild-mit-karte-kompakt', None)]),
    ('karten', 'Karten', 'Drei Textkarten mit Link in einer Reihe.', [('einstiegskarten', None)]),
    ('raster-mit-tabs', 'Raster mit Tabs', 'Tabs filtern ein Raster: Angebote, Zimmer, Personen oder News.',
     [('angebotsraster-umschalter', 'Angebote (Bildkacheln)'), ('karten-raster-tabs-detail', 'Zimmer (Merkmal-Karten mit Detail)'),
      ('personen-tabs', 'Personen'), ('news-tabs', 'News')]),
    ('bildreihe', 'Bildreihe', 'Bildreihe, die sich auffächert – optional mit Text und Bildunterschriften.',
     [('bildreihe', 'Bildreihe'), ('bildreihe-text', 'Bildreihe mit Text')]),
    ('personen-raster', 'Personen – Raster', 'Team als Raster aus Personen-Karten.', [('personen-raster', None)]),
    ('video-slider', 'Video-Slider', 'Videos als Slider mit Pfeilen und Punkten.', [('video-slider', None)]),
    ('zwei-spalten-text-button', 'Zwei Spalten – Text mit Button', 'Zwei Blöcke nebeneinander, z. B. Feedback und Spenden.', [('zwei-spalten-text-button', None)]),
    ('sprungnavigation', 'Sprungnavigation', 'Anker-Pillen, die beim Scrollen den aktiven Abschnitt zeigen.', [('sprungnavigation', None)]),
    ('schritte-reihe-bild', 'Schritte – Reihe mit Bild', 'Vier Schritte mit Bild und Nummer.', [('schritte-reihe-bild', None)]),
    ('schritt', 'Schritt', 'Ein Schritt ausführlich, Bild links oder rechts.', [('schritt', None)]),
    ('zeitstrahl', 'Zeitstrahl', 'Tagesablauf mit Zeitstrahl und wechselnder Karte.', [('zeitstrahl', None)]),
    ('kostenrechnung', 'Kostenrechnung', 'Kostenteile, die sich zum Tagestarif addieren – mit Tabs oder Aktionen.',
     [('kostenrechnung-tabs', 'Mit Tabs'), ('kostenrechnung-aktionen', 'Mit Aktionen')]),
]
GESTRICHEN = ['faq-ansprechpersonen', 'preistabelle-text', 'liste-zwei-spalten', 'karten-reihe', 'karten-nur-text', 'seiteneinstieg']


def lesen(slug):
    s = open(os.path.join(S, slug, 'index.html')).read()
    body = re.search(r'<body([^>]*)>', s).group(1)
    attr = lambda n: (re.search(n + r'="([^"]*)"', body) or [None, ''])[1].split()
    return {
        'titel': re.search(r'data-demo-titel="([^"]*)"', body).group(1),
        'figma': re.search(r'data-figma="([^"]*)"', body).group(1),
        'css': attr('data-css'), 'js': attr('data-js'), 'php': attr('data-php'),
        'markup': re.search(r'<!-- demo:start -->\n?(.*?)\n?<!-- demo:end -->', s, re.S).group(1).strip('\n'),
        'notizen': re.search(r'<template data-demo-notizen>\n?(.*?)\n?</template>', s, re.S).group(1).strip(),
    }


def eigen(liste):
    return [f for f in liste if '/' not in f]


def main():
    liste = []
    for ziel, titel, beschr, quellen in GRUPPEN:
        daten = []
        for q, variante in quellen:
            if not os.path.exists(os.path.join(S, q, 'index.html')):
                raise SystemExit(f'Quelle fehlt: {q} – zuerst die Generatoren laufen lassen')
            d = lesen(q)
            if 'demo-variante' in d['markup']:
                raise SystemExit(f'{q} ist schon zusammengeführt – zuerst die Generatoren sektionen_?.py laufen lassen')
            daten.append((q, variante, d))
        os.makedirs(os.path.join(S, ziel), exist_ok=True)
        # eigene Dateien in den Zielordner holen
        for q, _, d in daten:
            if q == ziel:
                continue
            for f in eigen(d['css']) + eigen(d['js']) + eigen(d['php']):
                src = os.path.join(S, q, f)
                if os.path.exists(src):
                    shutil.move(src, os.path.join(S, ziel, f))
        uniq = lambda xs: list(dict.fromkeys(xs))
        css = uniq(f for _, _, d in daten for f in eigen(d['css']))
        extra = uniq(f for _, _, d in daten for f in d['css'] if '/' in f)
        js = uniq(f for _, _, d in daten for f in d['js'])
        php = uniq(f for _, _, d in daten for f in d['php'])
        if len(daten) == 1:
            markup, notizen = daten[0][2]['markup'], daten[0][2]['notizen']
        else:
            markup = '\n'.join(f'<p class="demo-variante">Variante {i + 1}: {v}</p>\n{d["markup"]}' for i, (_, v, d) in enumerate(daten))
            notizen = '\n'.join(f'<h3 style="margin-top:24px">Variante {i + 1}: {v}</h3>\n{d["notizen"]}' for i, (_, v, d) in enumerate(daten))
        # Notiz-Überschriften mit altem Titel bei Einzelseiten auf neuen Titel setzen
        if len(daten) == 1 and daten[0][2]['titel'] != titel:
            notizen = notizen.replace(f'<h3>{daten[0][2]["titel"]}</h3>', f'<h3>{titel}</h3>', 1)
        seite(f'sektionen/{ziel}', titel, 'Sektionen', daten[0][2]['figma'], css=css, php=php, js=js,
              extra_css=extra, buehne=False, markup=markup, notizen=notizen)
        for q, _, _ in daten:
            if q != ziel:
                shutil.rmtree(os.path.join(S, q), ignore_errors=True)
        liste.append({'slug': ziel, 'titel': titel, 'beschreibung': beschr})
    for q in GESTRICHEN:
        shutil.rmtree(os.path.join(S, q), ignore_errors=True)
    rest = sorted(set(os.listdir(S)) - {g[0] for g in GRUPPEN})
    if rest:
        print('Achtung, nicht eingeplant:', rest)
    json.dump(liste, open(os.path.join(ROOT, 'tools', 'sektionen.json'), 'w'), ensure_ascii=False, indent=1)
    print('Sektionen:', len(liste))


if __name__ == '__main__':
    main()
