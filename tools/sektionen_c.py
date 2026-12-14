"""Erzeugt die Demo-Seiten der Sektionsgruppe c unter sektionen/.

personen-tabs, personen-raster, news-tabs, faq-ansprechpersonen, video-slider,
zwei-spalten-text-button, sprungnavigation.
Aufruf: cd tools && python3 sektionen_c.py
"""
from seite import seite

T = '../../'
IMG = T + 'shared/img/'
K = T + 'komponenten/'


def icon(name, cls='ib-icon'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="{IMG}icons.svg#{name}"/></svg>'


def btn(label, href='#'):
    """Markup wie komponenten/button/button.php (Primär, gross, mit Icon)."""
    return f'<a class="ib-btn" href="{href}">\n  <span>{label}</span>\n  <span class="ib-btn__icon">{icon("pfeil-rechts")}</span>\n</a>'


def tabelle(rows):
    r = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows)
    return f'<table><tr><th>Auslöser</th><th>Was passiert</th><th>Dauer</th><th>Easing</th></tr>{r}</table>'


def kopf(tag, titel, text='', zentriert=True):
    """Markup wie komponenten/sektionskopf/sektionskopf.php (Typ Sektion)."""
    z = ' ib-kopf--zentriert' if zentriert else ''
    t = f'\n  <p class="ib-body ib-kopf__text" data-ib-item>{text}</p>' if text else ''
    return (f'<header class="ib-kopf{z}" data-ib-stagger>\n  <span class="ib-tag" data-ib-item>{tag}</span>\n'
            f'  <h2 class="ib-h2 ib-kopf__titel" data-ib-split>{titel}</h2>{t}\n</header>')


def person(name, funktion, bild='', email='', zusatz=''):
    """Markup wie komponenten/karte/karte.php (Typ Person). Funktion mehrzeilig mit «\\n» (CSS pre-line)."""
    img = f'<img src="{IMG}team/{bild}" alt="" loading="lazy">' if bild else ''
    z = f'<p class="ib-karte__zusatz">{zusatz}</p>' if zusatz else ''
    href = f'mailto:{email}' if email else '#'
    return f'''  <article class="ib-karte ib-karte--person" data-ib-item>
    <div class="ib-bild">{img}</div>
    <div class="ib-karte__text-gruppe"><h3 class="ib-karte__name">{name}</h3><p class="ib-karte__funktion">{funktion}</p>{z}</div>
    <div class="ib-karte__kontakt"><a class="ib-pille" href="{href}">{icon("mail")}<span>E-Mail</span></a></div>
  </article>'''


def tabs(id_, label, eintraege):
    """Markup wie komponenten/tabs/tabs.php. eintraege = [(titel, inhalt_html), …]"""
    knoepfe, panels = '', ''
    for i, (titel, inhalt) in enumerate(eintraege):
        sel = 'true' if i == 0 else 'false'
        ti = '' if i == 0 else ' tabindex="-1"'
        hid = '' if i == 0 else ' hidden'
        knoepfe += f'\n    <button class="ib-tabs__tab" role="tab" id="{id_}-t{i}" aria-controls="{id_}-p{i}" aria-selected="{sel}"{ti}>{titel}</button>'
        panels += f'\n  <div role="tabpanel" id="{id_}-p{i}" aria-labelledby="{id_}-t{i}"{hid}>\n{inhalt}\n  </div>'
    return (f'<div class="ib-stack ib-stack--block" data-ib-tabs>\n  <div class="ib-tabs__liste" role="tablist" aria-label="{label}">\n'
            f'    <span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>{knoepfe}\n  </div>{panels}\n</div>')


PLATZ = '<div class="demo-platzhalter">↓ Scrollen</div>'
TABS_ROWS = [('Klick / Pfeiltaste', 'Creme-Pille gleitet zum Tab (x + Breite)', '450 ms', 'power3.inOut'),
             ('', 'alte Karten: y −12, ausblenden', '250 ms, versetzt 40 ms', 'power2.in'),
             ('', 'neue Karten: y 24 → 0, einblenden', '600 ms, versetzt 80 ms', 'power3.out')]
KOPF_ROWS = [('Scroll (88 %)', 'Titelzeilen gleiten aus der Maske (<code>data-ib-split</code>)', '1.1 s, versetzt 120 ms', 'power4.out'),
             ('Scroll (85 %)', 'Tag / Text: y 48 → 0, einblenden (<code>data-ib-stagger</code>)', '900 ms, versetzt 100 ms', 'power3.out')]

# =========================================================================
# 1. Personen – mit Tabs
# =========================================================================
GL = [
    ('Martin Vecchi', 'Geschäftsführer', 'martin-vecchi.jpg', 'martin.vecchi@az-imbruel.ch'),
    ('Franziska Laich', 'Leitung Pflege &amp; Betreuung\nMitglied der Geschäftsleitung', 'franziska-laich.jpg', 'franziska.laich@az-imbruel.ch'),
    ('Roman Burkard', 'Leitung Facilities &amp; Services\nLeitung Betriebsunterhalt\nMitglied der Geschäftsleitung', 'roman-burkard.jpg', 'roman.burkard@az-imbruel.ch'),
    ('Carolin Dabovic', 'Leitung Verwaltung\nMitglied der Geschäftsleitung', 'carolin-dabovic.jpg', 'carolin.dabovic@az-imbruel.ch'),
]
PFLEGE = [
    ('Stephanie Gschwind', 'Fachentwicklung Pflege &amp; Betreuung', 'stephanie-gschwind.jpg', 'stephanie.gschwind@az-imbruel.ch'),
    ('Marion Gross', 'RAI-Expertin', 'marion-gross.jpg', 'rai@az-imbruel.ch'),
    ('Tomás Soutelo', 'Leitung Wohnbereich Allegra EG\nHygieneverantwortlicher Pflege &amp; Betreuung', 'tomas-soutelo.jpg', 'tomas.soutelo@az-imbruel.ch'),
    ('Jessica Büchler', 'Leitung Wohnbereich Allegra 1', 'jessica-buchler.jpg', 'jessica.buechler@az-imbruel.ch'),
]
# Hotellerie/Verwaltung: in Figma nicht ausgearbeitet → Platzhalter
HOTEL = [('[Name]', '[Funktion Hotellerie]', b, '') for b in ['luca-gutekunst.jpg', 'maja-schroder.jpg', 'birgit-fiesel.jpg', 'angela-capafons.jpg']]
VERW = [('[Name]', '[Funktion Verwaltung]', b, '') for b in ['claudia-gilgen.jpg', 'jenny-palmer.jpg', 'tabea-john.jpg']]


def ptabs_raster(liste):
    return '  <div class="ib-s-ptabs__raster" data-ib-stagger>\n' + '\n'.join(person(*p) for p in liste) + '\n  </div>'


seite('sektionen/personen-tabs', 'Personen – mit Tabs', 'Sektionen', figma='278:8616',
      css=['personen-tabs.css'], php=['personen-tabs.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'tabs/tabs.css', K + 'karte/karte.css',
                 K + 'kontakt-pille/kontakt-pille.css', K + 'button/button.css', K + 'icon-button/icon-button.css'],
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-ptabs" data-flaeche="creme">
<div class="ib-s-ptabs__inhalt">
{kopf("Team", "Menschen, die für Sie da sind.", "Leitung, Pflege, Küche, Therapie und Verwaltung – lernen Sie die Gesichter hinter dem Brüel kennen.")}
{tabs("team", "Bereich", [("Geschäftsleitung", ptabs_raster(GL)), ("Pflege &amp; Betreuung", ptabs_raster(PFLEGE)),
                           ("Hotellerie", ptabs_raster(HOTEL)), ("Verwaltung", ptabs_raster(VERW))])}
<div class="ib-s-ptabs__aktion" data-ib-reveal>
{btn("Ganzes Team kennenlernen")}
</div>
</div>
</section>
{PLATZ}''',
      notizen=f'''<h3>Personen – mit Tabs</h3>
<p>Props: <code>tag</code>, <code>titel</code>, <code>text</code>, <code>bereiche</code> (je Tab: <code>titel</code> + <code>personen</code>), <code>button</code>, <code>flaeche</code>.
Karten = Komponente Karte Typ Person (E-Mail/Telefon/Erreichbarkeit optional). Mehrzeilige Funktion mit Zeilenumbruch im Feld.
Raster: Desktop 4 Spalten, Mobile 2 Spalten. Tab-Leiste in dieser Sektion gruen-hell (Figma), Mobile horizontal scrollbar.</p>
{tabelle(KOPF_ROWS + [('Scroll (85 %)', 'Personenkarten nacheinander (Mobile: einzeln per Batch)', '900 ms, versetzt 100 ms', 'power3.out')] + TABS_ROWS + [
 ('Scroll (88 %)', 'Button: y 48 → 0, einblenden', '1 s', 'power3.out'),
 ('Hover Pille', 'Mail-Icon wippt (scale 1.12, −6°)', '450 ms', 'back.out')])}
<p>Porträts ohne Parallax: Figma verlangt das ganze, unbeschnittene Porträt (4:5). Inhalte «Hotellerie» und «Verwaltung» sind Platzhalter.</p>''')

# =========================================================================
# 2. Personen – Raster
# =========================================================================
RASTER = PFLEGE + [
    ('Tanja Ilic', 'Leitung Wohnbereich Benjamin 1', 'tanja-ilic.jpg', 'tanja.ilic@az-imbruel.ch'),
    ('Vanessa Schmidlin', 'Leitung Wohnbereich Benjamin 2', 'vanessa-schmidlin.jpg', 'vanessa.schmidlin@az-imbruel.ch'),
    ('Erolinda Veseli', 'Leitung Wohnbereich B3', 'erolinda-veseli.jpg', 'erolinda.veseli@az-imbruel.ch'),
    ('Silvana Buchser', 'Leitung Stüebli Wintergarten', 'silvana-buchser.jpg', 'silvana.buchser@az-imbruel.ch'),
    ('Servet Cekaj', 'Leitung Demenz-Heimat Villa Theresa', 'servet-cekaj.jpg', 'servet.cekaj@az-imbruel.ch'),
    ('Ertan Sahin', 'Leitung Team Nachtwache', 'ertan-sahin.jpg', 'ertan.sahin@az-imbruel.ch'),
]
seite('sektionen/personen-raster', 'Personen – Raster', 'Sektionen', figma='278:9918',
      css=['personen-raster.css'], php=['personen-raster.php'], buehne=False,
      extra_css=[K + 'karte/karte.css', K + 'kontakt-pille/kontakt-pille.css'],
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-praster" data-flaeche="creme">
  <div class="ib-s-praster__kopf">
    <h2 class="ib-h2" data-ib-split>Team Pflege &amp; Betreuung</h2>
    <p class="ib-overline ib-s-praster__anzahl" data-ib-reveal="fade">{len(RASTER)} Personen</p>
  </div>
  <div class="ib-s-praster__raster" data-ib-stagger>
{chr(10).join(person(*p) for p in RASTER)}
  </div>
</section>''',
      notizen=f'''<h3>Personen – Raster</h3>
<p>Props: <code>titel</code>, <code>anzahl</code> (bool, «10 Personen»), <code>personen</code>, <code>flaeche</code>. Figma: Karten 2–10 ein-/ausblendbar → Liste kürzen.
Desktop 4 Spalten (Zeile 48 / Spalte 24), Mobile 2 Spalten (Zeile 32 / Spalte 12). Mehrere Raster untereinander = eine Sektion pro Gruppe.</p>
{tabelle([('Scroll (88 %)', 'Gruppentitel: Zeilen aus der Maske', '1.1 s', 'power4.out'),
          ('Scroll (88 %)', 'Anzahl blendet ein', '1 s', 'power3.out'),
          ('Scroll (85 %)', 'Karten nacheinander (Mobile: einzeln per Batch, 700 ms)', '900 ms, versetzt 100 ms', 'power3.out'),
          ('Hover Pille', 'Mail-Icon wippt', '450 ms', 'back.out')])}''')

# =========================================================================
# 3. News – mit Tabs
# =========================================================================
def news(titel, teaser, tag, img):
    """Markup wie komponenten/news-karte/news-karte.php – ohne Datum (Figma)."""
    return f'''  <article class="ib-news" data-ib-hover data-ib-item>
    <div class="ib-bild"><img src="{IMG}foto/{img}" alt="" loading="lazy"></div>
    <div class="ib-news__meta"><span class="ib-tag">{tag}</span></div>
    <h3 class="ib-news__titel"><a href="#">{titel}</a></h3>
    <p class="ib-news__teaser">{teaser}</p>
    <span class="ib-news__link" aria-hidden="true">Weiterlesen <span data-ib-hover-pfeil>→</span></span>
  </article>'''


N1 = news('Therapie &amp; Kultur diese Woche', 'Singgruppe, Kochgruppe, Circuittraining – das Programm im Haupthaus und in der Villa Theresa.', 'Wochenplan · KW 50', 'video-1.jpg')
N2 = news('Menüplan der Woche', 'Frische, saisonale Küche an sieben Tagen – auch für Gäste und Angehörige.', 'Restaurant Harfe', 'beratung-angehoerige.jpg')
N3 = news('Einblicke in den Alltag', 'Kleine Geschichten und Neuigkeiten aus dem Brüel.', 'News', 'alltag-im-haus.jpg')


def nraster(*karten):
    return '  <div class="ib-s-ntabs__raster" data-ib-stagger>\n' + '\n'.join(karten) + '\n  </div>'


seite('sektionen/news-tabs', 'News – mit Tabs', 'Sektionen', figma='278:8090',
      css=['news-tabs.css'], php=['news-tabs.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'tabs/tabs.css', K + 'news-karte/news-karte.css',
                 K + 'button/button.css', K + 'icon-button/icon-button.css'],
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-ntabs" data-flaeche="creme">
<div class="ib-s-ntabs__inhalt">
{kopf("Aktuelles", "Was gerade los ist.")}
{tabs("aktuelles", "Kategorie", [("News", nraster(N1, N2, N3)), ("Wochenpläne", nraster(N1)), ("Menüplan", nraster(N2))])}
<div class="ib-s-ntabs__aktion" data-ib-reveal>
{btn("Alle News &amp; Agenda")}
</div>
</div>
</section>''',
      notizen=f'''<h3>News – mit Tabs</h3>
<p>Props: <code>tag</code>, <code>titel</code>, <code>tabs</code> (je Tab Titel + Kategorie-Slug, leer = alle), <code>anzahl</code>, <code>button</code>.
Karten = Komponente News-Karte (im Loop), in dieser Sektion mit Bild fester Höhe (260 / Mobile 220), Titel H3, Teaser Klein, ohne Datum.
Desktop 3 Spalten, Mobile untereinander (Abstand 32).</p>
{tabelle(KOPF_ROWS + [('Scroll (85 %)', 'Karten nacheinander', '900 ms, versetzt 100 ms', 'power3.out'),
          ('Hover', 'Karte y −6, Bild scale 1.06, Pfeil x 6', '450 / 800 ms', 'power3.out / back.out(3)')] + TABS_ROWS + [
          ('Scroll (88 %)', 'Button: y 48 → 0', '1 s', 'power3.out')])}
<p>Inhalte der Tabs «Wochenpläne» und «Menüplan» in der Demo nur als Beispiel (je eine Karte).</p>''')

# =========================================================================
# 4. FAQ mit Ansprechpersonen
# =========================================================================
def akk(i, frage, antwort, offen=False):
    """Markup wie komponenten/akkordeon/akkordeon.php."""
    o = ' is-offen' if offen else ''
    return f'''  <div class="ib-akkordeon{o}">
    <h3><button class="ib-akkordeon__kopf" type="button" aria-expanded="{str(offen).lower()}" aria-controls="faq-{i}">
      <span>{frage}</span>
      <span class="ib-iconbtn" aria-hidden="true">{icon("plus", "ib-icon ib-icon--plus")}{icon("minus", "ib-icon ib-icon--minus")}</span>
    </button></h3>
    <div class="ib-akkordeon__panel" id="faq-{i}"><div class="ib-akkordeon__antwort"><p>{antwort}</p></div></div>
  </div>'''


FRAGEN = [('Was kostet ein Platz im Brüel?', 'Die Kosten setzen sich aus Pension, Betreuung und Pflege zusammen. [Platzhalter – mit Tarifen ergänzen]'),
          ('Wochenplan Therapie &amp; Kultur', '[Platzhalter – Antwort ergänzen]'),
          ('Wochenplan Essen &amp; Restaurant', '[Platzhalter – Antwort ergänzen]'),
          ('Wie schnell ist ein Ferienbett verfügbar?', '[Platzhalter – Antwort ergänzen]'),
          ('Wer hilft mir bei der Finanzierung?', '[Platzhalter – Antwort ergänzen]')]
seite('sektionen/faq-ansprechpersonen', 'FAQ mit Ansprechpersonen', 'Sektionen', figma='276:6294',
      css=['faq-ansprechpersonen.css'], php=['faq-ansprechpersonen.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'akkordeon/akkordeon.css', K + 'icon-button/icon-button.css',
                 K + 'karte/karte.css', K + 'kontakt-pille/kontakt-pille.css'],
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-faq" data-flaeche="creme-warm">
  <div class="ib-s-faq__raster">
    <div class="ib-s-faq__spalte">
{kopf("Häufige Fragen", "Gut zu wissen.", zentriert=False)}
      <div data-ib-reveal>
<div class="ib-akkordeon-liste" data-ib-akkordeon>
{chr(10).join(akk(i, f, a, i == 0) for i, (f, a) in enumerate(FRAGEN))}
</div>
      </div>
    </div>
    <div class="ib-s-faq__spalte">
{kopf("Ihre Ansprechpersonen", "Wir sind für Sie da.", zentriert=False)}
      <div class="ib-s-faq__personen" data-ib-stagger>
{person("Gabrielle Getzmann", "Bewohnerintegration", zusatz="Erreichbar: Montag, Dienstag, Donnerstag und Freitag")}
{person("Claudia Goldener", "Bewohneradministration", zusatz="Erreichbar: Montag, Dienstag, Donnerstag und Freitag")}
      </div>
    </div>
  </div>
</section>''',
      notizen=f'''<h3>FAQ mit Ansprechpersonen</h3>
<p>Props: <code>fragen_tag</code>, <code>fragen_titel</code>, <code>fragen</code> (Frage + Antwort-HTML), <code>offen</code>, <code>personen_tag</code>, <code>personen_titel</code>, <code>personen</code>.
Desktop zwei Spalten (612 : 506, Abstand 130 → als Anteil der Inhaltsbreite), Mobile untereinander (Abstand 80). Fläche creme-warm.</p>
{tabelle(KOPF_ROWS + [('Scroll (88 %)', 'Akkordeon-Liste: y 48 → 0', '1 s', 'power3.out'),
          ('Scroll (85 %)', 'Personenkarten nacheinander', '900 ms, versetzt 100 ms', 'power3.out'),
          ('Klick Frage', 'Höhe 0 → auto, Antwort y 8 → 0; andere Frage schliesst', '450 ms (zu 300 ms)', 'power3.out / power2.inOut'),
          ('', 'Fläche creme → gruen-dunkel, «+» dreht zu «−»', '300 / 450 ms', 'CSS ease-out')])}
<p>Porträts von Gabrielle Getzmann und Claudia Goldener fehlen in <code>shared/img/team/</code> → leerer Bildrahmen (grauer Grund) als Platzhalter. E-Mail-Adressen: Platzhalter.</p>''')

# =========================================================================
# 5. Video-Slider
# =========================================================================
VIDEOS = ['Warum ich gerne im Brüel arbeite', 'Was erwartet mich im Alterszentrum?', 'Die Kostenfrage, die sich alle stellen',
          'Was tun, wenn es plötzlich schnell gehen muss?', 'Warum ich gerne im Brüel arbeite']


def slide(i, titel):
    lazy = '' if i == 0 else ' loading="lazy"'
    return f'''    <article class="ib-s-video__slide" aria-roledescription="slide" aria-label="{i + 1} / {len(VIDEOS)}">
      <div class="ib-bild"><img src="{IMG}foto/video-1.jpg" alt=""{lazy} data-ib-parallax></div>
      <a class="ib-s-video__play" href="#" aria-label="Video abspielen: {titel}">{icon("play")}</a>
      <div class="ib-s-video__unterschrift">
        <p class="ib-klein">Video {i + 1} von {len(VIDEOS)}</p>
        <h3 class="ib-h3">{titel}</h3>
      </div>
    </article>'''


seite('sektionen/video-slider', 'Video-Slider', 'Sektionen', figma='276:9132',
      css=['video-slider.css'], php=['video-slider.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'icon-button/icon-button.css'],
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-video" data-flaeche="creme-warm">
<div class="ib-s-video__inhalt">
{kopf("Team-Videos", "Hören Sie, was unser Team erzählt.")}
<div class="ib-s-video__slider" data-ib-slider aria-roledescription="carousel" aria-label="Team-Videos">
  <div class="ib-s-video__viewport" data-slider-viewport tabindex="0" data-ib-reveal="scale">
{chr(10).join(slide(i, t) for i, t in enumerate(VIDEOS))}
  </div>
  <div class="ib-s-video__steuerung" data-ib-reveal="fade">
    <button type="button" class="ib-iconbtn ib-iconbtn--l ib-iconbtn--dezent" data-richtung="links" data-slider-prev aria-label="Vorheriges Video">{icon("pfeil-links")}</button>
    <div class="ib-s-video__punkte" data-slider-dots></div>
    <button type="button" class="ib-iconbtn ib-iconbtn--l ib-iconbtn--dezent" data-slider-next aria-label="Nächstes Video">{icon("pfeil-rechts")}</button>
  </div>
</div>
</div>
</section>
{PLATZ}''',
      notizen=f'''<h3>Video-Slider</h3>
<p>Props: <code>tag</code>, <code>titel</code>, <code>videos</code> (Titel, Bild-ID, URL), <code>flaeche</code>. Ein Video sichtbar:
Desktop/Wide volle Inhaltsbreite × 600, Mobile 342 × 440. Play-Button = Link aufs Video (Lightbox/Player im Theme anschliessen).
Slider = <code>data-ib-slider</code> (natives Scroll-Snap, Pfeiltasten, Wischen; funktioniert ohne GSAP). Punkte erzeugt ib-motion.js.</p>
{tabelle(KOPF_ROWS + [('Scroll (88 %)', 'Slider: scale 0.94 → 1, y 24 → 0', '1 s', 'power3.out'),
          ('Scroll (scrub)', 'Video-Still bewegt sich im Rahmen (yPercent −6 → 6)', 'an Scroll gekoppelt', 'none'),
          ('Scroll (88 %)', 'Steuerung blendet ein', '1 s', 'power3.out'),
          ('Pfeil / Punkt / Wischen', 'Slide gleitet (scroll-behavior smooth), aktiver Punkt wird 32 px breit', 'Browser / 300 ms', 'Browser / ease-out'),
          ('Hover Play', 'Play-Kreis scale 1.08', '450 ms', 'back.out'),
          ('Hover Pfeil', 'Icon rückt 3 px in Pfeilrichtung', '200 ms', 'ease-out')])}
<p>Video-Stills: alle fünf Slides zeigen <code>video-1.jpg</code> als Platzhalter (Figma: Slides 2–5 «ersetzen»).</p>''')

# =========================================================================
# 6. Zwei Spalten – Text mit Button
# =========================================================================
seite('sektionen/zwei-spalten-text-button', 'Zwei Spalten – Text mit Button', 'Sektionen', figma='278:8848',
      css=['zwei-spalten-text-button.css'], php=['zwei-spalten-text-button.php'], buehne=False,
      extra_css=[K + 'tag/tag.css', K + 'sektionskopf/sektionskopf.css', K + 'button/button.css', K + 'icon-button/icon-button.css'],
      markup=f'''{PLATZ}
<section class="ib-sektion ib-s-zweisp" data-flaeche="creme-warm">
<div class="ib-s-zweisp__inhalt">
{kopf("Feedback &amp; Spenden", "Gemeinsam machen wir das Brüel besser.")}
<div class="ib-s-zweisp__spalten">
  <div class="ib-s-zweisp__block ib-s-zweisp__block--feedback" data-ib-reveal="links">
    <span class="ib-tag ib-tag--invers">Feedback</span>
    <h3 class="ib-s-zweisp__titel">Ihre Meinung zählt.</h3>
    <p class="ib-body">Lob, Anregung oder Kritik? Ihre Rückmeldung hilft uns, jeden Tag ein bisschen besser zu werden.</p>
    {btn("Feedback geben")}
  </div>
  <div class="ib-s-zweisp__block ib-s-zweisp__block--bild" data-ib-reveal="rechts">
    <div class="ib-bild ib-s-zweisp__foto"><img src="{IMG}foto/kultur-begegnung.jpg" alt="" loading="lazy" data-ib-parallax></div>
    <span class="ib-tag ib-tag--invers">Spenden</span>
    <h3 class="ib-s-zweisp__titel">Freude schenken.</h3>
    <p class="ib-body">Mit Ihrer Spende ermöglichen Sie Ausflüge, Kulturanlässe und kleine Extras im Alltag unserer Bewohnenden.</p>
    <p class="ib-klein-b">Spendenkonto: IBAN CH76 0844 0256 6187 2200 1</p>
    {btn("Jetzt spenden")}
  </div>
</div>
</div>
</section>
{PLATZ}''',
      notizen=f'''<h3>Zwei Spalten – Text mit Button</h3>
<p>Props: <code>tag</code>, <code>titel</code>, <code>bloecke</code> (je Tag, Titel, Text, optional Hinweis, Bild, Button). Block ohne Bild = Fläche gruen-dunkel,
mit Bild = Foto mit Verlauf (unten 85 % schwarz). Desktop nebeneinander (Abstand 16), Mobile untereinander (12). Fläche creme-warm.</p>
{tabelle(KOPF_ROWS + [('Scroll (88 %)', 'Feedback-Block von links (x −40 → 0), Mobile von unten (y 30)', '1 s', 'power3.out'),
          ('Scroll (88 %)', 'Spenden-Block von rechts (x 40 → 0), Mobile von unten', '1 s', 'power3.out'),
          ('Scroll (scrub)', 'Foto bewegt sich im Rahmen', 'an Scroll gekoppelt', 'none'),
          ('Hover Button', 'Pfeil rückt 4 px', '200 ms', 'ease-out')])}
<p>Foto «Spenden» aus Figma nicht im Repo → <code>kultur-begegnung.jpg</code> als Platzhalter.</p>''')

# =========================================================================
# 7. Sprungnavigation
# =========================================================================
ANKER = [('Geschäftsleitung', 'geschaeftsleitung'), ('Pflege &amp; Betreuung', 'pflege-betreuung'),
         ('Therapie, Kultur &amp; Tiere', 'therapie-kultur-tiere'), ('Hotellerie', 'hotellerie'), ('Verwaltung', 'verwaltung')]
AKTIV = ' aria-current="true"'
pillen = '\n'.join(f'        <li><a class="ib-s-sprung__pille" href="#{a}"{AKTIV if i == 0 else ""}>{l}</a></li>'
                   for i, (l, a) in enumerate(ANKER))
ziele = '\n'.join(f'''<section class="ib-sektion" id="{a}" data-flaeche="{"creme-warm" if i % 2 else "creme"}">
  <h2 class="ib-h2">{l}</h2>
  <p class="ib-body ib-gedaempft">[Platzhalter – Inhalt der Sektion «{l}»]</p>
  <div class="demo-platzhalter">Abschnitt {i + 1} von {len(ANKER)}</div>
</section>''' for i, (l, a) in enumerate(ANKER))

seite('sektionen/sprungnavigation', 'Sprungnavigation', 'Sektionen', figma='278:9589',
      css=['sprungnavigation.css'], php=['sprungnavigation.php'], js=['sprungnavigation.js'], buehne=False,
      markup=f'''<div class="ib-sektion ib-s-sprung ib-s-sprung--sticky" data-flaeche="creme" data-ib-sprung>
  <nav class="ib-s-sprung__nav" aria-label="Auf dieser Seite">
    <div class="ib-s-sprung__liste">
      <span class="ib-s-sprung__indikator" aria-hidden="true"></span>
      <ul class="ib-s-sprung__pillen" role="list">
{pillen}
      </ul>
    </div>
  </nav>
</div>
{ziele}''',
      notizen=f'''<h3>Sprungnavigation</h3>
<p>Props: <code>eintraege</code> (Label + Anker = id der Ziel-Sektion), <code>sticky</code>, <code>label</code>, <code>flaeche</code>.
Standard (Figma): Leiste zentriert, oben 0 / unten sektion-vertikal Abstand. Variante <code>--sticky</code> (Demo): Leiste bleibt oben stehen.
Eigenes JS <code>sprungnavigation.js</code> (Scrollspy mit ScrollTrigger, Fallback IntersectionObserver).</p>
{tabelle([('Scroll (Abschnitt kreuzt Bildschirmmitte)', 'Creme-Pille gleitet zum Link (x + Breite), <code>aria-current</code> wechselt', '450 ms', 'power3.inOut'),
          ('', 'Mobile: Leiste scrollt die aktive Pille in die Mitte', 'Browser (smooth)', '–'),
          ('Klick', 'Weiches Scrollen zum Anker, URL-Hash wird gesetzt', 'Browser (smooth)', '–'),
          ('Gedrückt', 'Pille scale(0.97)', '100 ms', 'ease-out'),
          ('Reduzierte Bewegung', 'Pille springt ohne Animation, Scrollen ohne Animation', '–', '–')])}''')

print('ok – sektionen c')
