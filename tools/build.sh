#!/usr/bin/env bash
# Baut dist/ – zwei Dateien für das WordPress-Theme:
#   dist/ib-motion.css  = tokens + base + alle Komponenten + alle Sektionen
#   dist/ib-motion.js   = ib-motion.js + komponenten-/sektions-JS
# Danach die Demo-Seiten neu erzeugen. Aufruf: bash tools/build.sh
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist

{
  echo "/* Im Brüel Motion – gebündelt $(date +%Y-%m-%d). Quelle: shared/, komponenten/, sektionen/ */"
  cat shared/css/tokens.css shared/css/base.css
  for f in komponenten/*/*.css sektionen/*/*.css; do [ -f "$f" ] && { echo; echo "/* ---- $f ---- */"; cat "$f"; }; done
} > dist/ib-motion.css

{
  echo "/* Im Brüel Motion – gebündelt $(date +%Y-%m-%d). Benötigt gsap, ScrollTrigger, SplitText 3.13 */"
  cat shared/js/ib-motion.js
  for f in komponenten/*/*.js sektionen/*/*.js; do [ -f "$f" ] && { echo; echo "/* ---- $f ---- */"; cat "$f"; }; done
} > dist/ib-motion.js

cp shared/img/icons.svg dist/icons.svg
echo "dist/: $(wc -c < dist/ib-motion.css) B CSS, $(wc -c < dist/ib-motion.js) B JS"
