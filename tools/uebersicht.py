"""Erzeugt index.html (Übersicht) und grundlagen/index.html (Tokens).
Liest die Sektionsliste aus tools/sektionen_*.json. Aufruf: python3 tools/uebersicht.py
"""
import glob, json, os
from seite import seite, ROOT

KOMPONENTEN = [
    ('Atome', [
        ('button', 'Button', 'Primär, Sekundär, Ghost, Akzent · Gross/Klein', 'Pfeil rückt, Press-Scale'),
        ('icon-button', 'Icon-Button', 'S/M/L · Primär, Hell, Dezent, Transparent', 'Icon rückt in Pfeilrichtung'),
        ('tabs', 'Tabs', 'Weisse Leiste, aktive Creme-Pille', 'Indikator gleitet, Panels wechseln gestaffelt'),
        ('kontakt-pille', 'Kontakt-Pille', 'E-Mail / Telefon · Hell/Weiss', 'Icon wippt'),
        ('aufzaehlung', 'Aufzählung', 'Punkt gruen-hell + Body', 'Punkte gestaffelt'),
    ]),
    ('Moleküle', [
        ('akkordeon', 'Akkordeon', 'Zu / Offen, eine Frage offen', 'Höhe auf auto, Icon dreht'),
        ('listenzeile', 'Listenzeile', 'Download, Link, Preis', 'Zeilen gestaffelt, Pfeil rückt'),
        ('tabelle', 'Tabelle', 'Preistabelle mit Kopf- und Fusszeile', 'Zeilen gestaffelt'),
        ('kennzahlen', 'Kennzahlen-Box', 'Breit / Kompakt', 'Zahlen zählen hoch'),
        ('sektionskopf', 'Sektionskopf', 'Sektion / Seitentitel · zentriert/links', 'Titelzeilen aus der Maske'),
        ('formular', 'Formular', 'Feld, Auswahl, Textfeld, Checkbox, Radio, Meldung', 'Häkchen zeichnet sich, Fehler schüttelt'),
        ('news-karte', 'News-Karte', 'Bild, Meta, Titel, Teaser', 'Anheben, Bild-Zoom, Pfeil'),
        ('termin-zeile', 'Termin-Zeile', 'Datum-Box, Inhalt, Button', 'Datum kippt beim Hover'),
    ]),
    ('Organismen', [
        ('karte', 'Cards', 'Text, Zitat, Bild, Merkmal, Kostenteil, Person', 'Anheben, Bild-Zoom, Pfeil'),
        ('header', 'Header', 'Desktop-Menü, mobiles Menü, Schriftgrösse', 'Einblenden, Menü gestaffelt'),
        ('footer', 'Footer', 'Logo, Lead, drei Spalten', 'Spalten gestaffelt'),
    ]),
]


def sektionen():
    p = os.path.join(ROOT, 'tools', 'sektionen.json')
    out = json.load(open(p)) if os.path.exists(p) else []
    return [x for x in out if os.path.exists(os.path.join(ROOT, 'sektionen', x['slug'], 'index.html'))]


def kachel(href, titel, text, bewegung=''):
    return f'''      <a class="ux-kachel" href="{href}" data-ib-hover data-ib-item>
        <span class="ux-kachel__titel">{titel}</span>
        <span class="ux-kachel__text">{text}</span>
        <span class="ux-kachel__pfeil" data-ib-hover-pfeil aria-hidden="true">→</span>
      </a>'''


def index():
    gruppen = ''
    for name, items in KOMPONENTEN:
        tiles = '\n'.join(kachel(f'komponenten/{s}/index.html', t, d, b) for s, t, d, b in items)
        gruppen += f'''    <section class="ux-gruppe">
      <h3 class="ib-overline ux-gruppe__titel">{name}</h3>
      <div class="ux-raster" data-ib-stagger>
{tiles}
      </div>
    </section>
'''
    sek = sektionen()
    sek_tiles = '\n'.join(kachel(f'sektionen/{s["slug"]}/index.html', s['titel'], s.get('beschreibung', '')) for s in sek)
    anzahl = sum(len(i) for _, i in KOMPONENTEN)
    html = f'''<!doctype html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Im Brüel Motion – GSAP-Komponenten-Library</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@400;700&display=swap">
<script>document.documentElement.classList.add('ib-js');if(new URLSearchParams(location.search).get('reduced')==='1')document.documentElement.classList.add('ib-reduced')</script>
<link rel="stylesheet" href="shared/css/tokens.css">
<link rel="stylesheet" href="shared/css/base.css">
<link rel="stylesheet" href="komponenten/tag/tag.css">
<style>
  .ux-kopf {{ display:flex; flex-direction:column; gap:var(--ib-raum-gruppe); }}
  .ux-kopf .ib-lead {{ max-width: var(--ib-text-max); }}
  .ux-fakten {{ display:flex; flex-wrap:wrap; gap:var(--ib-abstand-xs); }}
  .ux-schritte {{ display:grid; gap:var(--ib-raum-raster-gap); counter-reset:s; }}
  @media (min-width:1024px) {{ .ux-schritte {{ grid-template-columns:repeat(3,1fr); }} }}
  .ux-schritt {{ background:var(--ib-weiss); border-radius:var(--ib-radius-m); padding:var(--ib-raum-karte-innen); display:flex; flex-direction:column; gap:var(--ib-abstand-xs); }}
  .ux-schritt::before {{ counter-increment:s; content:counter(s); width:36px; height:36px; border-radius:50%; display:grid; place-items:center; background:var(--ib-gruen-hell); font-weight:700; margin-bottom:var(--ib-abstand-xs); }}
  .ux-schritt code, .ux-code {{ font: 13px/1.5 ui-monospace, SFMono-Regular, Menlo, monospace; background:var(--ib-gruen-dunkel-12); border-radius:6px; padding:2px 6px; }}
  .ux-gruppe {{ display:flex; flex-direction:column; gap:var(--ib-abstand-m); }}
  .ux-gruppe__titel {{ color:var(--ib-gruen-dunkel-75); }}
  .ux-raster {{ display:grid; gap:var(--ib-abstand-m); grid-template-columns:repeat(auto-fill,minmax(260px,1fr)); }}
  .ux-kachel {{ position:relative; display:flex; flex-direction:column; gap:var(--ib-abstand-2xs); min-height:150px; padding:var(--ib-abstand-l) var(--ib-abstand-l) var(--ib-abstand-3xl);
               border-radius:var(--ib-radius-m); background:var(--ib-weiss); text-decoration:none; border:1px solid var(--ib-gruen-dunkel-12); }}
  [data-flaeche="creme-warm"] .ux-kachel {{ background:var(--ib-creme); }}
  .ux-kachel__titel {{ font-size:var(--ib-h4); line-height:var(--ib-h4-lh); font-weight:700; }}
  .ux-kachel__text {{ font-size:var(--ib-klein); line-height:var(--ib-klein-lh); color:var(--ib-gruen-dunkel-75); }}
  .ux-kachel__pfeil {{ position:absolute; right:var(--ib-abstand-l); bottom:var(--ib-abstand-l); display:inline-block; }}
  .ux-teaser {{ position:relative; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:var(--ib-raum-gruppe);
               padding:var(--ib-raum-karte-innen); padding-right:calc(var(--ib-raum-karte-innen) + 32px); border-radius:var(--ib-radius-l); background:var(--ib-weiss); text-decoration:none; }}
  .ux-teaser__text {{ display:flex; flex-direction:column; gap:var(--ib-abstand-xs); max-width:620px; }}
  .ux-teaser__farben {{ display:flex; }}
  .ux-teaser__farben i {{ width:56px; height:56px; border-radius:50%; margin-left:-12px; border:3px solid var(--ib-weiss); }}
  .ux-teaser__pfeil {{ position:absolute; right:var(--ib-raum-karte-innen); bottom:var(--ib-raum-karte-innen); font-size:var(--ib-h4); }}
  .ux-fuss {{ font-size:var(--ib-klein); color:var(--ib-gruen-dunkel-75); }}
</style>
</head>
<body>
<main>
  <section class="ib-sektion">
    <header class="ux-kopf" data-ib-stagger>
      <img src="shared/img/logo-dunkel.svg" alt="Alterszentrum Im Brüel" width="140" data-ib-item>
      <h1 class="ib-display" data-ib-split="sofort">Im Brüel Motion</h1>
      <p class="ib-lead" data-ib-item>Alle Komponenten und Sektionen aus dem Figma-Design-System – 1:1 als HTML/CSS umgesetzt, mit den GSAP-Animationen aus dem Prototyp. Jede Seite zeigt die Bewegung live; «&lt;/&gt; Code» öffnet Markup, CSS, JavaScript und das WordPress-Template. Einrichtung im Theme: siehe README im Repo.</p>
      <div class="ux-fakten" data-ib-item>
        <span class="ib-tag">GSAP 3.13 + ScrollTrigger + SplitText</span>
        <span class="ib-tag">{anzahl} Komponenten</span>
        <span class="ib-tag">{len(sek)} Sektionen</span>
        <span class="ib-tag">WordPress-Template-Parts</span>
      </div>
    </header>
  </section>

  <section class="ib-sektion" data-flaeche="creme-warm">
    <a class="ux-teaser" href="grundlagen/index.html" data-ib-hover data-ib-reveal>
      <span class="ux-teaser__text">
        <span class="ib-overline">Grundlagen</span>
        <span class="ib-h3">Farben, Schrift, Abstände und Bewegung</span>
        <span class="ib-body ib-gedaempft">Alle Tokens aus den Figma-Variablen – die Basis für jede Komponente.</span>
      </span>
      <span class="ux-teaser__farben" aria-hidden="true"><i style="background:var(--ib-gruen-dunkel)"></i><i style="background:var(--ib-gruen-hell)"></i><i style="background:var(--ib-koralle)"></i><i style="background:var(--ib-orange)"></i><i style="background:var(--ib-creme)"></i></span>
      <span class="ux-teaser__pfeil" data-ib-hover-pfeil aria-hidden="true">→</span>
    </a>
  </section>

  <section class="ib-sektion">
    <div class="ib-stack ib-stack--block">
      <h2 class="ib-h2" data-ib-split>Komponenten</h2>
{gruppen}    </div>
  </section>

  <section class="ib-sektion" data-flaeche="creme-warm">
    <div class="ib-stack ib-stack--block">
      <h2 class="ib-h2" data-ib-split>Sektionen</h2>
      <p class="ib-body" data-ib-reveal style="max-width:var(--ib-text-max)">Ganze Seitenbausteine wie in Figma («✏️ Design» → Pages). Hintergrund pro Sektion umschaltbar: <code class="ux-code">data-flaeche="creme"</code> oder <code class="ux-code">"creme-warm"</code> (= Figma-Variable <em>sektion/hintergrund</em>).</p>
      <div class="ux-raster" data-ib-stagger>
{sek_tiles}
      </div>
    </div>
  </section>

  <section class="ib-sektion">
    <p class="ux-fuss">Vorlage für die Umsetzung der Website Alterszentrum «Im Brüel», Aesch. Inhalte mit [Platzhalter] sind noch zu ergänzen.</p>
  </section>
</main>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/SplitText.min.js"></script>
<script src="shared/js/ib-motion.js"></script>
</body>
</html>
'''
    open(os.path.join(ROOT, 'index.html'), 'w').write(html)
    return len(sek)


def grundlagen():
    farben = [('gruen-dunkel', '#1A5048', 'Text, dunkle Flächen'), ('gruen-hell', '#50D68D', 'Primär-Button, Akzente auf Dunkel'),
              ('creme', '#FEF8F6', 'Seite, Sektion Standard'), ('creme-warm', '#FEF0EB', 'Sektion abgesetzt'),
              ('weiss', '#FFFFFF', 'Karten, Felder'), ('koralle', '#F57751', 'Akzent-Button, Fehler, Spenden'),
              ('orange', '#FDB557', 'Tag Highlight'), ('grau', '#DCDFDC', 'nur Bild-Platzhalter')]
    sw = '\n'.join(f'<div class="gl-farbe" data-ib-item><span style="background:var(--ib-{n})"></span><strong>{n}</strong><small>{h} · {u}</small></div>' for n, h, u in farben)
    typo = [('ib-display', 'Display'), ('ib-h2', 'H2'), ('ib-h3', 'H3'), ('ib-h4', 'H4'), ('ib-lead', 'Lead'), ('ib-body', 'Body'),
            ('ib-klein', 'Klein'), ('ib-label', 'Label'), ('ib-overline', 'Overline'), ('ib-kennzahl', 'Kennzahl 160')]
    ty = '\n'.join(f'<div class="gl-typo" data-ib-item><small>.{c}</small><span class="{c}">{t} – Ein Zuhause seit Generationen</span></div>' for c, t in typo)
    motion = [('--ib-dur-press', '100 ms', 'Gedrückt'), ('--ib-dur-hover', '200 ms', 'Hover (Pfeil, Icon)'), ('--ib-dur-ui', '300 ms', 'Zustandswechsel'),
              ('--ib-dur-move', '450 ms', 'Bewegung (Akkordeon, Tabs, Karten-Hover)'), ('IB.dur.reveal', '900 ms', 'Scroll-Einblenden, gestaffelt 100 ms'),
              ('IB.dur.hero', '1.1 s', 'Titelzeilen aus der Maske, gestaffelt 120 ms'), ('--ib-ease-out', 'power3.out', 'Standard für alles, was erscheint'),
              ('--ib-ease-back', 'back.out', 'Icons, Datum, Radio-Punkt'), ('Reveal-Distanz', '48 px / 28 px', 'Desktop / Mobile, Start bei 88 % Viewport')]
    mo = ''.join(f'<tr><td><code>{a}</code></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in motion)
    seite('grundlagen', 'Grundlagen', 'Tokens', '242:828', css=[], php=[], buehne=True,
          markup=f'''<style>
  .gl-farben {{ display:grid; gap:16px; grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); }}
  .gl-farbe {{ display:flex; flex-direction:column; gap:4px; }}
  .gl-farbe span {{ height:88px; border-radius:var(--ib-radius-m); border:1px solid var(--ib-gruen-dunkel-12); }}
  .gl-farbe small, .gl-typo small {{ color:var(--ib-gruen-dunkel-75); font-size:13px; }}
  .gl-typo {{ display:flex; flex-direction:column; gap:4px; padding-bottom:16px; border-bottom:1px solid var(--ib-gruen-dunkel-12); }}
  .gl-tabelle {{ border-collapse:collapse; width:100%; max-width:900px; }}
  .gl-tabelle td, .gl-tabelle th {{ text-align:left; padding:10px 12px; border-bottom:1px solid var(--ib-gruen-dunkel-12); vertical-align:top; }}
</style>
<h1 class="ib-h2" data-ib-split="sofort">Grundlagen</h1>
<p class="ib-body" style="max-width:var(--ib-text-max)">Alle Werte stammen aus den Figma-Variablen und liegen in <code>shared/css/tokens.css</code>. Schrift- und Abstandsgrössen wechseln automatisch bei 1024 px (Desktop) und 1920 px (Wide) – Fenster ziehen zum Testen.</p>
<p class="demo-buehne__titel">Farben</p>
<div class="gl-farben" data-ib-stagger>
{sw}
</div>
<p class="demo-buehne__titel">Textstile</p>
<div class="ib-stack ib-stack--element" data-ib-stagger>
{ty}
</div>
<p class="demo-buehne__titel">Bewegung</p>
<table class="gl-tabelle" data-ib-reveal><tr><th>Token</th><th>Wert</th><th>Einsatz</th></tr>{mo}</table>''',
          notizen='<h3>Grundlagen</h3><p>Tokens als CSS-Variablen. Schrift: Calluna Sans (Adobe Fonts) – im Theme das Kit einbinden, sonst Fallback Alegreya Sans.</p>')
    # css-Pfade der Grundlagen-Seite: data-css leeren → zeigt tokens.css stattdessen
    p = os.path.join(ROOT, 'grundlagen', 'index.html')
    s = open(p).read().replace('data-css=""', 'data-css="../shared/css/tokens.css ../shared/css/base.css"').replace('data-js=""', 'data-js="../shared/js/ib-motion.js"')
    open(p, 'w').write(s)


if __name__ == '__main__':
    grundlagen()
    print('Sektionen in Übersicht:', index())
