# Brief: Sektions-Demos für «Im Brüel Motion»

Repo-Wurzel: dieser Ordner (im-bruel-motion/). Lies zuerst:
- shared/css/tokens.css, shared/css/base.css  (Tokens, .ib-sektion, Textklassen .ib-display/.ib-h2/…/.ib-overline, .ib-raster, .ib-bild)
- shared/js/ib-motion.js  (Kopfkommentar = alle data-Attribute für Bewegung)
- tools/seite.py und tools/komponenten.py (Generator + Beispiele, wie Demo-Seiten gebaut werden)
- komponenten/*/*.css und *.php (wiederverwenden! Button, Icon-Button, Tag, Tabs, Kontakt-Pille, Akkordeon, Listenzeile, Kennzahlen, Sektionskopf, Karte, News-Karte, Termin-Zeile, Aufzählung)

## Ziel
Jede Figma-Sektion 1:1 als HTML/CSS nachbauen (Desktop ≥1024 px und Mobile <1024 px; Wide ≥1920 px kommt über die Tokens automatisch)
und die Animationen aus dem Prototyp über die data-Attribute von ib-motion.js anwenden. Es ist eine Vorlage für einen WordPress-Entwickler.

## Pro Sektion anlegen: sektionen/<slug>/
- `<slug>.css`  – nur sektionsspezifische Regeln, Klassenpräfix `.ib-s-<kurz>`; Kopfkommentar mit Figma-Name + Node-IDs (Desktop/Mobile/Wide), Aufbau und Bewegung.
- `<slug>.php`  – WordPress-Template-Part mit `$args` (wp_parse_args, Defaults, esc_html/esc_url/wp_kses_post), nutzt Komponenten per
                  `get_template_part( 'template-parts/komponenten/<name>', null, [...] )`, Icons per `ib_icon( 'pfeil-rechts' )`. Bilder als Attachment-ID → wp_get_attachment_image.
- `<slug>.js`   – NUR wenn die Bewegung nicht über die vorhandenen data-Attribute geht (z. B. Hero-Intro-Timeline, Zeitstrahl-Linie, Scrollspy). IIFE, prüft `window.gsap` und `IB.reduced()`, nutzt `gsap.matchMedia()`.
- `index.html`  – NICHT von Hand: in deinem Generator-Skript `tools/sektionen_<gruppe>.py` mit `seite('sektionen/<slug>', titel, 'Sektionen', figma='<Desktop-ID>', css=['<slug>.css'], php=['<slug>.php'], js=[...], extra_css=['../../komponenten/button/button.css', …], buehne=False, markup=..., notizen=...)` erzeugen. Skript ausführen (`cd tools && python3 sektionen_<gruppe>.py`).
  - Markup: `<section class="ib-sektion ib-s-<kurz>" data-flaeche="creme|creme-warm">` … (Hintergrund = Figma-Variable sektion/hintergrund; Standard so wählen wie in Figma). Davor/danach darf ein `<div class="demo-platzhalter">↓ Scrollen</div>` stehen, damit Scroll-Animationen sichtbar werden.
  - Bildpfade relativ: `../../shared/img/foto/<datei>` bzw. `../../shared/img/team/<datei>.jpg`; Icons: `<svg class="ib-icon" aria-hidden="true"><use href="../../shared/img/icons.svg#pfeil-rechts"/></svg>` (Symbole: pfeil-rechts, pfeil-links, pfeil-runter, plus, minus, mail, telefon, haken, play).
  - Notizen: `<h3>`, kurzer Text (Varianten/Props), dann eine Tabelle Auslöser | Was passiert | Dauer | Easing (siehe `tabelle()` in komponenten.py – kopiere die Funktion).
- Zusätzlich `tools/sektionen_<gruppe>.json`: Liste `[{"slug":"…","titel":"…","beschreibung":"ein Satz","bewegung":"Stichworte"}]` (für die Übersichtsseite).

## Figma (nur lesen!)
- fileKey `eZlulmSxLy6lTjGC39qKQD`, sessionId `6bd10f64-88e7-4db6-89ee-34680720cef5` (bei jedem Figma-Aufruf mitgeben).
- Vorher den Skill `figma:figma-design-to-code` laden. Pro Sektion `get_design_context` (Desktop + Mobile, mit Screenshot) – Masse, Abstände, Textstile, Reihenfolge, Texte übernehmen.
- KEIN use_figma, keine Änderungen an der Figma-Datei, keine Asset-Downloads. Bilder: passende vorhandene Dateien aus shared/img/foto/ bzw. shared/img/team/ nehmen (`ls` ansehen).
- Werte immer über Tokens (var(--ib-…)), keine Hex-Werte, keine Schatten, keine Farbwechsel beim Hover (nur Bewegung).
- Texte aus Figma übernehmen; erfundene Fakten/Zahlen nicht ergänzen – wo nötig `[Platzhalter]`.

## Bewegung (aus Prototyp E) – passend zuordnen
- Titel: `data-ib-split` (Zeilen aus Maske; Seiten-/Hero-Titel `data-ib-split="sofort"`). Kopfgruppen: `data-ib-stagger` + `data-ib-item`.
- Einzelblöcke: `data-ib-reveal` ("" = von unten, "scale", "fade", "links", "rechts"). Bild/Text-Paare: Bild "links"/"rechts" je nach Seite.
- Bilder in `.ib-bild` mit `<img data-ib-parallax>` (Parallax im Rahmen). Hero-Bild: Intro scale 1.18 → 1 über 2.2 s, power3.out (eigene JS-Timeline), dann Parallax + Inhalt blendet beim Wegscrollen aus.
- Längere Fliesstexte/Zitate: `data-ib-woerter` (Wörter hellen beim Scrollen auf).
- Bildreihen: `data-ib-faecher` (Fächer von der Mitte).
- Raster/Listen: `data-ib-stagger` + `data-ib-item`; verlinkte Karten `data-ib-hover` (+ `data-ib-hover-pfeil`, `data-ib-hover-bild`).
- Tabs: Tabs-Komponente (`data-ib-tabs`, Panel-Elemente `data-ib-item`). Akkordeon: `data-ib-akkordeon`. Slider: `data-ib-slider` mit `data-slider-viewport/prev/next/dots` (CSS für scroll-snap in die Sektion).
- Zahlen: `data-ib-zahl`. Prüfe in jeder Datei, dass `prefers-reduced-motion` / `?reduced=1` alles sichtbar lässt (ib-motion erledigt das für die Attribute; eigenes JS muss es selbst prüfen).

## Nicht tun
- Keine Dateien ausserhalb deiner Sektionsordner + deines tools/sektionen_<gruppe>.* ändern (shared/ und komponenten/ sind tabu – fehlt dort etwas, in deiner Sektions-CSS lösen und im Abschlussbericht erwähnen).
- Keinen Browser/Server starten, kein git.

## Abschlussbericht (kurz)
Pro Sektion: Slug, was 1:1 übernommen wurde, Abweichungen/offene Punkte. Liste der angelegten Dateien.
