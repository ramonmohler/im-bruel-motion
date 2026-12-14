/**
 * Demo-Infrastruktur (nicht fürs Projekt nötig).
 * - «Nochmals»: Seite neu abspielen
 * - «Reduzierte Bewegung»: ?reduced=1 → html.ib-reduced
 * - «Code»: zeigt Markup (zwischen <!-- demo:start --> und <!-- demo:end -->),
 *   CSS, JS und PHP der Komponente – gelesen aus den echten Dateien.
 * Dateien pro Demo am <body>: data-css="a.css b.css" data-js="x.js" data-php="x.php"
 */
(function () {
  'use strict';
  var params = new URLSearchParams(location.search);
  if (params.get('reduced') === '1') document.documentElement.classList.add('ib-reduced');
  try { if (localStorage.getItem('ib-font') === 'lg') document.documentElement.classList.add('ib-font-lg'); } catch (e) {}

  var PRISM = 'https://cdn.jsdelivr.net/npm/prismjs@1.29.0/';

  function el(tag, attrs, html) {
    var n = document.createElement(tag);
    for (var k in attrs || {}) n.setAttribute(k, attrs[k]);
    if (html != null) n.innerHTML = html;
    return n;
  }
  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function dedent(s) {
    var lines = s.replace(/^\s*\n/, '').replace(/\s+$/, '').split('\n');
    var min = Math.min.apply(null, lines.filter(function (l) { return l.trim(); }).map(function (l) { return l.match(/^ */)[0].length; }));
    return lines.map(function (l) { return l.slice(min); }).join('\n');
  }
  function loadScript(src) { return new Promise(function (res) { var s = el('script', { src: src }); s.onload = res; s.onerror = res; document.head.appendChild(s); }); }

  function boot() {
    var body = document.body;
    var title = body.getAttribute('data-demo-titel') || document.title;
    var gruppe = body.getAttribute('data-demo-gruppe') || '';
    var figma = body.getAttribute('data-figma') || '';
    var tiefe = body.getAttribute('data-tiefe') || '../../';
    var reduced = document.documentElement.classList.contains('ib-reduced');

    var bar = el('div', { class: 'demo-leiste', role: 'region', 'aria-label': 'Demo-Steuerung' });
    bar.innerHTML =
      '<div class="demo-leiste__titel"><a href="' + tiefe + 'index.html" class="demo-leiste__zurueck" aria-label="Zur Übersicht">←</a>' +
      '<span><small>' + gruppe + '</small>' + title + '</span></div>' +
      '<div class="demo-leiste__aktionen">' +
      '<button type="button" data-demo-nochmals>Nochmals</button>' +
      '<label class="demo-schalter"><input type="checkbox" data-demo-reduced ' + (reduced ? 'checked' : '') + '> Reduzierte Bewegung</label>' +
      '<button type="button" class="is-primaer" data-demo-code aria-expanded="false">&lt;/&gt; Code</button></div>';
    body.appendChild(bar);

    bar.querySelector('[data-demo-nochmals]').addEventListener('click', function () { scrollTo(0, 0); location.reload(); });
    bar.querySelector('[data-demo-reduced]').addEventListener('change', function (e) {
      if (e.target.checked) params.set('reduced', '1'); else params.delete('reduced');
      location.search = params.toString();
    });

    var panel = el('aside', { class: 'demo-code', 'aria-label': 'Code und Notizen', hidden: '' });
    body.appendChild(panel);
    var codeBtn = bar.querySelector('[data-demo-code]');
    var geladen = false;
    codeBtn.addEventListener('click', function () {
      var open = panel.hasAttribute('hidden');
      panel.toggleAttribute('hidden', !open);
      codeBtn.setAttribute('aria-expanded', String(open));
      document.documentElement.classList.toggle('demo-code-offen', open);
      if (open && !geladen) { geladen = true; fuellen(panel); }
    });
    if (params.get('code') === '1') codeBtn.click();
  }

  function fuellen(panel) {
    var body = document.body;
    var files = [];
    var notes = document.querySelector('template[data-demo-notizen]');
    var figma = body.getAttribute('data-figma');

    fetch(location.pathname).then(function (r) { return r.text(); }).then(function (src) {
      var m = src.match(/<!-- demo:start -->([\s\S]*?)<!-- demo:end -->/);
      if (m) files.push({ name: 'Markup (HTML)', lang: 'markup', code: dedent(m[1]) });
      var list = [];
      (body.getAttribute('data-php') || '').split(/\s+/).filter(Boolean).forEach(function (f) { list.push({ f: f, lang: 'php' }); });
      (body.getAttribute('data-css') || '').split(/\s+/).filter(Boolean).forEach(function (f) { list.push({ f: f, lang: 'css' }); });
      (body.getAttribute('data-js') || '').split(/\s+/).filter(Boolean).forEach(function (f) { list.push({ f: f, lang: 'javascript' }); });
      return Promise.all(list.map(function (x) {
        return fetch(x.f).then(function (r) { return r.ok ? r.text() : '// Datei nicht gefunden: ' + x.f; })
          .then(function (code) { return { name: x.f.split('/').pop(), pfad: x.f, lang: x.lang, code: code.replace(/\s+$/, '') }; });
      }));
    }).then(function (more) {
      files = files.concat(more);
      var tabs = el('div', { class: 'demo-code__tabs', role: 'tablist' });
      var bodyWrap = el('div', { class: 'demo-code__inhalt' });
      var panes = [];
      if (notes) files.unshift({ name: 'Notizen', notes: notes.innerHTML });
      files.forEach(function (f, i) {
        var t = el('button', { type: 'button', role: 'tab', 'aria-selected': String(i === 0) }, esc(f.name));
        var p = el('div', { class: 'demo-code__pane', role: 'tabpanel' });
        if (i !== 0) p.hidden = true;
        if (f.notes) p.innerHTML = '<div class="demo-notizen">' + f.notes + (figma ? '<p class="demo-notizen__figma">Figma-Node: <code>' + figma + '</code></p>' : '') + '</div>';
        else {
          var copy = el('button', { type: 'button', class: 'demo-kopieren' }, 'Kopieren');
          copy.addEventListener('click', function () { navigator.clipboard.writeText(f.code).then(function () { copy.textContent = 'Kopiert ✓'; setTimeout(function () { copy.textContent = 'Kopieren'; }, 1500); }); });
          var head = el('div', { class: 'demo-code__kopf' }, '<span>' + esc(f.pfad || 'Aus dieser Seite') + '</span>');
          head.appendChild(copy);
          p.appendChild(head);
          var pre = el('pre', { class: 'language-' + f.lang });
          pre.appendChild(el('code', { class: 'language-' + f.lang }, esc(f.code)));
          p.appendChild(pre);
        }
        t.addEventListener('click', function () {
          [].forEach.call(tabs.children, function (b) { b.setAttribute('aria-selected', String(b === t)); });
          panes.forEach(function (x) { x.hidden = x !== p; });
        });
        tabs.appendChild(t); bodyWrap.appendChild(p); panes.push(p);
      });
      panel.appendChild(tabs); panel.appendChild(bodyWrap);
      var css = el('link', { rel: 'stylesheet', href: PRISM + 'themes/prism-tomorrow.min.css' });
      document.head.appendChild(css);
      loadScript(PRISM + 'prism.min.js').then(function () {
        return loadScript(PRISM + 'components/prism-markup-templating.min.js');
      }).then(function () { return loadScript(PRISM + 'components/prism-php.min.js'); })
        .then(function () { if (window.Prism) Prism.highlightAllUnder(panel); });
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
