"""Erzeugt die Demo-Seiten der Sektionen, Gruppe b (Karten und Bildreihen).

Ausführen: cd tools && python3 sektionen_b.py
"""
from seite import seite

T = '../../'
IMG = T + 'shared/img/'
K = T + 'komponenten/'


def icon(name, cls='ib-icon', extra=''):
    return f'<svg class="{cls}" aria-hidden="true"{extra}><use href="{IMG}icons.svg#{name}"/></svg>'


def btn(label, stil='', klein=False, icon_an=True, href='#'):
    cls = 'ib-btn' + (f' ib-btn--{stil}' if stil else '') + (' ib-btn--klein' if klein else '')
    ic = '' if (klein or not icon_an) else f'\n    <span class="ib-btn__icon">{icon("pfeil-rechts")}</span>'
    return f'<a class="{cls}" href="{href}">\n    <span>{label}</span>{ic}\n  </a>'


def tabelle(rows):
    r = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows)
    return f'<table><tr><th>Auslöser</th><th>Was passiert</th><th>Dauer</th><th>Easing</th></tr>{r}</table>'


SCROLL = '<div class="demo-platzhalter">↓ Scrollen</div>'

ZEILE_KOPF = ('Scroll (85 %)', 'Tag/Text gestaffelt y 48 → 0, Titelzeilen gleiten aus der Maske (<code>data-ib-split</code>)',
              '900 ms, versetzt 100 ms / 1.1 s, versetzt 120 ms', 'power3.out / power4.out')
ZEILE_STAGGER = ('Scroll (85 %)', 'Karten erscheinen nacheinander y 48 → 0 (Mobile: einzeln per Batch, y 32)',
                 '900 ms, versetzt 100 ms', 'power3.out')
ZEILE_HOVER = ('Hover (nur verlinkte Karten)', 'Karte y −6, Pfeil x 6 (Rückweg 1.4× schneller)', '450 ms', 'power3.out / back.out(3)')
ZEILE_TABS = [('Klick / Pfeiltaste', 'Creme-Pille gleitet zum Tab (x + Breite)', '450 ms', 'power3.inOut'),
              ('', 'alte Karten: y −12, ausblenden', '250 ms, versetzt 40 ms', 'power2.in'),
              ('', 'neue Karten: y 24 → 0, einblenden', '600 ms, versetzt 80 ms', 'power3.out')]
ZEILE_FAECHER = ('Scroll (85 %)', 'Bildreihe fächert von der Mitte auf: y 60, scale 0.85, Drehung (i − Mitte) × 4° → 0',
                 '1 s, versetzt 80 ms ab Mitte', 'power3.out')
ZEILE_PARALLAX = ('Scroll (scrub)', 'Bild bewegt sich im Rahmen (yPercent −6 → 6, scale 1.15)', 'an Scroll gekoppelt', 'none')
ZEILE_REDUZIERT = '<p><code>prefers-reduced-motion</code> bzw. <code>?reduced=1</code>: alles sofort sichtbar, kein Parallax; Tabs wechseln ohne Animation.</p>'


def kopf(tag, titel, text='', text_attr='data-ib-item'):
    t = f'\n    <p class="ib-body ib-kopf__text" {text_attr}>{text}</p>' if text else ''
    return f'''  <header class="ib-kopf ib-kopf--zentriert" data-ib-stagger>
    <span class="ib-tag" data-ib-item>{tag}</span>
    <h2 class="ib-h2 ib-kopf__titel" data-ib-split>{titel}</h2>{t}
  </header>'''


def tabs_liste(pid, label, tabs):
    b = ''
    for i, t in enumerate(tabs):
        sel = 'true' if i == 0 else 'false'
        ti = '' if i == 0 else ' tabindex="-1"'
        b += f'\n      <button class="ib-tabs__tab" type="button" role="tab" id="{pid}-t{i}" aria-controls="{pid}-p{i}" aria-selected="{sel}"{ti}>{t}</button>'
    return f'''    <div class="ib-tabs__liste" role="tablist" aria-label="{label}" data-ib-reveal>
      <span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>{b}
    </div>'''


eintraege = []


def eintrag(slug, titel, beschreibung, bewegung):
    eintraege.append({'slug': slug, 'titel': titel, 'beschreibung': beschreibung, 'bewegung': bewegung})


# ======================================================================== 1. Einstiegskarten
def einstieg_karte(titel, text):
    return f'''    <a class="ib-karte ib-karte--text ib-s-einstieg__karte" href="#" data-ib-hover data-ib-item>
      <div class="ib-s-einstieg__inhalt">
        <h3 class="ib-karte__titel">{titel}</h3>
        <p class="ib-karte__text">{text}</p>
      </div>
      <span class="ib-karte__link">
        <span class="ib-s-einstieg__link-text">Mehr erfahren</span>
        <span data-ib-hover-pfeil>{icon("pfeil-rechts")}</span>
      </span>
    </a>'''


seite('sektionen/einstiegskarten', 'Einstiegskarten', 'Sektionen', '278:9126',
      css=['einstiegskarten.css'], php=['einstiegskarten.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'karte/karte.css'],
      markup=f'''{SCROLL}
<section class="ib-sektion ib-s-einstieg" data-flaeche="creme-warm">
  <header class="ib-kopf ib-kopf--zentriert" data-ib-stagger>
    <span class="ib-tag" data-ib-item>Unterstützung finden</span>
    <h2 class="ib-h2 ib-kopf__titel" data-ib-split>Wie können wir Ihnen helfen?</h2>
  </header>
  <div class="ib-s-einstieg__karten" data-ib-stagger>
{einstieg_karte('Ich suche einen Platz für mich', 'Zimmer, Alltag und Pflege – so leben Sie bei uns.')}
{einstieg_karte('Ich suche einen Platz für einen Angehörigen', 'Was Ihre Mutter oder Ihr Vater bei uns erwartet – und was es kostet.')}
{einstieg_karte('Ich brauche kurzfristig ein Ferienbett', 'Entlastung für einige Tage oder Wochen. Wir sagen Ihnen rasch, was frei ist.')}
  </div>
</section>
{SCROLL}''',
      notizen=f'''<h3>Einstiegskarten</h3>
<p>Frage als Titel und drei klickbare Einstiegskarten (Basis Karte Typ Text). Desktop: Titel + Text oben, «Mehr erfahren →» unten.
Mobile: nur Titel + Pfeil in einer Zeile (Text und Link-Label ausgeblendet). Args: <code>tag</code>, <code>titel</code>, <code>karten[]</code> (titel, text, link, link_label), <code>flaeche</code>.</p>
{tabelle([ZEILE_KOPF, ZEILE_STAGGER, ZEILE_HOVER])}
{ZEILE_REDUZIERT}''')
eintrag('einstiegskarten', 'Einstiegskarten', 'Frage als Titel und drei klickbare Einstiegskarten, mobil kompakt mit Pfeil.',
        'Titel aus Maske, Karten gestaffelt, Hover hebt Karte + Pfeil')


# ======================================================================== 2. Karten – Reihe
def text_karte(titel, text, link=None):
    if link:
        return f'''    <a class="ib-karte ib-karte--text" href="#" data-ib-hover data-ib-item>
      <h3 class="ib-karte__titel">{titel}</h3>
      <p class="ib-karte__text">{text}</p>
      <span class="ib-karte__link">{link} <span data-ib-hover-pfeil>→</span></span>
    </a>'''
    return f'''    <div class="ib-karte ib-karte--text" data-ib-item>
      <h3 class="ib-karte__titel">{titel}</h3>
      <p class="ib-karte__text">{text}</p>
    </div>'''


seite('sektionen/karten-reihe', 'Karten – Reihe', 'Sektionen', '276:7118',
      css=['karten-reihe.css'], php=['karten-reihe.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'karte/karte.css'],
      markup=f'''{SCROLL}
<section class="ib-sektion ib-s-kartenreihe" data-flaeche="creme-warm">
{kopf('Für Angehörige', 'Sie sind Teil unseres Alltags.', 'Angehörige sind uns herzlich willkommen – als Besuch, als Gesprächspartner und als wichtige Stütze für ihre Liebsten.')}
  <div class="ib-s-kartenreihe__karten" data-ib-stagger>
{text_karte('Gespräch &amp; Beratung', 'Wir nehmen uns Zeit für Ihre Fragen – vor dem Eintritt und während des ganzen Aufenthalts.', 'Gespräch vereinbaren')}
{text_karte('Besuchen &amp; Mitwirken', 'Essen Sie mit, begleiten Sie Ausflüge oder feiern Sie Feste gemeinsam mit uns.', 'Mehr erfahren')}
{text_karte('Begleitung am Lebensende', 'Im Sterbeprozess begleiten wir Bewohnende und ihre Angehörigen mit allem, was es braucht.', 'Mehr erfahren')}
  </div>
</section>
{SCROLL}''',
      notizen=f'''<h3>Karten – Reihe</h3>
<p>Sektionskopf + drei Karten nebeneinander (mobil untereinander, Abstand 12). Die Karte ist die Komponente «Karte» – Typ pro Karte wählbar
(<code>text</code>, <code>bild</code>, <code>zitat</code> …); im Figma-Beispiel Typ Text mit Link. Args: <code>tag</code>, <code>titel</code>, <code>text</code>, <code>karten[]</code> (= Args der Karte).</p>
{tabelle([ZEILE_KOPF, ZEILE_STAGGER, ZEILE_HOVER])}
{ZEILE_REDUZIERT}''')
eintrag('karten-reihe', 'Karten – Reihe', 'Sektionskopf und drei Karten nebeneinander, Kartentyp frei wählbar.',
        'Titel aus Maske, Karten gestaffelt, Hover bei verlinkten Karten')


# ======================================================================== 3. Karten – nur Text
seite('sektionen/karten-nur-text', 'Karten – nur Text', 'Sektionen', '276:7157',
      css=['karten-nur-text.css'], php=['karten-nur-text.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'karte/karte.css'],
      markup=f'''{SCROLL}
<section class="ib-sektion ib-s-nurtext" data-flaeche="creme-warm">
{kopf('Wohnbereiche', 'Drei Wohnbereiche,<br class="ib-s-nurtext__umbruch"> ein Zuhause.', 'Pflege und Betreuung sind in jedem Wohnbereich auf Ihre persönlichen Bedürfnisse zugeschnitten.')}
  <div class="ib-s-nurtext__karten" data-ib-stagger>
{text_karte('Allegra', 'Wohnbereich im Haupthaus mit vertrauten Bezugspersonen und Tagesstruktur.')}
{text_karte('Benjamin', 'Wohnbereich im Haupthaus – familiär, mit eigenem Aufenthaltsraum.')}
{text_karte('Villa Theresa', 'Geschützter Wohnbereich (Demenz-Heimat) mit abgestimmter Tagesstruktur im familiären Rahmen.')}
  </div>
</section>
{SCROLL}''',
      notizen=f'''<h3>Karten – nur Text</h3>
<p>Sektionskopf + Textkarten ohne Bild und ohne Link (Karte Typ Text, «Link anzeigen» aus → <code>&lt;div&gt;</code>, kein Hover).
Mobil kompakter: Padding 24, Radius 16. Der Titel bricht nur ab Desktop fest um (<code>&lt;br class="ib-s-nurtext__umbruch"&gt;</code>).</p>
{tabelle([ZEILE_KOPF, ZEILE_STAGGER])}
{ZEILE_REDUZIERT}''')
eintrag('karten-nur-text', 'Karten – nur Text', 'Sektionskopf und drei Textkarten ohne Bild und ohne Link.',
        'Titel aus Maske, Karten gestaffelt')


# ======================================================================== 4. Angebotsraster mit Umschalter
def kachel(titel, text, img):
    return f'''      <a class="ib-karte ib-karte--bild ib-s-angebote__kachel" href="#" data-ib-hover data-ib-item>
        <span class="ib-karte__foto"><img src="{IMG}foto/{img}" alt="" loading="lazy" data-ib-hover-bild></span>
        <h3 class="ib-s-angebote__titel">{titel}</h3>
        <p class="ib-karte__text">{text}</p>
      </a>'''


P = '[Kurzbeschreibung – Platzhalter]'
seite('sektionen/angebotsraster-umschalter', 'Angebotsraster mit Umschalter', 'Sektionen', '278:9294',
      css=['angebotsraster-umschalter.css'], php=['angebotsraster-umschalter.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'tabs/tabs.css', K + 'karte/karte.css'],
      markup=f'''{SCROLL}
<section class="ib-sektion ib-s-angebote" data-flaeche="creme">
{kopf('Unsere Angebote', 'Für jede Lebenslage<br> der passende Platz.')}
  <div class="ib-stack ib-stack--block" data-ib-tabs>
{tabs_liste('angebote', 'Unsere Angebote', ['Leben &amp; Wohnen', 'Pflege &amp; Betreuung'])}
    <div class="ib-s-angebote__raster" role="tabpanel" id="angebote-p0" aria-labelledby="angebote-t0" style="--ib-zeilen: 2" data-ib-stagger>
{kachel('Wohnen &amp; Pflege', 'Zimmer, Alltag und Pflege rund um die Uhr.', 'wohnen-pflege.jpg')}
{kachel('Entlastungszimmer', 'Einige Tage oder Wochen – auch kurzfristig.', 'entlastungszimmer.jpg')}
{kachel('Demenz-Heimat Villa Theresa', 'Geborgenheit und Garten für Menschen mit Demenz.', 'demenz-villa-theresa.jpg')}
{kachel('Tageszentrum TAZ', 'Tagsüber begleitet, abends wieder zu Hause.', 'tageszentrum-taz.jpg')}
    </div>
    <div class="ib-s-angebote__raster" role="tabpanel" id="angebote-p1" aria-labelledby="angebote-t1" style="--ib-zeilen: 2" data-ib-stagger hidden>
{kachel('[Pflege rund um die Uhr]', P, 'pflege-rund-um-die-uhr.jpg')}
{kachel('[Therapie &amp; Aktivierung]', P, 'therapie-aktivierung.jpg')}
{kachel('[Beratung für Angehörige]', P, 'beratung-angehoerige.jpg')}
{kachel('[Kultur &amp; Begegnung]', P, 'kultur-begegnung.jpg')}
    </div>
  </div>
</section>
{SCROLL}''',
      notizen=f'''<h3>Angebotsraster mit Umschalter</h3>
<p>Sektionskopf, Umschalter (Komponente «Tabs», hier auf Grün-hell-Leiste) und Bildkacheln. Die Tabs filtern das Raster:
jedes Tab-Panel ist ein eigenes Raster, die Kacheln (<code>data-ib-item</code>) wechseln gestaffelt.
Reihenfolge spaltenweise (Desktop: links oben, links unten, rechts oben, rechts unten) – <code>--ib-zeilen</code> = Anzahl Zeilen.
Inhalt Tab «Pflege &amp; Betreuung» ist in Figma nicht gestaltet → Platzhalter.</p>
{tabelle([ZEILE_KOPF, ('Scroll (88 %)', 'Umschalter von unten (y 48 → 0)', '1 s', 'power3.out'), ZEILE_STAGGER] + ZEILE_TABS +
         [('Hover', 'Kachel y −6, Foto scale 1.06', '450 / 800 ms', 'power3.out / power2.out')])}
{ZEILE_REDUZIERT}''')
eintrag('angebotsraster-umschalter', 'Angebotsraster mit Umschalter', 'Umschalter filtert ein Raster aus Bildkacheln mit Angeboten.',
        'Tabs mit gleitender Pille, Kacheln wechseln gestaffelt, Hover-Zoom')


# ======================================================================== 5. Karten-Raster mit Tabs und Detail
def merkmal(titel, text):
    return f'''      <div class="ib-karte ib-karte--merkmal" data-ib-item>
        <h3 class="ib-karte__titel">{titel}</h3>
        <p class="ib-karte__text">{text}</p>
      </div>'''


M = '[Text – Platzhalter]'
seite('sektionen/karten-raster-tabs-detail', 'Karten-Raster mit Tabs und Detail', 'Sektionen', '278:11234',
      css=['karten-raster-tabs-detail.css'], php=['karten-raster-tabs-detail.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'tabs/tabs.css', K + 'karte/karte.css'],
      markup=f'''{SCROLL}
<section class="ib-sektion ib-s-zimmer" data-flaeche="creme-warm">
{kopf('Ihr Zimmer', 'Hell, ruhig und<br class="ib-s-zimmer__umbruch"> ganz Ihres.')}
  <div class="ib-stack ib-stack--block" data-ib-tabs>
{tabs_liste('zimmer', 'Ihr Zimmer', ['Haupthaus', 'Villa Theresa'])}
    <div class="ib-s-zimmer__raster" role="tabpanel" id="zimmer-p0" aria-labelledby="zimmer-t0" data-ib-stagger>
{merkmal('Grosser Balkon', 'Die meisten Zimmer haben einen eigenen Balkon mit Blick ins Grüne.')}
{merkmal('Barrierefrei', 'Breite Türen, eigenes Bad und Notruf – sicher und selbstständig wohnen.')}
{merkmal('Eigene Möbel', 'Bringen Sie Ihren Lieblingssessel, Bilder und Erinnerungsstücke mit.')}
{merkmal('Reinigung &amp; Wäsche', 'Wir kümmern uns um Zimmerreinigung und Wäsche – im Tarif inbegriffen.')}
{merkmal('Frische Küche', 'Drei Mahlzeiten täglich, saisonal und regional aus unserer Küche.')}
{merkmal('Mitten in Aesch', 'Schnell im Ortskern oder in der Natur. Bus 65 direkt vor dem Haus.')}
    </div>
    <div class="ib-s-zimmer__raster" role="tabpanel" id="zimmer-p1" aria-labelledby="zimmer-t1" data-ib-stagger hidden>
{merkmal('[Merkmal 1]', M)}
{merkmal('[Merkmal 2]', M)}
{merkmal('[Merkmal 3]', M)}
{merkmal('[Merkmal 4]', M)}
{merkmal('[Merkmal 5]', M)}
{merkmal('[Merkmal 6]', M)}
    </div>
  </div>
  <p class="ib-s-zimmer__detail" data-ib-reveal>Ausstattungsdetails pro Zimmerkategorie bitte durch «Im Brüel» bestätigen lassen.</p>
</section>
{SCROLL}''',
      notizen=f'''<h3>Karten-Raster mit Tabs und Detail</h3>
<p>Sektionskopf, Tabs (Grün-hell-Leiste), Raster aus Merkmal-Karten (Komponente «Karte» Typ Merkmal, Creme auf Creme-warm) und eine
Detailzeile darunter. Desktop 3 Spalten, mobil 1 Spalte (Abstand 12). Inhalt Tab «Villa Theresa» ist in Figma nicht gestaltet → Platzhalter.</p>
{tabelle([ZEILE_KOPF, ('Scroll (88 %)', 'Tabs und Detailzeile von unten (y 48 → 0)', '1 s', 'power3.out'), ZEILE_STAGGER] + ZEILE_TABS)}
{ZEILE_REDUZIERT}''')
eintrag('karten-raster-tabs-detail', 'Karten-Raster mit Tabs und Detail', 'Tabs wechseln ein Raster aus Merkmal-Karten, darunter eine Detailzeile.',
        'Tabs mit gleitender Pille, Karten wechseln gestaffelt, Detail von unten')


# ======================================================================== 6. Bildreihe
def bild(groesse, img, prefix='ib-s-bildreihe__bild'):
    return f'    <div class="ib-bild {prefix} {prefix}--{groesse}"><img src="{IMG}foto/{img}" alt="" loading="lazy" data-ib-parallax></div>'


seite('sektionen/bildreihe', 'Bildreihe', 'Sektionen', '278:9049',
      css=['bildreihe.css'], php=['bildreihe.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'button/button.css'],
      markup=f'''{SCROLL}
<section class="ib-sektion ib-s-bildreihe" data-flaeche="creme">
{kopf('Warum Im Brüel', 'Im Brüel geht es nicht um schnelle Lösungen. Wir glauben, dass gutes Leben im Alter aus Fachkompetenz, Zeit füreinander und echter Gemeinschaft entsteht. Wir begleiten Sie dabei.')}
  <div class="ib-s-bildreihe__reihe" data-ib-faecher>
{bild('klein', 'tageszentrum-taz.jpg')}
{bild('mittel', 'entlastungszimmer.jpg')}
{bild('gross', 'wohnen-pflege.jpg')}
{bild('mittel', 'demenz-villa-theresa.jpg')}
{bild('klein', 'beratung-angehoerige.jpg')}
  </div>
  <div data-ib-reveal>
  {btn('Mehr über uns')}
  </div>
</section>
{SCROLL}''',
      notizen=f'''<h3>Bildreihe</h3>
<p>Sektionskopf, fünf Bilder symmetrisch gestaffelt (klein – mittel – gross – mittel – klein) und Button. Mobil nur die drei mittleren Bilder
(die äusseren sind ausgeblendet und werden vom Fächer ignoriert). Args: <code>tag</code>, <code>titel</code>, <code>bilder</code> (5 IDs), <code>button</code>.</p>
{tabelle([ZEILE_KOPF, ZEILE_FAECHER, ZEILE_PARALLAX, ('Scroll (88 %)', 'Button von unten (y 48 → 0)', '1 s', 'power3.out'),
          ('Hover Button', 'Pfeil rückt 4 px', '200 ms', 'ease-out')])}
{ZEILE_REDUZIERT}''')
eintrag('bildreihe', 'Bildreihe', 'Langer Titel, fünf gestaffelte Bilder und Button.',
        'Titel aus Maske, Fächer von der Mitte, Parallax, Button von unten')


# ======================================================================== 7. Bildreihe mit Text
def tag_eintrag(groesse, img, zeit, text):
    return f'''    <figure class="ib-s-tagesablauf__eintrag ib-s-tagesablauf__eintrag--{groesse}">
      <div class="ib-bild"><img src="{IMG}foto/{img}" alt="" loading="lazy" data-ib-parallax></div>
      <figcaption class="ib-s-tagesablauf__unterschrift">
        <span class="ib-s-tagesablauf__zeit">{zeit}</span>
        <span class="ib-s-tagesablauf__text">{text}</span>
      </figcaption>
    </figure>'''


seite('sektionen/bildreihe-text', 'Bildreihe mit Text', 'Sektionen', '275:5155',
      css=['bildreihe-text.css'], php=['bildreihe-text.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'button/button.css'],
      markup=f'''{SCROLL}
<section class="ib-sektion ib-s-tagesablauf" data-flaeche="creme">
{kopf('Ein Tag im Brüel', 'Der Tag gehört Ihnen.', 'Frühstück in Ruhe, am Vormittag Gedächtnistraining oder Singgruppe, nachmittags Besuch der Enkel – jeder Tag richtet sich nach Ihren Wünschen.', 'data-ib-woerter')}
  <div class="ib-s-tagesablauf__reihe" data-ib-faecher>
{tag_eintrag('klein', 'demenz-villa-theresa.jpg', '08.00', 'Frühstück in Ruhe')}
{tag_eintrag('mittel', 'therapie-aktivierung.jpg', '10.00', 'Spiel &amp; Aktivierung')}
{tag_eintrag('gross', 'alltag-im-haus.jpg', '12.00', 'Mittag im Restaurant Harfe')}
{tag_eintrag('mittel', 'kultur-begegnung.jpg', '15.00', 'Kultur &amp; Begegnung')}
{tag_eintrag('klein', 'warum.jpg', '18.00', 'Spaziergang am Abend')}
  </div>
  <div data-ib-reveal>
  {btn('Geschichten aus dem Alltag')}
  </div>
</section>
{SCROLL}''',
      notizen=f'''<h3>Bildreihe mit Text</h3>
<p>Sektionskopf mit Einleitungstext, fünf Bilder mit Bildunterschrift (Zeit + Beschreibung) und optionaler Button.
Figma-Booleans «Bild anzeigen», «Bild-Container anzeigen», «Button anzeigen» → Teile im Markup weglassen. Mobil nur die drei mittleren Einträge.</p>
{tabelle([('Scroll (85 %)', 'Tag y 48 → 0, Titelzeilen aus der Maske', '900 ms / 1.1 s', 'power3.out / power4.out'),
          ('Scroll (scrub, 80 % → 45 %)', 'Einleitungstext hellt Wort für Wort auf (Deckkraft 0.15 → 1, <code>data-ib-woerter</code>)', 'an Scroll gekoppelt', 'none'),
          ZEILE_FAECHER, ZEILE_PARALLAX, ('Scroll (88 %)', 'Button von unten (y 48 → 0)', '1 s', 'power3.out')])}
{ZEILE_REDUZIERT}''')
eintrag('bildreihe-text', 'Bildreihe mit Text', 'Tagesablauf als Bildreihe mit Zeit und Bildunterschrift, Einleitung hellt Wort für Wort auf.',
        'Wörter hellen auf (Scroll), Fächer von der Mitte, Parallax, Button von unten')


# ------------------------------------------------------------------------ Index-Daten
import json
import os

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sektionen_b.json'), 'w') as f:
    json.dump(eintraege, f, ensure_ascii=False, indent=2)
print('ok', len(eintraege))
