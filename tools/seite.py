"""Erzeugt Demo-Seiten mit einheitlichem Kopf/Fuss.

Verwendung (aus einem anderen Skript):
    from seite import seite
    seite('komponenten/button', titel='Button', gruppe='Atome', figma='257:956',
          css=['button.css'], js=[], php=['button.php'], markup='...', notizen='...',
          extra_css=['../icon-button/icon-button.css'], buehne=True)
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GSAP = """<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/SplitText.min.js"></script>"""


def seite(ordner, titel, gruppe, figma, css, php, markup, notizen, js=None, extra_css=None,
          buehne=True, inline_js=''):
    js = js or []
    extra_css = extra_css or []
    tiefe = '../' * ordner.count('/') + '../'
    links = [f'{tiefe}shared/css/tokens.css', f'{tiefe}shared/css/base.css'] + extra_css + css + [f'{tiefe}shared/css/demo.css']
    link_html = '\n'.join(f'<link rel="stylesheet" href="{h}">' for h in links)
    js_html = '\n'.join(f'<script src="{s}"></script>' for s in js)
    body_attrs = (f'data-demo-titel="{titel}" data-demo-gruppe="{gruppe}" data-figma="{figma}" data-tiefe="{tiefe}" '
                  f'data-css="{" ".join(extra_css + css)}" data-js="{" ".join(js)}" data-php="{" ".join(php)}"')
    inner = markup.strip('\n')
    if buehne:
        inner = f'<main class="demo-buehne">\n<!-- demo:start -->\n{inner}\n<!-- demo:end -->\n</main>'
    else:
        inner = f'<main>\n<!-- demo:start -->\n{inner}\n<!-- demo:end -->\n</main>'
    html = f"""<!doctype html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel} – Im Brüel Motion</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@400;700&display=swap">
{link_html}
<script src="{tiefe}shared/js/demo.js"></script>
</head>
<body {body_attrs}>
{inner}

<template data-demo-notizen>
{notizen.strip()}
</template>

{GSAP}
<script src="{tiefe}shared/js/ib-motion.js"></script>
{js_html}
{inline_js}
</body>
</html>
"""
    path = os.path.join(ROOT, ordner, 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(html)
    return path
