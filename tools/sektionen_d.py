"""Erzeugt die Sektions-Demos der Gruppe d unter sektionen/
(Schritte, Zeitstrahl, Kostenrechnung, Preistabelle, Liste zwei Spalten).

Ausführen:  cd tools && python3 sektionen_d.py
"""
from seite import seite

T = '../../'
IMG = T + 'shared/img/'
FOTO = IMG + 'foto/'
TEAM = IMG + 'team/'
K = T + 'komponenten/'
PLATZ = '<div class="demo-platzhalter">↓ Scrollen</div>'


def icon(name, cls='ib-icon', extra=''):
    return f'<svg class="{cls}" aria-hidden="true"{extra}><use href="{IMG}icons.svg#{name}"/></svg>'


def btn(label, href='#'):
    return (f'<a class="ib-btn" href="{href}">\n  <span>{label}</span>\n'
            f'  <span class="ib-btn__icon">{icon("pfeil-rechts")}</span>\n</a>')


def tabelle(rows):
    r = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows)
    return f'<table><tr><th>Auslöser</th><th>Was passiert</th><th>Dauer</th><th>Easing</th></tr>{r}</table>'


def kopf(tag, titel, text=''):
    t = f'\n    <p class="ib-body ib-kopf__text" data-ib-item>{text}</p>' if text else ''
    return f'''  <header class="ib-kopf ib-kopf--zentriert" data-ib-stagger>
    <span class="ib-tag" data-ib-item>{tag}</span>
    <h2 class="ib-h2 ib-kopf__titel" data-ib-split>{titel}</h2>{t}
  </header>'''


KOPF_CSS = [K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css']
BTN_CSS = [K + 'button/button.css', K + 'icon-button/icon-button.css']

KOPF_ZEILEN = [
    ('Scroll (85 %)', 'Kopf: Tag/Text nacheinander, y 48 → 0', '900 ms, versetzt 100 ms', 'power3.out'),
    ('Scroll (88 %)', 'Titelzeilen gleiten aus der Maske (<code>data-ib-split</code>)', '1.1 s, versetzt 120 ms', 'power4.out'),
]

# ======================================================================== 1. Schritte – Reihe mit Bild
schritte = [
    ('beratung-angehoerige.jpg', 'Beraten lassen', 'Rufen Sie uns an – wir nehmen uns Zeit für Ihre Fragen und Ihre Situation.'),
    ('wohnen-pflege.jpg', 'Haus besichtigen', 'Sie sehen sich ein Zimmer an und essen mit uns zu Mittag.'),
    ('schritte.jpg', 'Anmelden', 'Mit dem Anmeldeformular kommen Sie unverbindlich auf unsere Warteliste.'),
    ('kultur-begegnung.jpg', 'Einziehen', 'Wir planen den Eintritt gemeinsam und heissen Sie herzlich willkommen.'),
]
li = '\n'.join(f'''    <li class="ib-s-schritte__schritt" data-ib-item>
      <div class="ib-bild ib-s-schritte__bild">
        <img src="{FOTO}{b}" alt="" loading="lazy" data-ib-parallax>
        <span class="ib-s-schritte__nummer" data-ib-reveal="scale" aria-hidden="true">{i + 1}</span>
      </div>
      <div class="ib-s-schritte__text">
        <h3 class="ib-s-schritte__titel"><span class="ib-sr-only">Schritt {i + 1}: </span>{t}</h3>
        <p class="ib-s-schritte__beschreibung">{x}</p>
      </div>
    </li>''' for i, (b, t, x) in enumerate(schritte))

seite('sektionen/schritte-reihe-bild', 'Schritte – Reihe mit Bild', 'Sektionen', '278:8424',
      css=['schritte-reihe-bild.css'], php=['schritte-reihe-bild.php'], buehne=False,
      extra_css=KOPF_CSS + BTN_CSS,
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-schritte" data-flaeche="creme-warm">
{kopf('In 4 Schritten zum Eintritt', 'So einfach geht es.')}
  <ol class="ib-s-schritte__liste" role="list" data-ib-stagger>
{li}
  </ol>
  <div data-ib-reveal>
{btn('Besichtigung vereinbaren')}
  </div>
</section>
{PLATZ}''',
      notizen=f'''<h3>Schritte – Reihe mit Bild</h3>
<p>Desktop: vier Spalten (Bild 240 px hoch, Nummer 44 px oben links). Mobile: Zeilen mit Bild 104 × 104 und Nummer 32 px.
Fläche creme-warm (wie Figma). Anzahl Schritte frei (Array <code>schritte</code>), Button optional.
Die Schritt-Nummer ist das Figma-Atom «Schritt-Nummer» (257:992) – in Figma steht in allen vier Instanzen der Platzhalter «1», hier 1–4.</p>
{tabelle(KOPF_ZEILEN + [
    ('Scroll (85 %)', 'Schritte erscheinen nacheinander, y 48 → 0 (Mobile: je Zeile beim Erreichen)', '900 ms, versetzt 100 ms', 'power3.out'),
    ('Scroll (88 %)', 'Nummer: scale 0.94 → 1, einblenden', '1 s', 'power3.out'),
    ('Scroll (scrub)', 'Bild bewegt sich im Rahmen (Parallax, yPercent −6 → 6)', 'an Scroll gebunden', 'none'),
    ('Scroll (88 %)', 'Button blendet von unten ein', '1 s', 'power3.out'),
    ('Hover Button', 'Pfeil rückt 4 px', '200 ms', 'ease-out')])}''')

# ======================================================================== 2. Schritt
def schritt(nr, bild, titel, text, punkte, button, rechts=False):
    fl = 'creme' if rechts else 'creme-warm'
    mod = ' ib-s-schritt--rechts' if rechts else ''
    lis = ''.join(f'<li data-ib-item>{p}</li>' for p in punkte)
    return f'''<section class="ib-sektion ib-s-schritt{mod}" data-flaeche="{fl}">
  <div class="ib-s-schritt__inhalt">
    <div class="ib-bild ib-s-schritt__bild" data-ib-reveal="{'rechts' if rechts else 'links'}">
      <img src="{FOTO}{bild}" alt="" loading="lazy" data-ib-parallax>
    </div>
    <div class="ib-s-schritt__text">
      <div class="ib-s-schritt__kopf" data-ib-reveal>
        <span class="ib-s-schritt__nummer" aria-hidden="true">{nr}</span>
        <span class="ib-tag">Schritt {nr} von 4</span>
      </div>
      <h2 class="ib-h2" data-ib-split>{titel}</h2>
      <p class="ib-body" data-ib-reveal>{text}</p>
      <ul class="ib-liste" role="list" data-ib-stagger>{lis}</ul>
      <div data-ib-reveal>
{btn(button)}
      </div>
    </div>
  </div>
</section>'''


seite('sektionen/schritt', 'Schritt', 'Sektionen', '283:10348',
      css=['schritt.css'], php=['schritt.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'aufzaehlung/aufzaehlung.css'] + BTN_CSS,
      markup=f'''{PLATZ}
{schritt(1, 'beratung-angehoerige.jpg', 'Beraten lassen.',
         'Rufen Sie uns an oder schreiben Sie uns. Wir nehmen uns Zeit für Ihre Fragen zu Pflege, Kosten und Ablauf – persönlich und unverbindlich.',
         ['Telefon 061 756 33 44', 'Kostenlos und unverbindlich', 'Gerne gemeinsam mit Ihren Angehörigen'], 'Beratung vereinbaren')}
{schritt(2, 'wohnen-pflege.jpg', 'Haus besichtigen.',
         'Sehen Sie sich ein Zimmer an, lernen Sie die Wohnbereiche kennen und essen Sie mit uns im Restaurant Harfe zu Mittag.',
         ['Zimmer und Balkon ansehen', 'Mittagessen im Restaurant Harfe', 'Fragen direkt vor Ort klären'], 'Besichtigung vereinbaren', rechts=True)}
{PLATZ}''',
      notizen=f'''<h3>Schritt</h3>
<p>Ein Schritt pro Sektion, mehrere Schritte = Sektion mehrmals einsetzen. Prop <code>seite</code>: <code>links</code> (Bild links, Fläche creme-warm) |
<code>rechts</code> (<code>.ib-s-schritt--rechts</code>, Fläche creme). Button optional («Button anzeigen»).
Schritt-Nummer = Atom 257:992, Ton Akzent: Desktop XL 64 px, Mobile L 52 px. Aufzählung = Komponente «Aufzählung» (Punkt hier 10 px wie in Figma).</p>
{tabelle([
    ('Scroll (88 %)', 'Bild gleitet von seiner Seite herein (Desktop x ±40, Mobile y 30)', '1 s', 'power3.out'),
    ('Scroll (scrub)', 'Bild-Parallax im Rahmen', 'an Scroll gebunden', 'none'),
    ('Scroll (88 %)', 'Nummer + Tag, Text, Button: y 48 → 0, einblenden', '1 s', 'power3.out'),
    ('Scroll (88 %)', 'Titelzeilen aus der Maske', '1.1 s, versetzt 120 ms', 'power4.out'),
    ('Scroll (85 %)', 'Aufzählungspunkte nacheinander', '900 ms, versetzt 100 ms', 'power3.out'),
    ('Hover Button', 'Pfeil rückt 4 px', '200 ms', 'ease-out')])}''')

# ======================================================================== 3. Zeitstrahl
stopps = [
    dict(name='Morgen', kurz='Morgen', thema='Frühstück', bild='alltag-im-haus.jpg', titel='Gemütlich in den Tag.',
         text='Setzen Sie sich an den gedeckten Frühstückstisch und starten Sie bei einer Tasse Kaffee oder Tee und der Morgenzeitung in den Tag. Wer mag, frühstückt im Zimmer.',
         angebote=['Gedeckter Frühstückstisch', 'Kaffee &amp; Morgenzeitung', 'Frühstück im Zimmer']),
    dict(name='Vormittag', kurz='Vorm.', thema='Therapie &amp; Bewegung', bild='therapie-aktivierung.jpg', titel='Bewegen, denken, kreativ sein.',
         text='Unsere Ergo- und Aktivierungstherapeutinnen bieten ein abwechslungsreiches Programm – in der Gruppe oder direkt im Wohnbereich.',
         angebote=['Denk Spiel Spass', 'Gartenwerkstatt', 'Bewegung und Sturzprävention']),
    dict(name='Mittag', kurz='Mittag', thema='Restaurant Harfe', bild='warum.jpg', titel='Frisch gekocht, an 7 Tagen.',
         text='Saisonale Menüs mit Produkten aus der Region – auch als Diät- oder Schonkost. Ihre Angehörigen essen gerne mit, im Restaurant Harfe.',
         angebote=['Saisonale Menüs', 'Diät- und Schonkost', 'Angehörige willkommen']),
    dict(name='Nachmittag', kurz='Nachm.', thema='Kultur &amp; Tiere', bild='kultur-begegnung.jpg', titel='Kultur, Tiere und Ausflüge.',
         text='Konzerte, Singgruppe, Kochgruppe oder ein Besuch bei den Tieren im Streichelzoo. Im Sommer geht es zum Lamahof oder mit den Joëlettes auf Wanderung.',
         angebote=['Singgruppe und Konzerte', 'Streichelzoo und Lamahof', 'Wandern mit Joëlettes']),
    dict(name='Abend', kurz='Abend', thema='Schlummertrunk', bild='pflege-rund-um-die-uhr.jpg', titel='Ruhig ausklingen lassen.',
         text='Beim Schlummertrunk wird erzählt, gesungen und diskutiert. Danach ist das Pflegeteam die ganze Nacht für Sie da.',
         angebote=['Schlummertrunk', 'Pflege rund um die Uhr']),
]
AKTIV = 1
N = len(stopps)
zid = 'tagesablauf'
tabs_html = []
for i, s in enumerate(stopps):
    zu = 'vergangen' if i < AKTIV else ('aktiv' if i == AKTIV else 'zukunft')
    sel = 'true' if i == AKTIV else 'false'
    ti = '' if i == AKTIV else ' tabindex="-1"'
    tabs_html.append(f'''      <button class="ib-s-zeit__stopp" type="button" role="tab" id="{zid}-t{i}" aria-controls="{zid}-p{i}" aria-selected="{sel}" data-zustand="{zu}"{ti}>
        <span class="ib-s-zeit__punkt-zeile" aria-hidden="true"><span class="ib-s-zeit__punkt-rahmen"><span class="ib-s-zeit__punkt"></span></span></span>
        <span class="ib-s-zeit__name"><span class="ib-s-zeit__name-lang">{s['name']}</span><span class="ib-s-zeit__name-kurz" aria-hidden="true">{s['kurz']}</span></span>
        <span class="ib-s-zeit__thema">{s['thema']}</span>
      </button>''')
karten_html = []
for i, s in enumerate(stopps):
    weiter = 'Nochmals von vorne' if i == N - 1 else 'Weiter: ' + stopps[i + 1]['name']
    hid = '' if i == AKTIV else ' hidden'
    dis = ' disabled' if i == 0 else ''
    chips = ''.join(f'<li class="ib-s-zeit__angebot">{a}</li>' for a in s['angebote'])
    karten_html.append(f'''      <div class="ib-s-zeit__karte" role="tabpanel" id="{zid}-p{i}" aria-labelledby="{zid}-t{i}"{hid}>
        <div class="ib-bild ib-s-zeit__bild" data-ib-item><img src="{FOTO}{s['bild']}" alt="" loading="lazy"></div>
        <div class="ib-s-zeit__text">
          <div class="ib-s-zeit__kopfzeile" data-ib-item>
            <span class="ib-s-zeit__tageszeit ib-body-b">{s['name']}</span>
            <span class="ib-s-zeit__zaehler">{i + 1} von {N}</span>
          </div>
          <h3 class="ib-h2" data-ib-item>{s['titel']}</h3>
          <p class="ib-body" data-ib-item>{s['text']}</p>
          <ul class="ib-s-zeit__angebote" role="list" data-ib-item>{chips}</ul>
          <div class="ib-s-zeit__nav" data-ib-item>
            <button class="ib-s-zeit__pfeil ib-s-zeit__pfeil--zurueck" type="button" data-zeit-zurueck aria-label="Zurück"{dis}>{icon('pfeil-links')}</button>
            <button class="ib-s-zeit__pfeil ib-s-zeit__pfeil--weiter" type="button" data-zeit-weiter aria-label="{weiter}">{icon('pfeil-rechts')}</button>
            <span class="ib-s-zeit__weiter-label" aria-hidden="true">{weiter}</span>
          </div>
        </div>
      </div>''')
nl = '\n'
seite('sektionen/zeitstrahl', 'Zeitstrahl', 'Sektionen', '278:10844',
      css=['zeitstrahl.css'], php=['zeitstrahl.php'], js=['zeitstrahl.js'], buehne=False,
      extra_css=KOPF_CSS,
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-zeit" data-flaeche="creme-warm">
{kopf('Tagesablauf', 'Ein Tag, fünf Momente.', 'Klicken Sie auf eine Tageszeit – oder blättern Sie mit den Pfeilen durch den Tag.')}
  <div class="ib-s-zeit__timeline" data-ib-tabs data-ib-zeitstrahl>
    <div class="ib-s-zeit__achse" role="tablist" aria-label="Ein Tag, fünf Momente." data-zeit-achse>
      <span class="ib-s-zeit__spur" data-zeit-spur aria-hidden="true"><span class="ib-s-zeit__linie" data-zeit-linie style="transform: scaleX({AKTIV / (N - 1)})"></span></span>
{nl.join(tabs_html)}
    </div>
    <div class="ib-s-zeit__karten" data-ib-reveal="scale">
{nl.join(karten_html)}
    </div>
  </div>
</section>
{PLATZ}''',
      notizen=f'''<h3>Zeitstrahl</h3>
<p>Fünf Stopps (Array <code>stopps</code>: name, kurz, thema, bild, titel, text, angebote), Start-Stopp über <code>aktiv</code> (Figma zeigt «Vormittag»).
Karten-Wechsel = Tabs-Logik aus ib-motion.js (<code>data-ib-tabs</code>, Pfeiltasten, Home/End). <code>zeitstrahl.js</code> ergänzt
Punkt-Zustände, Fortschrittslinie, Zurück/Weiter und die Scroll-Animation. Mobile: Kurznamen (Vorm., Nachm.), ohne Thema.
Mobile-Text der Kopfzeile in Figma: «Tippen Sie auf eine Tageszeit.» – als WordPress-Text anpassbar.</p>
{tabelle(KOPF_ZEILEN + [
    ('Scroll (scrub, 85 % → 40 %)', 'Linie zeichnet sich von links nach rechts (scaleX 0 → 1)', 'an Scroll gebunden', 'none'),
    ('', 'Punkte ploppen auf, sobald die Linie sie erreicht (scale 0 → 1); Tageszeit + Thema blenden ein (y 12 → 0)', 'an Scroll gebunden', 'back.out(2.2) / power3.out'),
    ('Scroll (88 %)', 'Karte: scale 0.94 → 1, y 24 → 0', '1 s', 'power3.out'),
    ('Klick Stopp / Pfeiltaste / Weiter', 'Fortschrittslinie gleitet zum Stopp', '600 ms', 'power3.inOut'),
    ('', 'Punkt wird aktiv: scale 1 → 2.14, Kern erscheint', '450 / 300 ms', 'back.out / ease-out (CSS)'),
    ('', 'Alte Karte: Elemente y −12, ausblenden', '250 ms, versetzt 40 ms', 'power2.in'),
    ('', 'Neue Karte: Elemente y 24 → 0, einblenden', '600 ms, versetzt 80 ms', 'power3.out'),
    ('Hover Stopp', 'Punkt scale 1.3', '450 ms', 'back.out (CSS)'),
    ('Hover Pfeil', 'Icon rückt 3 px in Pfeilrichtung', '200 ms', 'ease-out')])}
<p>Reduzierte Bewegung: keine Scroll-Animation, Linie und Karten wechseln ohne Übergang. Figma-Schatten der Karte weggelassen (DS: keine Schatten).</p>''')

# ======================================================================== 4. Kostenrechnung – mit Aktionen
def kostenteil(label, titel, text, extra=''):
    return f'''    <div class="ib-karte ib-karte--kostenteil{extra}" data-ib-item>
      <span class="ib-tag{' ib-tag--invers' if extra else ''}">{label}</span>
      <h3 class="ib-karte__titel">{titel}</h3>
      <p class="ib-karte__text">{text}</p>
    </div>'''


def zeichen(z, pre='ib-s-kosten'):
    return f'    <span class="{pre}__zeichen" data-ib-reveal="scale" aria-hidden="true">{z}</span>'


seite('sektionen/kostenrechnung-aktionen', 'Kostenrechnung – mit Aktionen', 'Sektionen', '278:8257',
      css=['kostenrechnung-aktionen.css'], php=['kostenrechnung-aktionen.php'], buehne=False,
      extra_css=KOPF_CSS + [K + 'karte/karte.css'] + BTN_CSS,
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-kosten" data-flaeche="creme">
{kopf('Was kostet es?', 'Transparente Kosten – auf einen Blick.', 'Ein Platz im Brüel setzt sich aus drei Teilen zusammen. Wie hoch Ihr Anteil ist, hängt vom Pflegebedarf und von Ihrer finanziellen Situation ab.')}
  <div class="ib-s-kosten__uebersicht" data-ib-stagger>
{kostenteil('Teil 1', 'Pension', 'Zimmer, Mahlzeiten, Reinigung und Wäsche')}
{zeichen('+')}
{kostenteil('Teil 2', 'Betreuung', 'Begleitung im Alltag, Aktivierung und Kultur')}
{zeichen('+')}
{kostenteil('Teil 3', 'Pflege', 'Nach Pflegestufe – mitfinanziert durch Krankenkasse und Wohngemeinde')}
{zeichen('=')}
{kostenteil('Total', 'Ihre Tagestaxe', 'Alle Beträge finden Sie im aktuellen Tarifblatt.', ' ib-s-kosten__total')}
  </div>
  <div class="ib-s-kosten__aktionen" data-ib-reveal>
{btn('Tarifblatt 2026 (PDF)')}
    <a class="ib-s-kosten__link" href="#">Finanzierung &amp; Unterstützung <span aria-hidden="true">→</span></a>
  </div>
</section>
{PLATZ}''',
      notizen=f'''<h3>Kostenrechnung – mit Aktionen</h3>
<p>Drei Kostenteile (Karte Typ «Kostenteil») + Total, dazwischen Rechenzeichen in der Schritt-Nummer (Ton Invers).
Figma zeigt in den Zeichen den Platzhalter «1» – laut Beschreibung «Plus-/Gleich-Zeichen», daher «+ + =».
<strong>Beträge:</strong> Figma enthält hier keine Beträge, deshalb zeigt die Demo keine Zahlen. Im PHP kann pro Teil
<code>'betrag' =&gt; 187</code> (+ <code>praefix</code>/<code>suffix</code>) gesetzt werden – dann zählt der Betrag mit <code>data-ib-zahl</code> hoch.
Tarife bitte aus dem Tarifblatt übernehmen, nicht schätzen.</p>
{tabelle(KOPF_ZEILEN + [
    ('Scroll (85 %)', 'Karten nacheinander, y 48 → 0 (Total zuletzt)', '900 ms, versetzt 100 ms', 'power3.out'),
    ('Scroll (88 %)', 'Rechenzeichen: scale 0.94 → 1, einblenden', '1 s', 'power3.out'),
    ('Scroll (85 %)', 'Betrag zählt von 0 hoch (nur wenn gesetzt)', '1.8 s', 'power2.out'),
    ('Scroll (88 %)', 'Aktionen blenden von unten ein', '1 s', 'power3.out'),
    ('Hover Textlink', 'Pfeil rückt 4 px', '200 ms', 'ease-out (CSS)')])}''')

# ======================================================================== 5. Kostenrechnung – mit Tabs
def betrag(praefix, von, suffix, bis=None):
    z = f'<span data-ib-zahl="{von}">{von}</span>'
    if bis:
        z += f'–<span data-ib-zahl="{bis}">{bis}</span>'
    return f'{praefix}{z}{suffix}'


def kteil(label, titel, text, total=False):
    return f'''        <div class="ib-karte ib-karte--kostenteil{' ib-s-kostentabs__total' if total else ''}" data-ib-item>
          <span class="ib-tag{' ib-tag--invers' if total else ''}">{label}</span>
          <h3 class="ib-karte__titel">{titel}</h3>
          <p class="ib-karte__text">{text}</p>
        </div>'''


def kz(z):
    return f'        <span class="ib-s-kostentabs__zeichen" data-ib-reveal="scale" aria-hidden="true">{z}</span>'


ktabs = [('Daueraufenthalt', 'Dauer'), ('Entlastungszimmer', 'Entlastung'), ('Tageszentrum TAZ', 'TAZ')]
tab_btns = '\n'.join(f'''    <button class="ib-tabs__tab" type="button" role="tab" id="tarife-t{i}" aria-controls="tarife-p{i}" aria-selected="{'false' if i else 'true'}"{' tabindex="-1"' if i else ''}><span class="ib-s-kostentabs__lang">{l}</span><span class="ib-s-kostentabs__kurz">{k}</span></button>'''
                     for i, (l, k) in enumerate(ktabs))
platzhalter = lambda i, name: f'''  <div class="ib-s-kostentabs__panel" role="tabpanel" id="tarife-p{i}" aria-labelledby="tarife-t{i}" hidden>
    <p class="ib-s-kostentabs__platzhalter ib-body" data-ib-item>[Platzhalter – Tarife {name} aus dem Tarifblatt 2026 übernehmen: Hotellerie, Betreuung, Pflege, Total]</p>
  </div>'''

seite('sektionen/kostenrechnung-tabs', 'Kostenrechnung – mit Tabs', 'Sektionen', '278:11407',
      css=['kostenrechnung-tabs.css'], php=['kostenrechnung-tabs.php'], buehne=False,
      extra_css=KOPF_CSS + [K + 'tabs/tabs.css', K + 'karte/karte.css'],
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-kostentabs" data-flaeche="creme-warm">
{kopf('Tarife 2026', 'So setzt sich Ihr Tagestarif zusammen.')}
  <div class="ib-s-kostentabs__tabs" data-ib-tabs>
  <div class="ib-tabs__liste" role="tablist" aria-label="Tarife 2026" data-ib-reveal>
    <span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>
{tab_btns}
  </div>
  <div class="ib-s-kostentabs__panel" role="tabpanel" id="tarife-p0" aria-labelledby="tarife-t0">
    <div class="ib-s-kostentabs__uebersicht" data-ib-stagger>
{kteil('Hotellerie', betrag('ab CHF ', 187, '.–'), 'Zimmer, Mahlzeiten, Reinigung und Wäsche – je nach Zimmerkategorie')}
{kz('+')}
{kteil('Betreuung', betrag('CHF ', 33, '.–'), 'Begleitung im Alltag, Aktivierung, Therapie und Kultur')}
{kz('+')}
{kteil('Pflege', betrag('max. CHF ', 23, '.–'), 'Ihr Eigenanteil je nach Pflegestufe – den Rest tragen Krankenkasse und Gemeinde')}
{kz('=')}
{kteil('Tagestarif', betrag('CHF ', 220, '.–', 243), 'pro Tag, Einzelzimmer', total=True)}
    </div>
    <p class="ib-s-kostentabs__hinweis" data-ib-item>Einzelzimmer, je nach Pflegestufe (RAI 0–12). Betreuung und Pflege zusammen kosten Sie höchstens CHF 56.– pro Tag. Doppelzimmer: CHF 201.– bis 224.– pro Person. Gültig ab 1. Januar 2026.</p>
  </div>
{platzhalter(1, 'Entlastungszimmer')}
{platzhalter(2, 'Tageszentrum TAZ')}
  </div>
</section>
{PLATZ}''',
      notizen=f'''<h3>Kostenrechnung – mit Tabs</h3>
<p>Tabs = Tabs-Komponente (Leiste hier gruen-hell wie in Figma, Mobile mit Kurzlabels). Pro Tab drei Kostenteile + Total + Hinweis.
Alle Beträge im Tab «Daueraufenthalt» stammen aus Figma. Für «Entlastungszimmer» und «Tageszentrum TAZ» enthält Figma keine Werte → <code>[Platzhalter]</code>.
Bereich «CHF 220–243.–» = zwei Zahlen mit je <code>data-ib-zahl</code>.</p>
{tabelle(KOPF_ZEILEN + [
    ('Scroll (88 %)', 'Tab-Leiste blendet von unten ein', '1 s', 'power3.out'),
    ('Scroll (85 %)', 'Karten nacheinander, y 48 → 0', '900 ms, versetzt 100 ms', 'power3.out'),
    ('Scroll (88 %)', 'Rechenzeichen: scale 0.94 → 1', '1 s', 'power3.out'),
    ('Scroll (85 %)', 'Beträge zählen von 0 hoch', '1.8 s', 'power2.out'),
    ('Klick Tab / Pfeiltaste', 'Indikator gleitet zum Tab', '450 ms', 'power3.inOut'),
    ('', 'alte Karten y −12 aus, neue y 24 → 0 ein', '250 / 600 ms, versetzt', 'power2.in / power3.out')])}''')

# ======================================================================== 6. Preistabelle mit Text
zeilen = [
    ('Eintrittspauschale', 'Administrativer Aufwand, einmalig', '400.00'),
    ('Kennzeichnung der Wäsche', 'obligatorisch, einmalig', '80.00'),
    ('Vorauszahlung', 'unverzinslich, wird verrechnet', '12’000.00'),
    ('Notfall-Eintritt', 'statt Eintrittspauschale, innert 3 Tagen', '750.00'),
    ('Reservation bis 7 Tage', 'pro Tag, ab Bezugsbereitschaft des Zimmers', '175.00'),
    ('Reservation ab 8. Tag', 'pro Tag, bis zum Eintrittstag', '225.00'),
    ('Subventionsverzinsung', 'pro Tag, bei Wohnsitz ausserhalb des Kantons', '18.00'),
    ('Austritt im ersten Jahr', 'einmalig, auch bei Todesfall', '400.00'),
    ('Austritt ab dem 2. Jahr', 'einmalig, auch bei Todesfall', '600.00'),
    ('Zimmerwechsel auf Wunsch', 'Umzugspauschale, einmalig', '400.00'),
    ('Zimmerräumung', 'pro Stunde, zzgl. Entsorgung', '80.00'),
]
zeilen_html = '\n'.join(f'''      <li data-ib-item>
        <div class="ib-zeile ib-zeile--ohne">
          <span class="ib-zeile__text"><span class="ib-zeile__titel">{t}</span><span class="ib-zeile__beschreibung">{b}</span></span>
          <span class="ib-zeile__betrag">{p}</span>
        </div>
      </li>''' for t, b, p in zeilen)

seite('sektionen/preistabelle-text', 'Preistabelle mit Text', 'Sektionen', '276:9964',
      css=['preistabelle-text.css'], php=['preistabelle-text.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'listenzeile/listenzeile.css'] + BTN_CSS,
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-preise" data-flaeche="creme">
  <div class="ib-s-preise__inhalt">
    <div class="ib-s-preise__text" data-ib-stagger>
      <span class="ib-tag" data-ib-item>Weitere Kosten</span>
      <h2 class="ib-h2" data-ib-split>Eintritt, Austritt und Pauschalen.</h2>
      <p class="ib-body" data-ib-item>Neben dem Tagestarif fallen einige Pauschalen an. Die Vorauszahlung wird mit der Schlussrechnung verrechnet.</p>
      <div data-ib-item>
{btn('Zimmer &amp; Wohnen ansehen')}
      </div>
    </div>
    <div class="ib-s-preise__tabelle" data-ib-reveal="rechts">
      <div class="ib-s-preise__kopfzeile" aria-hidden="true"><span>Position</span><span>CHF</span></div>
      <ul class="ib-listenzeilen" role="list" data-ib-stagger aria-label="Eintritt, Austritt und Pauschalen (CHF)">
{zeilen_html}
      </ul>
      <p class="ib-s-preise__fuss">Hotellerietarif pro Person und Tag, zuzüglich Betreuung und Pflege.</p>
    </div>
  </div>
</section>
{PLATZ}''',
      notizen=f'''<h3>Preistabelle mit Text</h3>
<p>Zeilen = Listenzeile Typ Preis (<code>.ib-zeile--ohne</code>). In Figma sind Zeilen 6–11, Button und Fusszeile einzeln ausblendbar →
im PHP einfach Einträge weglassen bzw. <code>fuss</code>/<code>button</code> leer. Beträge 1:1 aus Figma (keine Zählanimation, da Tabellenwerte).
Die Fusszeile steht in Figma zwischen Zeile 5 und 6 – hier ans Tabellenende gesetzt.</p>
{tabelle([
    ('Scroll (85 %)', 'Tag, Text, Button nacheinander, y 48 → 0', '900 ms, versetzt 100 ms', 'power3.out'),
    ('Scroll (88 %)', 'Titelzeilen aus der Maske', '1.1 s, versetzt 120 ms', 'power4.out'),
    ('Scroll (88 %)', 'Tabelle gleitet von rechts herein (Mobile von unten)', '1 s', 'power3.out'),
    ('Scroll (85 %)', 'Zeilen erscheinen nacheinander', '900 ms, versetzt 100 ms', 'power3.out')])}''')

# ======================================================================== 7. Liste – zwei Spalten
def zeile_link(t, b):
    return f'''        <li data-ib-item><a class="ib-zeile ib-zeile--link ib-zeile--abgesetzt" href="#">
          <span class="ib-zeile__text"><span class="ib-zeile__titel">{t}</span><span class="ib-zeile__beschreibung">{b}</span></span>
          <span class="ib-zeile__aktion"><span class="ib-iconbtn">{icon('pfeil-rechts')}</span></span>
        </a></li>'''


def zeile_dl(t, b):
    return f'''        <li data-ib-item><a class="ib-zeile ib-zeile--download" href="#" download>
          <span class="ib-zeile__text"><span class="ib-zeile__titel">{t}</span><span class="ib-zeile__beschreibung">{b}</span></span>
          <span class="ib-zeile__aktion"><span class="ib-tag">PDF</span><span class="ib-iconbtn" data-richtung="runter">{icon('pfeil-runter')}</span></span>
        </a></li>'''


def ul(rows):
    return '      <ul class="ib-listenzeilen" role="list" data-ib-stagger>\n' + '\n'.join(rows) + '\n      </ul>'


stellen = [
    ('Pflegefachperson HF/FH', 'Pflege &amp; Betreuung · 60–100 %', 'pflege'),
    ('Fachperson Gesundheit EFZ', 'Pflege &amp; Betreuung · 80–100 %', 'pflege'),
    ('Mitarbeiter:in Küche', 'Gastronomie · 50–80 %', 'gastro'),
    ('Aktivierungsfachperson HF', 'Therapie &amp; Kultur · 40–60 %', 'therapie'),
    ('Mitarbeiter:in Hauswirtschaft', 'Hotellerie · 60 %', 'hotel'),
]
ltabs = [('Alle Stellen', 'Alle', None), ('Pflege', 'Pflege', 'pflege'), ('Gastronomie', 'Küche', 'gastro'), ('Hotellerie', 'Hotellerie', 'hotel')]
ltab_btns = '\n'.join(f'''      <button class="ib-tabs__tab" type="button" role="tab" id="stellen-t{i}" aria-controls="stellen-p{i}" aria-selected="{'false' if i else 'true'}"{' tabindex="-1"' if i else ''}><span class="ib-s-liste2__lang">{l}</span><span class="ib-s-liste2__kurz">{k}</span></button>'''
                      for i, (l, k, _) in enumerate(ltabs))
lpanels = '\n'.join(f'''        <div role="tabpanel" id="stellen-p{i}" aria-labelledby="stellen-t{i}"{' hidden' if i else ''}>
{ul([zeile_link(t, b) for t, b, kat in stellen if f is None or kat == f])}
        </div>''' for i, (_, _, f) in enumerate(ltabs))

dl_mit_tabs = [('Broschüre «Im Brüel»', 'Das Alterszentrum im Überblick'), ('Betreuungsangebote Demenz', 'Villa Theresa'),
               ('Swisscom Rufnummer-Übernahme', 'Eigene Telefonnummer mitnehmen'), ('Vollmacht Rufnummernportierung', 'Für Swisscom')]
dl_sp1 = [('Anmeldeformular', 'Für die Warteliste'), ('Finanzabklärung (Finanzblatt)', 'Gehört zur Anmeldung'),
          ('Konditionen AZ «Im Brüel» 2026', 'Alle Tarife'), ('Heimfinanzierung Baselland', 'Wer was bezahlt')]
dl_sp2 = [('Broschüre «Im Brüel»', 'Das Alterszentrum im Überblick'), ('Swisscom Rufnummer-Übernahme', 'Eigene Telefonnummer mitnehmen'),
          ('Vollmacht Rufnummernportierung', 'Für Swisscom'), ('Muster Vorsorgeauftrag', 'Vorsorge regeln')]

seite('sektionen/liste-zwei-spalten', 'Liste – zwei Spalten', 'Sektionen', '283:10344',
      css=['liste-zwei-spalten.css'], php=['liste-zwei-spalten.php'], buehne=False,
      extra_css=KOPF_CSS + [K + 'tabs/tabs.css', K + 'listenzeile/listenzeile.css', K + 'karte/karte.css'] + BTN_CSS,
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-liste2" data-flaeche="creme">
{kopf('Offene Stellen', 'Finden Sie Ihre Stelle.')}
  <div class="ib-s-liste2__bereich" data-ib-tabs>
    <div class="ib-tabs__liste" role="tablist" aria-label="Offene Stellen" data-ib-reveal>
      <span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>
{ltab_btns}
    </div>
    <div class="ib-s-liste2__inhalt">
      <div class="ib-s-liste2__spalte">
{lpanels}
        <div class="ib-s-liste2__button" data-ib-reveal>
{btn('Alle offenen Stellen')}
        </div>
      </div>
      <div class="ib-s-liste2__spalte">
{ul([zeile_dl(t, b) for t, b in dl_mit_tabs])}
      </div>
      <article class="ib-karte ib-karte--person ib-s-liste2__person" data-ib-reveal="rechts">
        <div class="ib-bild"><img src="{TEAM}maja-schroder.jpg" alt="" loading="lazy" data-ib-parallax></div>
        <div class="ib-karte__text-gruppe">
          <h3 class="ib-karte__name">Maja Schröder</h3>
          <p class="ib-karte__funktion">Ansprechperson Bewerbungen</p>
          <p class="ib-karte__zusatz"><a href="tel:+41617563344">061 756 33 44</a></p>
        </div>
      </article>
    </div>
  </div>
</section>
<section class="ib-sektion ib-s-liste2 ib-s-liste2--einfach" data-flaeche="creme-warm">
{kopf('Unterlagen', 'Das brauchen Sie.')}
  <div class="ib-s-liste2__bereich">
    <div class="ib-s-liste2__inhalt">
      <div class="ib-s-liste2__spalte">
{ul([zeile_dl(t, b) for t, b in dl_sp1])}
      </div>
      <div class="ib-s-liste2__spalte">
{ul([zeile_dl(t, b) for t, b in dl_sp2])}
      </div>
    </div>
  </div>
</section>
{PLATZ}''',
      notizen=f'''<h3>Liste – zwei Spalten</h3>
<p>Typ «Mit Tabs» (oben, Fläche creme): Tabs filtern Spalte 1 (Stellen; gefiltert nach der Kategorie aus der Beschreibung),
Spalte 2 Downloads, Ansprechperson (Karte Typ Person). Typ «Einfach» (unten, Fläche creme-warm): zwei Spalten Downloads.
Optionale Teile aus Figma (Tabs, Tab 4, Zeilen 3–5, Spalte 2, Button, Person) = im PHP einfach weglassen.
Listenzeilen = Komponente «Listenzeile» (Stellen: Typ Link, Fläche abgesetzt · Unterlagen: Typ Download).</p>
{tabelle(KOPF_ZEILEN + [
    ('Scroll (88 %)', 'Tab-Leiste blendet ein', '1 s', 'power3.out'),
    ('Scroll (85 %)', 'Zeilen je Spalte nacheinander, y 48 → 0', '900 ms, versetzt 100 ms', 'power3.out'),
    ('Scroll (88 %)', 'Person gleitet von rechts herein, Bild mit Parallax', '1 s', 'power3.out'),
    ('Klick Tab', 'Indikator gleitet, Stellen wechseln gestaffelt', '450 / 600 ms', 'power3.inOut / power3.out'),
    ('Hover Zeile', 'Pfeil rückt 3 px (Download nach unten)', '200 ms', 'ease-out (CSS)')])}''')

print('Gruppe d: 7 Sektionen erzeugt.')
