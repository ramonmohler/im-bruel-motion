"""Erzeugt die Sektions-Demos der Gruppe a unter sektionen/ (Hero, Seiteneinstieg, Bild & Text, Bild mit Karte).

Ausführen:  cd tools && python3 sektionen_a.py
"""
from seite import seite

T = '../../'
IMG = T + 'shared/img/'
FOTO = IMG + 'foto/'
K = T + 'komponenten/'
PLATZ = '<div class="demo-platzhalter">↓ Scrollen</div>'


def icon(name, cls='ib-icon', extra=''):
    return f'<svg class="{cls}" aria-hidden="true"{extra}><use href="{IMG}icons.svg#{name}"/></svg>'


def btn(label, stil='', klein=False, icon_an=True, tag='a', href='#'):
    cls = 'ib-btn' + (f' ib-btn--{stil}' if stil else '') + (' ib-btn--klein' if klein else '')
    ic = '' if (klein or not icon_an) else f'\n  <span class="ib-btn__icon">{icon("pfeil-rechts")}</span>'
    if tag == 'button':
        return f'<button type="button" class="{cls}">\n  <span>{label}</span>{ic}\n</button>'
    return f'<a class="{cls}" href="{href}">\n  <span>{label}</span>{ic}\n</a>'


def tabelle(rows):
    r = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows)
    return f'<table><tr><th>Auslöser</th><th>Was passiert</th><th>Dauer</th><th>Easing</th></tr>{r}</table>'


BTN = K + 'button/button.css'
TAG = K + 'tag/tag.css'
LISTE = K + 'aufzaehlung/aufzaehlung.css'

# Wiederkehrende Bewegungszeilen
Z_SPLIT = ('Scroll (88 %)', 'Titelzeilen gleiten aus der Maske (<code>data-ib-split</code>)', '1.1 s, versetzt 120 ms', 'power4.out')
Z_STAGGER = ('Scroll (85 %)', 'Tag, Text, Punkte, Button nacheinander: y 48 → 0, einblenden (Mobile: y 32, je Element)', '900 ms, versetzt 100 ms', 'power3.out')
Z_PARALLAX = ('Scroll (scrub)', 'Bild im Rahmen: scale 1.15, yPercent −6 → 6 (<code>data-ib-parallax</code>)', 'an Scroll gekoppelt', 'linear')
Z_BTN = ('Hover Button', 'Pfeil rückt 4 px nach rechts', '200 ms', 'ease-out')


def reveal(seite_, was='Bild'):
    return ('Scroll (88 %)', f'{was}: <code>data-ib-reveal="{seite_}"</code> – Desktop x {"−" if seite_ == "links" else ""}40 → 0, Mobile y 30 → 0, einblenden', '1 s', 'power3.out')


# ====================================================================== 1. Hero
seite('sektionen/hero-text-karte', 'Hero – Text links, Karte rechts', 'Sektionen', '278:8956',
      css=['hero-text-karte.css'], php=['hero-text-karte.php'], js=['hero-text-karte.js'],
      extra_css=[BTN], buehne=False,
      markup=f'''
<section class="ib-sektion ib-s-hero" data-flaeche="creme">
  <div class="ib-s-hero__buehne">
    <div class="ib-s-hero__bild">
      <img src="{FOTO}hero.jpg" alt="Bewohner und Pfleger spielen Schach im Aufenthaltsraum">
    </div>
    <div class="ib-s-hero__ebene">
      <div class="ib-s-hero__text">
        <h1 class="ib-display ib-s-hero__titel" data-ib-split="sofort">Das Alterszentrum<br>mitten in Aesch.</h1>
        <div class="ib-s-hero__aktion">
{btn('Passendes Angebot finden')}
        </div>
      </div>
      <div class="ib-s-hero__karte">
        <p class="ib-s-hero__karte-titel">3 Zimmer <em>frei</em></p>
        <p class="ib-s-hero__karte-text">Entlastungszimmer für einige Tage oder Wochen – jetzt anfragen.</p>
        <p class="ib-s-hero__stand">Stand heute</p>
      </div>
    </div>
  </div>
</section>
{PLATZ}''',
      notizen=f'''
<h3>Hero – Text links, Karte rechts</h3>
<p>Vollflächiges Bild (Höhe <code>--ib-hero-hoehe</code>: 680 / 780 / 1200 px) mit Display-Titel und Button links unten,
Info-Karte rechts unten (nur ab 1024 px, wie in Figma). Props: Bild, Titel (<code>\\n</code> = Umbruch), Button, Karte (Titel, Akzentwort, Text, «Stand heute», optional Link).
Die Navigation über dem Hero (Figma Mobile) ist die Header-Komponente und gehört nicht zur Sektion.</p>
{tabelle([
 ('Laden', 'Bild: scale 1.18 → 1', '2.2 s', 'power3.out'),
 ('Laden (+0.3 s)', 'Titelzeilen gleiten aus der Maske (<code>data-ib-split="sofort"</code>)', '1.1 s, versetzt 120 ms', 'power4.out'),
 ('Laden (+0.7 s)', 'Button: y 24 → 0, einblenden', '900 ms', 'power3.out'),
 ('Laden (+0.9 s)', 'Karte (Desktop): y 32 → 0, einblenden', '900 ms', 'power3.out'),
 ('Wegscrollen (scrub)', 'Bild: yPercent 0 → 12 (Parallax)', 'Hero-Höhe', 'linear'),
 ('Wegscrollen (scrub)', 'Text + Karte: Deckkraft 1 → 0, y 0 → −60', 'bis 60 % der Hero-Höhe', 'linear'),
 Z_BTN])}
<p>Eigene Timeline in <code>hero-text-karte.js</code> (IIFE, <code>gsap.matchMedia()</code>). Bei <code>prefers-reduced-motion</code> / <code>?reduced=1</code>
läuft nichts, alles bleibt sichtbar. Das Hero-Bild trägt bewusst <em>kein</em> <code>data-ib-parallax</code>, damit Intro-Scale und Parallax nicht kollidieren.</p>''')

# ====================================================================== 2. Seiteneinstieg
KENNZ = '''<div class="ib-kennzahlen" data-ib-reveal="scale">
          <div class="ib-kennzahlen__item"><span class="ib-kennzahl ib-kennzahlen__zahl" data-ib-zahl="160">160</span><span class="ib-kennzahlen__bez">Mitarbeitende</span></div>
          <span class="ib-kennzahlen__trenner" aria-hidden="true"></span>
          <div class="ib-kennzahlen__item"><span class="ib-kennzahl ib-kennzahlen__zahl" data-ib-zahl="12">12</span><span class="ib-kennzahlen__bez">Nationen</span></div>
          <span class="ib-kennzahlen__trenner" aria-hidden="true"></span>
          <div class="ib-kennzahlen__item"><span class="ib-kennzahl ib-kennzahlen__zahl" data-ib-zahl="7">7</span><span class="ib-kennzahlen__bez">Lehrberufe</span></div>
        </div>'''

seite('sektionen/seiteneinstieg', 'Seiteneinstieg', 'Sektionen', '276:5841',
      css=['seiteneinstieg.css'], php=['seiteneinstieg.php'],
      extra_css=[K + 'sektionskopf/sektionskopf.css', TAG, K + 'kennzahlen/kennzahlen.css'], buehne=False,
      markup=f'''
<section class="ib-sektion ib-s-einstieg" data-flaeche="creme">
  <div class="ib-s-einstieg__kopf">
    <header class="ib-kopf ib-kopf--zentriert" data-ib-stagger>
      <h1 class="ib-display ib-kopf__titel" data-ib-split="sofort">Zuhause im Brüel</h1>
    </header>
  </div>
  <p class="ib-s-einstieg__lead" data-ib-reveal>Wohnen, wo das Leben weitergeht – mitten in Aesch, mit eigenem Zimmer und viel Gemeinschaft.</p>
  <!-- Variante «Bild» mit Kennzahlen -->
  <div class="ib-s-einstieg__medien">
    <div class="ib-s-einstieg__bildgruppe">
      <div class="ib-bild ib-s-einstieg__bild" data-ib-reveal="scale">
        <img src="{FOTO}team-hero.webp" alt="Mitarbeitende überreichen einen Blumenstrauss" data-ib-parallax>
      </div>
        {KENNZ}
    </div>
  </div>
  <!-- Variante «Bild mit Karte» -->
  <div class="ib-s-einstieg__medien">
    <div class="ib-s-einstieg__bildkarte" data-ib-reveal="scale">
      <div class="ib-bild">
        <img src="{FOTO}hero.jpg" alt="Bewohner und Pfleger spielen Schach" data-ib-parallax>
      </div>
      <div class="ib-s-einstieg__karte">
        <p class="ib-s-einstieg__karte-titel">3 Zimmer <em>frei</em></p>
        <p class="ib-s-einstieg__karte-text">Entlastungszimmer für einige Tage oder Wochen – jetzt anfragen.</p>
        <p class="ib-s-einstieg__stand">Stand heute</p>
      </div>
    </div>
  </div>
</section>
{PLATZ}''',
      notizen=f'''
<h3>Seiteneinstieg</h3>
<p>Seitentitel (Sektionskopf Typ Seitentitel, zentriert) mit Lead; darunter wahlweise <strong>Bild</strong> (optional mit Kennzahlen-Box)
oder <strong>Bild mit Karte</strong> – PHP-Prop <code>medien</code> = <code>bild | bild-karte | keine</code>, Kennzahlen über <code>kennzahlen</code> (leer = aus).
Die Demo zeigt beide Varianten untereinander (wie die Figma-Desktop-Vorlage). Kennzahlen: Desktop «Breit» im Bild unten zentriert, Mobile «Kompakt» unter dem Bild.</p>
{tabelle([
 ('Laden (+0.3 s)', 'Titelzeilen aus der Maske (<code>data-ib-split="sofort"</code>)', '1.1 s, versetzt 120 ms', 'power4.out'),
 ('Scroll (88 %)', 'Lead: y 48 → 0, einblenden', '1 s', 'power3.out'),
 ('Scroll (88 %)', 'Bild / Bild mit Karte: scale 0.94 → 1, y 24 → 0', '1 s', 'power3.out'),
 Z_PARALLAX,
 ('Scroll (88 %)', 'Kennzahlen-Box: scale 0.94 → 1', '1 s', 'power3.out'),
 ('Scroll (85 %)', 'Zahlen zählen von 0 hoch (<code>data-ib-zahl</code>)', '1.8 s', 'power2.out')])}''')


# ====================================================================== 3.–5. Bild und Text
def liste(punkte):
    li = '\n'.join(f'        <li data-ib-item>{p}</li>' for p in punkte)
    return f'      <ul class="ib-liste" role="list">\n{li}\n      </ul>'


def bild_text(kurz, flaeche, seite_, bild, alt, tag, titel, text, mitte, button, tag_cls='ib-tag', body_cls='ib-body'):
    return f'''{PLATZ}
<section class="ib-sektion ib-s-{kurz}" data-flaeche="{flaeche}">
  <div class="ib-s-{kurz}__inhalt">
    <div class="ib-bild ib-s-{kurz}__bild" data-ib-reveal="{seite_}">
      <img src="{FOTO}{bild}" alt="{alt}" loading="lazy" data-ib-parallax>
    </div>
    <div class="ib-s-{kurz}__text" data-ib-stagger>
      <div data-ib-item><span class="{tag_cls}">{tag}</span></div>
      <h2 class="ib-h2 ib-s-{kurz}__titel" data-ib-split>{titel}</h2>
      <p class="{body_cls}" data-ib-item>{text}</p>
{mitte}
      <div data-ib-item>
{btn(button)}
      </div>
    </div>
  </div>
</section>
{PLATZ}'''


seite('sektionen/bild-text-rechts', 'Bild und Text – Bild rechts', 'Sektionen', '275:6015',
      css=['bild-text-rechts.css'], php=['bild-text-rechts.php'], extra_css=[TAG, LISTE, BTN], buehne=False,
      markup=bild_text('btr', 'creme', 'rechts', 'wohnen-pflege.jpg', 'Bewohner zeigt einer Bewohnerin ein Fotoalbum',
                       'Villa Theresa', 'Demenz-Heimat <br>Villa Theresa.',
                       'In zwei familiären Wohngruppen finden Menschen mit Demenz Sicherheit und Geborgenheit. Ein klarer Tagesablauf mit Musik, Bewegung und Gedächtnistraining gibt Halt.',
                       liste(['Geschützter Garten zum Verweilen', 'Kleine, familiäre Wohngruppen', 'Fachpersonen für Demenz rund um die Uhr']),
                       'Villa Theresa kennenlernen'),
      notizen=f'''
<h3>Bild und Text – Bild rechts</h3>
<p>Text links (Tag, H2, Body, Aufzählung, Button), Bild rechts 600 × 580 (48 %). Mobile: Bild oben (300 px), Text darunter.
Props: Bild, Tag, Titel (<code>\\n</code> = Umbruch nur Desktop), Text, Punkte (optional), Button, Fläche.
Die Aufzählung nutzt das CSS der Komponente «Aufzählung», aber ohne eigenes <code>data-ib-stagger</code> – die Punkte laufen in der Staffel der Textspalte mit.</p>
{tabelle([reveal('rechts'), Z_PARALLAX, Z_SPLIT, Z_STAGGER, Z_BTN])}''')

seite('sektionen/bild-text-links', 'Bild und Text – Bild links', 'Sektionen', '275:6232',
      css=['bild-text-links.css'], php=['bild-text-links.php'], extra_css=[TAG, LISTE, BTN], buehne=False,
      markup=bild_text('btl', 'creme', 'links', 'demenz-villa-theresa.jpg', 'Pflegerin und Bewohnerin beim Kaffee',
                       'Zimmerkategorien', 'Vom Einzelzimmer <br>bis Deluxe.',
                       'Wählen Sie zwischen Einzelzimmer, Standard Plus, Komfort und Deluxe – oder teilen Sie ein Doppelzimmer mit Ihrer Partnerin oder Ihrem Partner.',
                       liste(['Einzelzimmer ab CHF 187.– pro Tag', 'Doppelzimmer CHF 168.– pro Person und Tag', 'Möblierte Gästezimmer für Entlastungsaufenthalte']),
                       'Was kostet es?'),
      notizen=f'''
<h3>Bild und Text – Bild links</h3>
<p>Bild links 600 × 520 (48 %), Text rechts (Tag, H2, Body, Aufzählung, Button; Abstand 20 px). Mobile: Bild oben (280 px), Text darunter.
Props wie «Bild rechts».</p>
{tabelle([reveal('links'), Z_PARALLAX, Z_SPLIT, Z_STAGGER, Z_BTN])}''')

TEL = '''      <div class="ib-s-btt__telefon" data-ib-item>
        <p class="ib-s-btt__telefon-label">Direkt erreichbar</p>
        <a class="ib-s-btt__nummer" href="tel:+41617563344">061 756 33 44</a>
        <p class="ib-s-btt__zeiten">Sekretariat: Mo–Mi 08.30–12.00 und 14.00–16.30 Uhr</p>
      </div>'''

seite('sektionen/bild-text-telefon', 'Bild und Text – Bild links mit Telefon', 'Sektionen', '276:7308',
      css=['bild-text-telefon.css'], php=['bild-text-telefon.php'], extra_css=[TAG, BTN], buehne=False,
      markup=bild_text('btt', 'dunkel', 'links', 'hero.jpg', 'Bewohner und Pfleger spielen Schach',
                       'Wenn es schnell gehen muss', 'Wir sind für Sie da – <br>auch kurzfristig.',
                       'Nach einem Sturz, einem Spitalaufenthalt oder wenn die Pflege zu Hause plötzlich nicht mehr geht: Rufen Sie uns an. Gemeinsam finden wir eine Lösung – oft zuerst im Entlastungszimmer.',
                       TEL, 'Entlastungszimmer anfragen', tag_cls='ib-tag ib-tag--invers', body_cls='ib-body ib-s-btt__body'),
      notizen=f'''
<h3>Bild und Text – Bild links mit Telefon</h3>
<p>Dunkle Sektion (<code>data-flaeche="dunkel"</code>). Bild links 560 × 500 (45 %), Text rechts mit Tag Invers, H2, Body (weiss 85 %),
hervorgehobener Telefon-Box (weiss 20 %) und Button. Telefonnummer ist ein <code>tel:</code>-Link (Desktop Text/Kennzahl, Mobile H2).
Props: Bild, Tag, Titel, Text, Telefon (Label, Nummer, Zeiten), Button.</p>
{tabelle([reveal('links'), Z_PARALLAX, Z_SPLIT, ('Scroll (85 %)', 'Tag, Text, Telefon-Box, Button nacheinander: y 48 → 0, einblenden', '900 ms, versetzt 100 ms', 'power3.out'),
          ('Hover Nummer', 'rückt 4 px nach rechts', '200 ms', 'ease-out'), ('Gedrückt Nummer', 'scale(0.97)', '200 ms', 'ease-out'), Z_BTN])}''')


# ====================================================================== 6. Bild mit Karte
BMK_PUNKTE = [
    ('Ergänzungsleistungen (EL)', 'Bis CHF 160.– pro Tag, bei Vermögen unter CHF 100’000.– (Ehepaare CHF 200’000.–).'),
    ('Hilflosenentschädigung (HE)', 'CHF 630.– oder CHF 1’008.– pro Monat, unabhängig vom Vermögen.'),
    ('Persönliche Auslagen', 'Mit EL bleiben monatlich CHF 360.– für persönliche Ausgaben.'),
]


def bmk(seite_, flaeche='creme'):
    mod = ' ib-s-bmk--rechts' if seite_ == 'rechts' else ''
    pk = '\n'.join(f'''        <li class="ib-s-bmk__punkt" data-ib-item>
          <strong class="ib-s-bmk__punkt-titel">{t}</strong>
          <span class="ib-s-bmk__punkt-text">{x}</span>
        </li>''' for t, x in BMK_PUNKTE)
    return f'''<section class="ib-sektion ib-s-bmk{mod}" data-flaeche="{flaeche}">
  <div class="ib-s-bmk__rahmen">
    <div class="ib-bild">
      <img src="{FOTO}wohnen-pflege.jpg" alt="" loading="lazy" data-ib-parallax>
    </div>
    <div class="ib-s-bmk__karte" data-ib-reveal="{seite_}" data-ib-stagger>
      <div data-ib-item><span class="ib-tag">Finanzierung &amp; Unterstützung</span></div>
      <h2 class="ib-h2 ib-s-bmk__titel" data-ib-split>Wenn das Geld <br>nicht reicht.</h2>
      <p class="ib-body" data-ib-item>Reichen Rente und Vermögen nicht aus, gibt es Unterstützung. Finanzierungsberatung: Telefon 061 756 33 41.</p>
      <ul class="ib-s-bmk__punkte" role="list">
{pk}
      </ul>
      <div data-ib-item>
{btn('Beratung vereinbaren')}
      </div>
    </div>
  </div>
</section>'''


seite('sektionen/bild-mit-karte', 'Bild mit Karte', 'Sektionen', '294:9698',
      css=['bild-mit-karte.css'], php=['bild-mit-karte.php'], extra_css=[TAG, BTN], buehne=False,
      markup=f'''{PLATZ}
<!-- Variante Karte = Links -->
{bmk('links')}
{PLATZ}
<!-- Variante Karte = Rechts -->
{bmk('rechts', 'creme-warm')}
{PLATZ}''',
      notizen=f'''
<h3>Bild mit Karte</h3>
<p>Bild über die volle Inhaltsbreite mit überlagerter Karte (Tag, H2, Text, Punkte mit Trennlinien, Button). Variante <code>karte</code> = <code>links</code> (Standard) | <code>rechts</code>
(Klasse <code>.ib-s-bmk--rechts</code>). Figma-Boolean «Punkt-Text 2 anzeigen» = Punkt-Text leer lassen. Mobile: Bild oben, Karte darunter.
Die zweite Demo zeigt zusätzlich die Fläche <code>creme-warm</code>.</p>
{tabelle([Z_PARALLAX, ('Scroll (88 %)', 'Karte: <code>data-ib-reveal="links|rechts"</code> (je Seite der Karte), Desktop x ±40 → 0, Mobile y 30 → 0', '1 s', 'power3.out'),
          Z_SPLIT, ('Scroll (85 %)', 'Tag, Text, Punkte, Button nacheinander: y 48 → 0', '900 ms, versetzt 100 ms', 'power3.out'), Z_BTN])}''')

# ====================================================================== 7. Bild mit Karte – kompakt
seite('sektionen/bild-mit-karte-kompakt', 'Bild mit Karte – kompakt', 'Sektionen', '278:9198',
      css=['bild-mit-karte-kompakt.css'], php=['bild-mit-karte-kompakt.php'], extra_css=[BTN], buehne=False,
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-bmkk" data-flaeche="creme">
  <div class="ib-s-bmkk__rahmen">
    <div class="ib-bild">
      <img src="{FOTO}beratung-angehoerige.jpg" alt="Lachende Frau im Gespräch" loading="lazy" data-ib-parallax>
    </div>
    <div class="ib-s-bmkk__karte" data-ib-reveal="links" data-ib-stagger>
      <div class="ib-s-bmkk__oben">
        <h2 class="ib-h2 ib-s-bmkk__titel" data-ib-split>Pflege, die sich <br>Zeit nimmt.</h2>
        <ul class="ib-s-bmkk__punkte" role="list">
          <li class="ib-s-bmkk__punkt" data-ib-item>
            <strong class="ib-s-bmkk__punkt-titel">Fachlich und herzlich</strong>
            <span class="ib-s-bmkk__punkt-text">Pflege rund um die Uhr – fachlich auf dem neuesten Stand und mit echtem Interesse am Menschen.</span>
          </li>
          <li class="ib-s-bmkk__punkt" data-ib-item><strong class="ib-s-bmkk__punkt-titel">Selbstbestimmt leben</strong></li>
          <li class="ib-s-bmkk__punkt" data-ib-item><strong class="ib-s-bmkk__punkt-titel">Transparente Kosten</strong></li>
        </ul>
      </div>
      <div data-ib-item>
{btn('Beratung vereinbaren')}
      </div>
    </div>
  </div>
</section>
{PLATZ}''',
      notizen=f'''
<h3>Bild mit Karte – kompakt</h3>
<p>Bild 560 px hoch mit Karte 440 px links (24 px Rand, volle Höhe): H2, Punkte mit Trennlinien (Text optional), Button unten.
Mobile: Bild 280 px oben, Karte darunter mit 1 px Rand. Props: Bild, Titel (<code>\\n</code> = Umbruch), Punkte (Titel + optional Text), Button, Fläche.</p>
{tabelle([Z_PARALLAX, reveal('links', 'Karte'), Z_SPLIT, ('Scroll (85 %)', 'Punkte und Button nacheinander: y 48 → 0', '900 ms, versetzt 100 ms', 'power3.out'), Z_BTN])}''')

print('Gruppe a: 7 Sektionen erzeugt')
