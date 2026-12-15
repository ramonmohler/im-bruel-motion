"""Erzeugt die Demo-Seiten unter komponenten/ (Atome, Moleküle, Organismen)."""
from seite import seite

T = '../../'
IMG = T + 'shared/img/'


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


# ---------------------------------------------------------------- Button
seite('komponenten/button', 'Button', 'Atome', '257:956',
      css=['button.css'], php=['button.php'], extra_css=['../icon-button/icon-button.css'],
      markup=f'''
<p class="demo-buehne__titel">Gross · mit Icon</p>
<div class="demo-reihe">
{btn('Gespräch vereinbaren')}
{btn('Mehr erfahren', 'sekundaer')}
{btn('Alle Angebote', 'ghost')}
{btn('Jetzt spenden', 'akzent')}
</div>
<p class="demo-buehne__titel">Klein · ohne Icon</p>
<div class="demo-reihe">
{btn('Details', klein=True)}
{btn('Details', 'sekundaer', klein=True)}
{btn('Details', 'ghost', klein=True)}
{btn('Kontakt', 'akzent', klein=True)}
</div>
<p class="demo-buehne__titel">Deaktiviert</p>
<div class="demo-reihe">
<button type="button" class="ib-btn" disabled><span>Nachricht senden</span><span class="ib-btn__icon">{icon("pfeil-rechts")}</span></button>
</div>''',
      notizen=f'''
<h3>Button</h3>
<p>Stil: <code>--sekundaer</code>, <code>--ghost</code>, <code>--akzent</code> (Standard = Primär). Grösse: <code>--klein</code> (ohne Icon).
Icon ist in Figma ein Boolean («Icon anzeigen») → im Markup einfach <code>.ib-btn__icon</code> weglassen.</p>
{tabelle([
 ('Hover', 'Pille wird rechts 4 px länger, Kreis mit Pfeil rückt 4 px mit', '200 ms', 'ease-out (power3.out)'),
 ('Hover ohne Icon', 'Pille wächst links und rechts je 3 px', '200 ms', 'ease-out'),
 ('Gedrückt', 'scale(0.97)', '100 ms', 'ease-out'),
 ('Fokus (Tastatur)', '2 px Ring, Abstand 2 px + Pille wie Hover', '–', '–'),
 ('Deaktiviert', 'Deckkraft 40 %', '–', '–')])}
<p>Reines CSS, kein JavaScript. Die Fläche liegt auf <code>::before</code> – der Button selbst behält seine Grösse, nichts daneben verschiebt sich. Keine Schatten, keine Farbwechsel (Figma DS v1.4).</p>''')

# ---------------------------------------------------------------- Icon-Button
ib_rows = ''
for stil in ['', 'hell', 'dezent', 'transparent']:
    cls = f' ib-iconbtn--{stil}' if stil else ''
    ib_rows += f'''<div class="demo-reihe">
<button type="button" class="ib-iconbtn ib-iconbtn--s{cls}" aria-label="Weiter">{icon("pfeil-rechts")}</button>
<button type="button" class="ib-iconbtn{cls}" aria-label="Weiter">{icon("pfeil-rechts")}</button>
<button type="button" class="ib-iconbtn ib-iconbtn--l{cls}" aria-label="Weiter">{icon("pfeil-rechts")}</button>
<button type="button" class="ib-iconbtn ib-iconbtn--l{cls}" data-richtung="links" aria-label="Zurück">{icon("pfeil-links")}</button>
</div>
'''
seite('komponenten/icon-button', 'Icon-Button', 'Atome', '257:814',
      css=['icon-button.css'], php=['icon-button.php'],
      markup='<div style="background:var(--ib-creme-warm);padding:32px;border-radius:24px;display:flex;flex-direction:column;gap:16px">\n' + ib_rows + '</div>',
      notizen=f'''<h3>Icon-Button</h3>
<p>Grösse: <code>--s</code> 32 · Standard 36 (M) · <code>--l</code> 52. Stil: Primär (Standard), <code>--hell</code>, <code>--dezent</code>, <code>--transparent</code>.
Richtung des Hover-Ausschlags über <code>data-richtung="links|runter"</code>.</p>
{tabelle([('Hover', 'Icon rückt 3 px in Pfeilrichtung', '200 ms', 'ease-out'), ('Gedrückt', 'scale(0.94)', '100 ms', 'ease-out')])}''')

# ---------------------------------------------------------------- Tag + Pille + Aufzählung (Basis)
seite('komponenten/kontakt-pille', 'Kontakt-Pille', 'Atome', '257:986',
      css=['kontakt-pille.css'], php=['kontakt-pille.php'],
      markup=f'''<div class="demo-reihe">
<a class="ib-pille" href="mailto:sekretariat@az-imbruel.ch">{icon("mail")}<span>E-Mail</span></a>
<a class="ib-pille" href="tel:+41617563344">{icon("telefon")}<span>061 756 33 44</span></a>
<a class="ib-pille ib-pille--weiss" href="mailto:sekretariat@az-imbruel.ch">{icon("mail")}<span>E-Mail</span></a>
</div>''',
      notizen=tabelle([('Hover', 'Icon skaliert auf 1.15 (keine Rotation)', '450 ms', 'back.out'), ('Gedrückt', 'scale(0.97)', '100 ms', 'ease-out')]))

seite('komponenten/aufzaehlung', 'Aufzählung', 'Atome', '299:10394',
      css=['aufzaehlung.css'], php=['aufzaehlung.php'],
      markup='''<ul class="ib-liste" role="list" data-ib-stagger>
  <li data-ib-item>Fachliche, personelle und organisatorische Führung eines Wohnbereichs</li>
  <li data-ib-item>Wertschätzende Führung, Förderung und Entwicklung des Teams</li>
  <li data-ib-item>Sicherstellung einer hohen Pflege- und Betreuungsqualität</li>
  <li data-ib-item>Begleitung von Lernenden und Mitgestaltung von Pflegeprozessen</li>
</ul>''',
      notizen=tabelle([('Scroll (85 %)', 'Punkte erscheinen nacheinander (y 48 → 0)', '900 ms, versetzt 100 ms', 'power3.out')]))

# ---------------------------------------------------------------- Tabs
seite('komponenten/tabs', 'Tabs', 'Atome', '257:972', css=['tabs.css'], php=['tabs.php'],
      extra_css=['../news-karte/news-karte.css', '../tag/tag.css'],
      markup=f'''<div class="ib-stack ib-stack--block" data-ib-tabs>
  <div class="ib-tabs__liste" role="tablist" aria-label="Kategorie">
    <span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>
    <button class="ib-tabs__tab" role="tab" id="t-alle" aria-selected="true" aria-controls="p-alle">Alle</button>
    <button class="ib-tabs__tab" role="tab" id="t-news" aria-selected="false" aria-controls="p-news" tabindex="-1">News</button>
    <button class="ib-tabs__tab" role="tab" id="t-agenda" aria-selected="false" aria-controls="p-agenda" tabindex="-1">Agenda</button>
  </div>
  <div id="p-alle" role="tabpanel" aria-labelledby="t-alle" class="ib-raster ib-raster--3">
    <p data-ib-item class="ib-lead">Panel «Alle»: Inhalte gleiten nacheinander herein.</p>
    <p data-ib-item>Elemente im Panel tragen <code>data-ib-item</code>.</p>
    <p data-ib-item>Pfeiltasten, Home und End wechseln die Tabs.</p>
  </div>
  <div id="p-news" role="tabpanel" aria-labelledby="t-news" class="ib-raster ib-raster--3" hidden>
    <p data-ib-item class="ib-lead">Panel «News»</p><p data-ib-item>Zweites Element</p><p data-ib-item>Drittes Element</p>
  </div>
  <div id="p-agenda" role="tabpanel" aria-labelledby="t-agenda" class="ib-raster ib-raster--3" hidden>
    <p data-ib-item class="ib-lead">Panel «Agenda»</p><p data-ib-item>Zweites Element</p><p data-ib-item>Drittes Element</p>
  </div>
</div>''',
      notizen=f'''<h3>Tabs</h3><p>Die Creme-Pille (Figma Zustand «Aktiv») ist ein eigener Indikator <code>[data-ib-tab-indikator]</code>, der zum aktiven Tab gleitet.</p>
{tabelle([('Klick / Pfeiltaste', 'Indikator gleitet zum Tab (x + Breite)', '450 ms', 'power3.inOut'),
          ('', 'alte Elemente: y −12, ausblenden', '250 ms, versetzt 40 ms', 'power2.in'),
          ('', 'neue Elemente: y 24 → 0, einblenden', '600 ms, versetzt 80 ms', 'power3.out')])}''')

# ---------------------------------------------------------------- Akkordeon
def akk(frage, antwort, offen=False, i=0):
    o = ' is-offen' if offen else ''
    return f'''  <div class="ib-akkordeon{o}">
    <h3><button class="ib-akkordeon__kopf" type="button" aria-expanded="{str(offen).lower()}" aria-controls="akk-{i}">
      <span>{frage}</span>
      <span class="ib-iconbtn" aria-hidden="true">{icon("plus", "ib-icon ib-icon--plus")}{icon("minus", "ib-icon ib-icon--minus")}</span>
    </button></h3>
    <div class="ib-akkordeon__panel" id="akk-{i}"><div class="ib-akkordeon__antwort"><p>{antwort}</p></div></div>
  </div>'''

seite('komponenten/akkordeon', 'Akkordeon', 'Moleküle', '258:811',
      css=['akkordeon.css'], php=['akkordeon.php'], extra_css=['../icon-button/icon-button.css'],
      markup='<div class="ib-akkordeon-liste" data-ib-akkordeon style="max-width:612px">\n' + '\n'.join([
          akk('Was kostet ein Platz im Brüel?', 'Die Kosten setzen sich aus Pension, Betreuung und Pflege zusammen. [Platzhalter – mit Tarifen ergänzen]', True, 1),
          akk('Wie schnell ist ein Ferienbett verfügbar?', '[Platzhalter – Antwort ergänzen]', False, 2),
          akk('Wer hilft mir bei der Finanzierung?', 'Unsere Bewohneradministration berät Sie gerne. [Platzhalter]', False, 3)]) + '\n</div>',
      notizen=f'''<h3>Akkordeon</h3><p>Eine Frage offen (Standard). Mehrere gleichzeitig: <code>data-ib-akkordeon="mehrere"</code>. Funktioniert ohne GSAP.</p>
{tabelle([('Klick', 'Höhe 0 → auto', '450 ms (zu: 300 ms)', 'power3.out / power2.inOut'),
          ('', 'Antwort: y 8 → 0, einblenden', '400 ms, +100 ms', 'power3.out'),
          ('', 'Fläche creme → dunkelgrün, «+» dreht zu «−»', '300 / 450 ms', 'CSS ease-out'),
          ('Hover', 'keine Bewegung', '–', '–')])}''')

# ---------------------------------------------------------------- Listenzeile
def zeile(titel, beschr, typ='link', flaeche=''):
    fl = f' ib-zeile--{flaeche}' if flaeche else ''
    if typ == 'preis':
        return f'''  <li class="ib-zeile ib-zeile--ohne"><span class="ib-zeile__text"><span class="ib-zeile__titel">{titel}</span><span class="ib-zeile__beschreibung">{beschr}</span></span><span class="ib-zeile__betrag">187.00</span></li>'''
    akt = f'<span class="ib-tag">PDF</span><span class="ib-iconbtn" data-richtung="runter">{icon("pfeil-runter")}</span>' if typ == 'download' else f'<span class="ib-iconbtn">{icon("pfeil-rechts")}</span>'
    return f'''  <li><a class="ib-zeile ib-zeile--{typ}{fl}" href="#">
    <span class="ib-zeile__text"><span class="ib-zeile__titel">{titel}</span><span class="ib-zeile__beschreibung">{beschr}</span></span>
    <span class="ib-zeile__aktion">{akt}</span>
  </a></li>'''

seite('komponenten/listenzeile', 'Listenzeile', 'Moleküle', '258:859',
      css=['listenzeile.css'], php=['listenzeile.php'], extra_css=['../icon-button/icon-button.css', '../tag/tag.css'],
      markup='<ul class="ib-listenzeilen" role="list" data-ib-stagger style="max-width:612px">\n' + '\n'.join([
          zeile('Anfahrt Haupthaus', 'PDF', 'download'),
          zeile('Anfahrt / Lageplan Demenz-Heimat Villa Theresa', 'PDF', 'download', 'abgesetzt'),
          zeile('Mitarbeiter/-in Hauswirtschaft 60–80 % (w/m)', 'Hotellerie', 'link'),
          zeile('Pension', 'pro Tag, Einzelzimmer', 'preis')]).replace('<li', '<li data-ib-item', 4) + '\n</ul>',
      notizen=f'''<h3>Listenzeile</h3><p>Typ: <code>--download</code> | <code>--link</code> | Preis (<code>--ohne</code>). Fläche: Seite (Standard) | <code>--abgesetzt</code>.</p>
{tabelle([('Hover', 'Pfeil rückt 3 px (Download nach unten)', '200 ms', 'ease-out'), ('Scroll', 'Zeilen erscheinen nacheinander', '900 ms, versetzt 100 ms', 'power3.out')])}''')

# ---------------------------------------------------------------- Tabelle
seite('komponenten/tabelle', 'Tabelle', 'Moleküle', '276:9964',
      css=['tabelle.css'], php=['tabelle.php'], extra_css=['../listenzeile/listenzeile.css'],
      markup='''<div class="ib-tabelle" data-ib-reveal style="max-width:640px">
  <div class="ib-tabelle__kopf" aria-hidden="true"><span>Position</span><span>CHF</span></div>
  <ul class="ib-listenzeilen" role="list" data-ib-stagger aria-label="Eintritt, Austritt und Pauschalen (CHF)">
    <li data-ib-item><div class="ib-zeile ib-zeile--ohne"><span class="ib-zeile__text"><span class="ib-zeile__titel">Eintrittspauschale</span><span class="ib-zeile__beschreibung">Administrativer Aufwand, einmalig</span></span><span class="ib-zeile__betrag">400.00</span></div></li>
    <li data-ib-item><div class="ib-zeile ib-zeile--ohne"><span class="ib-zeile__text"><span class="ib-zeile__titel">Kennzeichnung der Wäsche</span><span class="ib-zeile__beschreibung">obligatorisch, einmalig</span></span><span class="ib-zeile__betrag">80.00</span></div></li>
    <li data-ib-item><div class="ib-zeile ib-zeile--ohne"><span class="ib-zeile__text"><span class="ib-zeile__titel">Vorauszahlung</span><span class="ib-zeile__beschreibung">unverzinslich, wird verrechnet</span></span><span class="ib-zeile__betrag">12’000.00</span></div></li>
    <li data-ib-item><div class="ib-zeile ib-zeile--ohne"><span class="ib-zeile__text"><span class="ib-zeile__titel">Notfall-Eintritt</span><span class="ib-zeile__beschreibung">statt Eintrittspauschale, innert 3 Tagen</span></span><span class="ib-zeile__betrag">750.00</span></div></li>
    <li data-ib-item><div class="ib-zeile ib-zeile--ohne"><span class="ib-zeile__text"><span class="ib-zeile__titel">Reservation bis 7 Tage</span><span class="ib-zeile__beschreibung">pro Tag, ab Bezugsbereitschaft des Zimmers</span></span><span class="ib-zeile__betrag">175.00</span></div></li>
    <li data-ib-item><div class="ib-zeile ib-zeile--ohne"><span class="ib-zeile__text"><span class="ib-zeile__titel">Reservation ab 8. Tag</span><span class="ib-zeile__beschreibung">pro Tag, bis zum Eintrittstag</span></span><span class="ib-zeile__betrag">225.00</span></div></li>
  </ul>
  <p class="ib-tabelle__fuss">Hotellerietarif pro Person und Tag, zuzüglich Betreuung und Pflege.</p>
</div>''',
      notizen=f'''<h3>Tabelle</h3><p>Preistabelle aus Listenzeilen Typ Preis (Figma «Preistabelle mit Text»). Beträge aus Figma.</p>
{tabelle([('Scroll (88 %)', 'Tabelle: y 48 → 0, einblenden', '1 s', 'power3.out'),
          ('Scroll (85 %)', 'Zeilen erscheinen nacheinander', '900 ms, versetzt 100 ms', 'power3.out')])}''')

# ---------------------------------------------------------------- Kennzahlen
seite('komponenten/kennzahlen', 'Kennzahlen-Box', 'Moleküle', '258:884',
      css=['kennzahlen.css'], php=['kennzahlen.php'],
      markup='''<div class="ib-kennzahlen" data-ib-reveal="scale">
  <div class="ib-kennzahlen__item"><span class="ib-kennzahl ib-kennzahlen__zahl" data-ib-zahl="160">160</span><span class="ib-kennzahlen__bez">Mitarbeitende</span></div>
  <span class="ib-kennzahlen__trenner" aria-hidden="true"></span>
  <div class="ib-kennzahlen__item"><span class="ib-kennzahl ib-kennzahlen__zahl" data-ib-zahl="12">12</span><span class="ib-kennzahlen__bez">Nationen</span></div>
  <span class="ib-kennzahlen__trenner" aria-hidden="true"></span>
  <div class="ib-kennzahlen__item"><span class="ib-kennzahl ib-kennzahlen__zahl" data-ib-zahl="7">7</span><span class="ib-kennzahlen__bez">Lehrberufe</span></div>
</div>''',
      notizen=tabelle([('Scroll (88 %)', 'Box: scale 0.94 → 1, y 24 → 0', '1 s', 'power3.out'), ('Scroll (85 %)', 'Zahlen zählen von 0 hoch', '1.8 s', 'power2.out')]) + '<p>Layout Kompakt: <code>.ib-kennzahlen--kompakt</code>. Startwert: <code>data-von</code>, Einheit: <code>data-suffix</code>.</p>')

# ---------------------------------------------------------------- Sektionskopf
seite('komponenten/sektionskopf', 'Sektionskopf', 'Moleküle', '273:4711',
      css=['sektionskopf.css'], php=['sektionskopf.php'], extra_css=['../tag/tag.css'], buehne=False,
      markup='''<section class="ib-sektion">
  <header class="ib-kopf ib-kopf--zentriert" data-ib-stagger>
    <ol class="ib-kopf__breadcrumb" data-ib-item><li><a href="#">Zuhause</a></li><li>News &amp; Agenda</li></ol>
    <h1 class="ib-display ib-kopf__titel" data-ib-split="sofort">News &amp; Agenda</h1>
    <p class="ib-body ib-kopf__text" data-ib-item>Was gerade läuft im Brüel: Berichte aus dem Alltag, Anlässe und Neuigkeiten aus dem Haus.</p>
  </header>
</section>
<section class="ib-sektion" data-flaeche="creme-warm">
  <header class="ib-kopf" data-ib-stagger>
    <span class="ib-tag" data-ib-item>Unsere Haltung</span>
    <h2 class="ib-h2 ib-kopf__titel" data-ib-split>Würde, Nähe und ein offenes Haus</h2>
    <p class="ib-body ib-kopf__text" data-ib-item>Kurzer Einleitungstext der Sektion.</p>
  </header>
</section>''',
      notizen=f'''<h3>Sektionskopf</h3><p>Typ Seitentitel: <code>h1.ib-display</code> + Breadcrumb, Typ Sektion: <code>h2.ib-h2</code> + Tag. Ausrichtung: <code>.ib-kopf--zentriert</code>.</p>
{tabelle([('Laden (Seitentitel)', 'Titelzeilen gleiten aus der Maske (<code>data-ib-split="sofort"</code>)', '1.1 s, versetzt 120 ms', 'power4.out'),
          ('Scroll (Sektion)', 'Titelzeilen aus der Maske (<code>data-ib-split</code>)', '1.1 s, versetzt 120 ms', 'power4.out'),
          ('Scroll', 'Tag, Breadcrumb, Text: y 48 → 0', '900 ms, versetzt 100 ms', 'power3.out')])}<p>SplitText (GSAP 3.13, kostenlos) teilt nach Zeilen und baut die Maske selbst (<code>mask: "lines"</code>), auch nach Resize.</p>''')

# ---------------------------------------------------------------- Formular
seite('komponenten/formular', 'Formular', 'Moleküle', '298:10399',
      css=['formular.css'], php=['formular.php'], js=['formular.js'],
      extra_css=['../button/button.css'],
      markup=f'''<form class="ib-form" data-ib-formular novalidate style="max-width:760px">
  <div class="ib-feld">
    <label class="ib-feld__label" for="f-anliegen">Worum geht es?<span class="ib-pflicht" aria-hidden="true">*</span></label>
    <select class="ib-feld__input" id="f-anliegen" name="anliegen" required>
      <option value="">– Bitte auswählen –</option>
      <option>Alterszentrum</option><option>Demenzheimat</option><option>Tageszentrum (TAZ)</option>
      <option>Anfrage Zimmer</option><option>Rückruf anfordern</option><option>Beschwerde</option><option>Rückmeldung</option>
    </select>
  </div>
  <div class="ib-form__zeile">
    <div class="ib-feld">
      <label class="ib-feld__label" for="f-vorname">Vorname<span class="ib-pflicht" aria-hidden="true">*</span></label>
      <input class="ib-feld__input" id="f-vorname" name="vorname" required placeholder="Bitte eingeben" aria-describedby="f-vorname-hilfe">
      <p class="ib-feld__hilfe" id="f-vorname-hilfe" hidden>Bitte füllen Sie dieses Feld aus.</p>
    </div>
    <div class="ib-feld">
      <label class="ib-feld__label" for="f-email">E-Mail<span class="ib-pflicht" aria-hidden="true">*</span></label>
      <input class="ib-feld__input" id="f-email" name="email" type="email" required placeholder="name@beispiel.ch" aria-describedby="f-email-hilfe">
      <p class="ib-feld__hilfe" id="f-email-hilfe" hidden>Bitte geben Sie eine gültige E-Mail-Adresse ein.</p>
    </div>
  </div>
  <fieldset class="ib-wahl-gruppe">
    <legend>Erreichbarkeit für Rückruf<span class="ib-pflicht" aria-hidden="true">*</span></legend>
    <div class="ib-wahl-gruppe__optionen">
      <label class="ib-wahl ib-wahl--radio"><input type="radio" name="rueckruf" value="vormittags" checked><span class="ib-wahl__box"></span><span>Vormittags</span></label>
      <label class="ib-wahl ib-wahl--radio"><input type="radio" name="rueckruf" value="nachmittags"><span class="ib-wahl__box"></span><span>Nachmittags</span></label>
      <label class="ib-wahl ib-wahl--radio"><input type="radio" name="rueckruf" value="abends"><span class="ib-wahl__box"></span><span>Abends</span></label>
    </div>
  </fieldset>
  <div class="ib-feld">
    <label class="ib-feld__label" for="f-nachricht">Nachricht<span class="ib-pflicht" aria-hidden="true">*</span></label>
    <textarea class="ib-feld__input" id="f-nachricht" name="nachricht" required placeholder="Wie können wir Ihnen helfen?"></textarea>
  </div>
  <label class="ib-wahl"><input type="checkbox" name="datenschutz" required><span class="ib-wahl__box"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 12.5L10 16.5L18 8" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span>Ich habe die Datenschutzerklärung gelesen und bin einverstanden.</span></label>
  <div class="ib-meldung" role="status" data-ib-meldung hidden>
    <span class="ib-meldung__symbol" aria-hidden="true">✓</span>
    <div class="ib-meldung__inhalt"><p class="ib-meldung__titel">Vielen Dank für Ihre Nachricht</p><p>Wir melden uns innert zwei Arbeitstagen bei Ihnen.</p></div>
  </div>
  <div><button type="submit" class="ib-btn"><span>Nachricht senden</span><span class="ib-btn__icon">{icon("pfeil-rechts")}</span></button></div>
</form>''',
      notizen=f'''<h3>Formular</h3><p>Zum Testen: leer absenden (Fehler) und ausgefüllt absenden (Erfolgsmeldung). In WordPress z. B. mit Gravity Forms/Contact Form 7 – nur die Klassen übernehmen; <code>formular.js</code> zeigt die Bewegung.</p>
{tabelle([('Fokus', '2 px Rand gruen-dunkel', '200 ms', 'ease-out'),
          ('Häkchen / Radio', 'Häkchen zeichnet sich (stroke-dashoffset), Punkt skaliert 0 → 1', '300 ms', 'ease-out / back.out'),
          ('Absenden mit Fehler', 'Felder schütteln (x ±6 px), Fokus aufs erste Feld', '400 ms', 'power2.inOut'),
          ('Absenden ok', 'Meldung: y 16 → 0, einblenden', '600 ms', 'power3.out')])}''')

# ---------------------------------------------------------------- News-Karte
def news(titel, teaser, tag, img):
    return f'''  <article class="ib-news" data-ib-hover data-ib-item>
    <div class="ib-bild"><img src="{IMG}foto/{img}" alt="" loading="lazy"></div>
    <div class="ib-news__meta"><span class="ib-tag">{tag}</span><span class="ib-news__datum">[Datum]</span></div>
    <h3 class="ib-news__titel"><a href="#">{titel}</a></h3>
    <p class="ib-news__teaser">{teaser}</p>
    <span class="ib-news__link" aria-hidden="true">Weiterlesen <span data-ib-hover-pfeil>→</span></span>
  </article>'''

seite('komponenten/news-karte', 'News-Karte', 'Moleküle', '299:10374',
      css=['news-karte.css'], php=['news-karte.php'], extra_css=['../tag/tag.css'],
      markup='<div class="ib-raster ib-raster--3" data-ib-stagger>\n' + '\n'.join([
          news('Candle-Light-Dinner für Bewohnende und Angehörige', 'Das Restaurant ist an diesen Tagen ab 14.00 Uhr geschlossen.', 'Restaurant', 'alltag-im-haus.jpg'),
          news('Zauberhaft: Wintermärchen «Im Brüel»', 'Liebevoll dekoriert ist das ganze Haus.', 'Haus', 'kultur-begegnung.jpg'),
          news('Auf geht’s zum Geburtstagsausflug', 'Jeden Monat ein besonderes Erlebnis für die Geburtstagskinder.', 'Ausflug', 'warum.jpg')]) + '\n</div>',
      notizen=tabelle([('Scroll', 'Karten erscheinen nacheinander (Mobile: einzeln per Batch)', '900 ms, versetzt 100 ms', 'power3.out'),
                       ('Hover', 'Karte y −6, Bild scale 1.06, Pfeil x 6', '450 / 800 ms', 'power3.out / back.out(3)')]) + '<p>Ganze Karte klickbar über den Titel-Link (<code>::after</code>), Rückweg beim Verlassen 1.4× schneller.</p>')

# ---------------------------------------------------------------- Termin-Zeile
def termin(tag, mon, titel, meta, kat):
    return f'''  <li class="ib-termin" data-ib-item>
    <div class="ib-termin__datum" aria-hidden="true"><span class="ib-kennzahl ib-termin__tag">{tag}</span><span class="ib-label ib-termin__monat">{mon}</span></div>
    <div class="ib-termin__inhalt"><span class="ib-tag">{kat}</span><h3 class="ib-h4">{titel}</h3><p class="ib-termin__meta">{meta}</p></div>
    <a class="ib-btn ib-btn--sekundaer ib-btn--klein" href="#">Details</a>
  </li>'''

seite('komponenten/termin-zeile', 'Termin-Zeile', 'Moleküle', '299:10383',
      css=['termin-zeile.css'], php=['termin-zeile.php'], extra_css=['../tag/tag.css', '../button/button.css'],
      markup='<div style="background:var(--ib-creme-warm);padding:32px;border-radius:24px"><ul class="ib-termine" role="list" data-ib-stagger>\n' + '\n'.join([
          termin('[TT]', '[MON]', 'Candle-Light-Dinner für Bewohnende und Angehörige', '[Zeit] · Restaurant', 'Restaurant'),
          termin('[TT]', '[MON]', 'Geburtstagsausflug', '[Zeit] · [Treffpunkt]', 'Ausflug'),
          termin('[TT]', '[MON]', 'Gedenkfeier für die Bewohnenden', '[Zeit] · [Ort]', 'Gedenken')]) + '\n</ul></div>',
      notizen=tabelle([('Scroll', 'Zeilen erscheinen nacheinander', '900 ms, versetzt 100 ms', 'power3.out'), ('Hover', 'Datum-Box skaliert auf 1.05 (keine Rotation)', '450 ms', 'back.out')]) + '<p>Mobile: Button ausgeblendet, ganze Zeile verlinken.</p>')

# ---------------------------------------------------------------- Karte
seite('komponenten/karte', 'Cards', 'Organismen', '266:4112',
      css=['karte.css'], php=['karte.php'], extra_css=['../tag/tag.css', '../kontakt-pille/kontakt-pille.css'],
      markup=f'''<div class="ib-raster ib-raster--3" data-ib-stagger>
  <a class="ib-karte ib-karte--text" href="#" data-ib-hover data-ib-item>
    <h3 class="ib-karte__titel">Gespräch &amp; Beratung</h3>
    <p class="ib-karte__text">Wir nehmen uns Zeit für Ihre Fragen – vor dem Eintritt und während des ganzen Aufenthalts.</p>
    <span class="ib-karte__link">Gespräch vereinbaren <span data-ib-hover-pfeil>→</span></span>
  </a>
  <a class="ib-karte ib-karte--bild" href="#" data-ib-hover data-ib-item>
    <span class="ib-karte__foto"><img src="{IMG}foto/kultur-begegnung.jpg" alt="" loading="lazy" data-ib-hover-bild></span>
    <h3 class="ib-karte__titel">Soziale Interaktionen</h3>
    <p class="ib-karte__text">Singgruppe, Kochgruppe, Ausflüge zum Lamahof und monatliche Kulturanlässe.</p>
    <span class="ib-karte__link">Mehr erfahren <span data-ib-hover-pfeil>→</span></span>
  </a>
  <div class="ib-karte ib-karte--bild" data-ib-item>
    <span class="ib-karte__foto"><img src="{IMG}foto/therapie-aktivierung.jpg" alt="" loading="lazy"></span>
    <h3 class="ib-karte__titel">Tiergestützte Arbeit</h3>
    <p class="ib-karte__text">Ohne Link («Link anzeigen» = aus): keine Hover-Bewegung.</p>
  </div>
  <figure class="ib-karte ib-karte--zitat" data-ib-item>
    <blockquote>«[Zitat einer/eines Angehörigen – Platzhalter. Echte Stimmen mit Einverständnis einholen.]»</blockquote>
    <figcaption><strong>Vorname N.</strong><small>Angehörige</small></figcaption>
  </figure>
  <div class="ib-karte ib-karte--merkmal" data-ib-item>
    <h3 class="ib-karte__titel">Grosser Balkon</h3>
    <p>Die meisten Zimmer haben einen eigenen Balkon mit Blick ins Grüne.</p>
  </div>
  <div class="ib-karte ib-karte--kostenteil" data-ib-item>
    <span class="ib-tag">Teil 1</span>
    <h3 class="ib-karte__titel">Pension</h3>
    <p class="ib-karte__text">Zimmer, Mahlzeiten, Reinigung und Wäsche</p>
  </div>
</div>
<p class="demo-buehne__titel">Typ Person – E-Mail / Telefon / Erreichbarkeit optional</p>
<div class="ib-raster ib-raster--4" data-ib-stagger>
  <article class="ib-karte ib-karte--person" data-ib-item>
    <div class="ib-bild"><img src="{IMG}team/carolin-dabovic.jpg" alt="" loading="lazy"></div>
    <div class="ib-karte__text-gruppe"><h3 class="ib-karte__name">Carolin Dabovic</h3><p class="ib-karte__funktion">Human Resources</p></div>
    <div class="ib-karte__kontakt"><a class="ib-pille" href="mailto:personal@az-imbruel.ch">{icon("mail")}<span>E-Mail</span></a></div>
  </article>
  <article class="ib-karte ib-karte--person" data-ib-item>
    <div class="ib-bild"><img src="{IMG}team/martin-vecchi.jpg" alt="" loading="lazy"></div>
    <div class="ib-karte__text-gruppe"><h3 class="ib-karte__name">Martin Vecchi</h3><p class="ib-karte__funktion">[Funktion]</p><p class="ib-karte__zusatz">Erreichbar: Montag bis Freitag</p></div>
    <div class="ib-karte__kontakt"><a class="ib-pille" href="mailto:#">{icon("mail")}<span>E-Mail</span></a><a class="ib-pille" href="tel:+41617563344">{icon("telefon")}<span>061 756 33 44</span></a></div>
  </article>
  <article class="ib-karte ib-karte--person" data-ib-item>
    <div class="ib-bild"><img src="{IMG}team/jenny-palmer.jpg" alt="" loading="lazy"></div>
    <div class="ib-karte__text-gruppe"><h3 class="ib-karte__name">Jenny Palmer</h3><p class="ib-karte__funktion">[Funktion]</p></div>
  </article>
</div>''',
      notizen=f'''<h3>Cards</h3><p>Ein Bauteil (Figma «Karte»), sechs Typen: <code>--text</code>, <code>--zitat</code>, <code>--bild</code>, <code>--merkmal</code>, <code>--kostenteil</code>, <code>--person</code>.
Figma-Booleans («Link anzeigen», «Zusatz anzeigen», «E-Mail anzeigen», «Telefon anzeigen») = Teil im Markup weglassen. Karten mit Link sind <code>&lt;a&gt;</code> und bekommen <code>data-ib-hover</code>.</p>
{tabelle([('Scroll', 'Karten erscheinen nacheinander', '900 ms, versetzt 100 ms', 'power3.out'),
          ('Hover (nur mit Link)', 'Karte y −6, Foto scale 1.06, Pfeil x 6', '450 / 800 ms', 'power3.out / back.out(3)'),
          ('Hover Pille', 'Icon skaliert', '450 ms', 'back.out')])}''')

# ---------------------------------------------------------------- Header
seite('komponenten/header', 'Header', 'Organismen', '263:2897',
      css=['header.css'], php=['header.php'], js=['header.js'], extra_css=['../button/button.css'], buehne=False,
      markup=f'''<header class="ib-header" data-ib-header>
  <a class="ib-header__logo" href="#" aria-label="Alterszentrum Im Brüel – Startseite"><img src="{IMG}logo-dunkel.svg" alt=""></a>
  <nav class="ib-header__nav" aria-label="Hauptnavigation">
    <ul role="list">
      <li><a class="ib-nav__link" href="#" aria-current="page">Zuhause</a></li>
      <li><a class="ib-nav__link" href="#">Pflege</a></li>
      <li><a class="ib-nav__link" href="#">Eintritt</a></li>
      <li><a class="ib-nav__link" href="#">Karriere</a></li>
      <li><a class="ib-nav__link" href="#">Über uns</a></li>
      <li><a class="ib-nav__link ib-nav__link--spenden" href="#">Spenden</a></li>
    </ul>
    <button class="ib-schrift-btn" type="button" data-ib-schrift><small>A</small>A</button>
    <a class="ib-btn ib-btn--akzent ib-btn--klein" href="#">Kontakt</a>
  </nav>
  <div class="ib-header__aktionen ib-header__aktionen--mobil">
    <button class="ib-schrift-btn" type="button" data-ib-schrift><small>A</small>A</button>
    <a class="ib-btn ib-btn--akzent ib-btn--klein" href="#">Kontakt</a>
    <button class="ib-burger" type="button" data-ib-menue-toggle aria-controls="ib-menue" aria-expanded="false" aria-label="Menü öffnen"><span></span><span></span></button>
  </div>
  <nav class="ib-menue-mobil" id="ib-menue" aria-label="Hauptnavigation mobil">
    <ul role="list">
      <li data-ib-menue-item><a href="#">Zuhause</a></li><li data-ib-menue-item><a href="#">Pflege</a></li>
      <li data-ib-menue-item><a href="#">Eintritt</a></li><li data-ib-menue-item><a href="#">Karriere</a></li>
      <li data-ib-menue-item><a href="#">Über uns</a></li><li data-ib-menue-item><a href="#" style="color:var(--ib-koralle)">Spenden</a></li>
    </ul>
  </nav>
</header>
<p class="demo-hinweis">Fenster schmaler als 1024 px ziehen → mobiles Menü</p>''',
      notizen=f'''<h3>Header</h3>
{tabelle([('Laden', 'Header gleitet von oben ein (y −24 → 0)', '800 ms, +200 ms', 'power3.out'),
          ('Hover Menü', 'Unterstrich wächst von links (scaleX)', '300 ms', 'ease-out'),
          ('Menü öffnen (mobil)', 'Overlay y −12 → 0, Einträge gestaffelt y 16 → 0', '300 ms / 500 ms, versetzt 50 ms', 'power3.out'),
          ('Burger', 'Striche drehen zum ×', '300 ms', 'ease-out'),
          ('Schrift «A A»', 'html.ib-font-lg (112.5 %), gespeichert in localStorage', '–', '–')])}
<p>Esc schliesst das Menü, Fokus springt zurück auf den Burger.</p>''')

# ---------------------------------------------------------------- Footer
seite('komponenten/footer', 'Footer', 'Organismen', '265:3174',
      css=['footer.css'], php=['footer.php'], buehne=False,
      markup=f'''<footer class="ib-footer">
  <a class="ib-footer__logo" href="#" aria-label="Startseite" data-ib-reveal="fade"><img src="{IMG}logo-hell.svg" alt=""></a>
  <div class="ib-footer__inhalt">
    <p class="ib-lead" data-ib-reveal>Ein Zuhause seit Generationen.</p>
    <div class="ib-footer__spalten" data-ib-stagger>
      <div class="ib-footer__spalte" data-ib-item><h2 class="ib-overline">Adresse</h2><p>Alterszentrum «Im Brüel»<br>Pfeffingerstrasse 10<br>4147 Aesch</p></div>
      <div class="ib-footer__spalte" data-ib-item><h2 class="ib-overline">Sekretariat</h2><p>Mo–Mi 08.30–12.00, 14.00–16.30<br>Do 08.30–12.00<br>Fr 08.30–12.00, 14.00–16.00</p></div>
      <div class="ib-footer__spalte" data-ib-item><h2 class="ib-overline">Kontakt</h2><p><a href="tel:+41617563344">061 756 33 44</a><br><a href="mailto:sekretariat@az-imbruel.ch">sekretariat@az-imbruel.ch</a><br><a href="#">Facebook</a> · <a href="#">Instagram</a> · <a href="#">TikTok</a></p></div>
    </div>
  </div>
</footer>''',
      notizen=tabelle([('Scroll', 'Logo blendet ein, Lead y 48 → 0, Spalten gestaffelt', '1 s / 900 ms, versetzt 100 ms', 'power3.out'),
                       ('Hover Link', 'Unterstrich wächst von links', '300 ms', 'ease-out')]))
print('ok')
