# Im Brüel Motion

GSAP-Animations-Library für die neue Website des Alterszentrums «Im Brüel», Aesch.
Alle Komponenten und Sektionen aus dem Figma-Design-System (DS v1.4) sind 1:1 als HTML/CSS umgesetzt und mit den Bewegungen aus Prototyp E versehen.
Gedacht als **Vorlage für die WordPress-Umsetzung**: Jede Demo zeigt die Bewegung live und öffnet per «&lt;/&gt; Code» das Markup, CSS, JavaScript und den PHP-Template-Part.

**Live-Demo:** https://ramonmohler.github.io/im-bruel-motion/

## Aufbau

```
shared/
  css/tokens.css      Figma-Variablen als CSS-Variablen (Farben, Schrift, Abstände, Radien, Layout, Bewegung)
  css/base.css        Reset, Textstile (.ib-display … .ib-kennzahl), .ib-sektion, Raster, Bildrahmen
  js/ib-motion.js     Motion-Kern: alle data-ib-*-Attribute (siehe unten)
  img/icons.svg       Icons aus Figma als SVG-Sprite (currentColor)
komponenten/<name>/   index.html (Demo) · <name>.css · <name>.php · ggf. <name>.js
sektionen/<name>/     dito, ganze Seitenbausteine (ähnliche Figma-Sektionen als Varianten auf einer Seite)
grundlagen/           Token-Übersicht
dist/                 gebündelt fürs Theme: ib-motion.css, ib-motion.js, icons.svg  (bash tools/build.sh)
wordpress/            functions-ib-motion.php (Enqueue, ib_icon()), beispiel-seite.php (ACF Flexible Content)
tools/                Generatoren für die Demo-Seiten (python3), build.sh
```

## In WordPress einsetzen

1. `bash tools/build.sh` → `dist/` aktuell.
2. Ins Theme kopieren:
   - `dist/*` → `assets/ib-motion/`
   - `shared/img/logo-*.svg` → `assets/img/`
   - `komponenten/*/*.php` → `template-parts/komponenten/`
   - `sektionen/*/*.php` → `template-parts/sektionen/`
3. `wordpress/functions-ib-motion.php` nach `inc/` kopieren und in `functions.php` laden. Adobe-Fonts-Kit-ID für **Calluna Sans** eintragen (sonst Fallback Alegreya Sans).
4. Bausteine verwenden:
   ```php
   get_template_part( 'template-parts/komponenten/button', null, [ 'label' => 'Gespräch vereinbaren', 'url' => '/kontakt/' ] );
   get_template_part( 'template-parts/sektionen/bild-text-rechts', null, [ /* siehe Kopfkommentar der Datei */ ] );
   ```
   Für Redaktionsseiten empfiehlt sich ACF Flexible Content mit Layout-Name = Sektions-Slug (siehe `wordpress/beispiel-seite.php`).

GSAP 3.13 ist inklusive aller Plugins (ScrollTrigger, SplitText) kostenlos. Aus Datenschutzgründen kann GSAP statt vom CDN auch lokal ausgeliefert werden.

## Bewegung per Attribut

| Attribut | Wirkung | Werte |
|---|---|---|
| `data-ib-reveal` | Element blendet beim Scrollen ein | `""` (von unten), `scale`, `fade`, `links`, `rechts` |
| `data-ib-stagger` + `data-ib-item` | Gruppe erscheint nacheinander (Mobile: ScrollTrigger.batch) | – |
| `data-ib-split` | Titelzeilen gleiten aus einer Maske | `""` beim Scrollen, `sofort` beim Laden |
| `data-ib-woerter` | Text hellt Wort für Wort auf (scrub) | – |
| `data-ib-parallax` | Bild bewegt sich im Rahmen (`.ib-bild`) | – |
| `data-ib-faecher` | Bildreihe fächert von der Mitte auf | – |
| `data-ib-hover` | Karte hebt sich, Bild zoomt (`data-ib-hover-bild`), Pfeil rückt (`data-ib-hover-pfeil`) | nur Zeigegeräte |
| `data-ib-zahl` | Zahl zählt hoch | `data-von`, `data-praefix`, `data-suffix` |
| `data-ib-akkordeon` | Akkordeon, eine Frage offen | `mehrere` |
| `data-ib-tabs` | Tabs mit gleitendem Indikator und Panel-Wechsel | – |
| `data-ib-slider` | Scroll-Snap-Slider | `data-slider-viewport/prev/next/dots` |
| `data-ib-schrift` | Schrift vergrössern (112.5 %, gespeichert) | – |
| `data-ib-menue-toggle` | mobiles Menü | `aria-controls` |

Nach dynamischem Nachladen (AJAX, Filter): `IB.init(container)` und `ScrollTrigger.refresh()`.

## Grundsätze

- Animiert werden nur `transform` und `opacity` (Ausnahme: Akkordeon-Höhe).
- Hover/Gedrückt = kurze CSS-Transitions (100–200 ms), Abläufe = GSAP (450–1100 ms, `power3.out`).
- **Keine Schatten, keine Farbwechsel** als Zustand – nur Bewegung (Figma DS v1.4): Button-Pille wird 4 px länger und der Pfeil-Kreis rückt mit, Icons skalieren (keine Rotation), Gedrückt `scale(.97)`, Fokus 2-px-Ring, Deaktiviert 40 %.
- `prefers-reduced-motion`: Wer im Betriebssystem «Bewegung reduzieren» eingestellt hat (z. B. bei Schwindel oder Migräne), sieht alles sofort, ohne Parallax/Scrub – Barrierefreiheit nach WCAG 2.3.3. Testbar mit `?reduced=1`.
- Gegen Aufblitzen setzt das Theme `<html class="ib-js">` im `<head>` (siehe `functions-ib-motion.php`); animierte Elemente bleiben dann unsichtbar, bis GSAP sie einblendet.
- Karten-Hover animiert CSS-Variablen (`--ib-hy`, `--ib-hs`, `--ib-hx`) statt `transform` – dadurch kollidiert er nie mit Scroll-Reveal oder Parallax.
- Ohne GSAP bleibt alles bedienbar (Akkordeon, Tabs, Slider, Menü funktionieren nativ).
- Breakpoints wie in Figma: Mobile < 1024 px, Desktop ≥ 1024 px, Wide ≥ 1920 px.
- Sektionshintergrund pro Sektion: `data-flaeche="creme"` (Standard) oder `"creme-warm"` – entspricht der Figma-Variable `sektion/hintergrund`.

## Demo-Seiten neu erzeugen

```bash
cd tools
python3 komponenten.py && for f in sektionen_?.py; do python3 "$f"; done && python3 kombi.py && python3 uebersicht.py
```

Inhalte mit `[Platzhalter]` sind bewusst offen (Daten, Zitate, Funktionen) und vor dem Livegang zu ergänzen.
