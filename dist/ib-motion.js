/* Im Brüel Motion – gebündelt 2026-12-15. Benötigt gsap, ScrollTrigger, SplitText 3.13 */
/**
 * Im Brüel – Motion-Library
 * ------------------------------------------------------------------------
 * Abhängigkeiten: gsap 3.13, ScrollTrigger, SplitText (optional)
 * Übernommen aus dem Prototyp E (github.com/ramonmohler/ImBruel-Webdesign)
 * und an die aktuellen Figma-Komponenten angepasst.
 *
 * Alles wird deklarativ über data-Attribute gesteuert – im WordPress-Template
 * genügt das Markup, kein seitenspezifisches JavaScript.
 *
 *   data-ib-reveal="" | "scale" | "fade" | "links" | "rechts"   Element blendet beim Scrollen ein
 *   data-ib-stagger + data-ib-item                               Gruppe, Elemente nacheinander
 *   data-ib-split                                                 Titel: Zeilen gleiten aus der Maske
 *   data-ib-woerter                                               Text hellt Wort für Wort auf (Scroll)
 *   data-ib-parallax                                              Bild bewegt sich im Rahmen
 *   data-ib-faecher                                               Bildreihe fächert sich von der Mitte auf
 *   data-ib-hover                                                 Karte hebt sich, Bild zoomt, Pfeil rückt
 *   data-ib-zahl="160" (data-von, data-praefix, data-suffix)      Zahl zählt hoch
 *   data-ib-akkordeon                                             Akkordeon (eine Frage offen)
 *   data-ib-tabs                                                  Tabs mit gleitendem Indikator + Panel-Wechsel
 *   data-ib-slider                                                Scroll-Snap-Slider mit Pfeilen/Punkten
 *   data-ib-schrift                                               Button «Schrift vergrössern»
 *   data-ib-menue-toggle / data-ib-menue                          Mobiles Menü
 *
 * Grundsätze
 *   - Animiert werden nur transform und opacity (Ausnahme: Höhe Akkordeon).
 *   - Hover/Press = CSS-Transitions (kurz, unterbrechbar). Abläufe = GSAP.
 *   - Keine Schatten, keine Farbwechsel als Zustand (Figma DS v1.4).
 *   - prefers-reduced-motion: alles sichtbar, nur Deckkraft, kein Parallax.
 *   - Ohne GSAP funktioniert alles (Akkordeon, Tabs, Slider, Menü).
 *   - Gegen Aufblitzen: <html class="ib-js"> im <head> setzen (siehe wordpress/functions-ib-motion.php);
 *     base.css versteckt dann animierte Elemente, bis GSAP sie einblendet.
 */
(function (global) {
  'use strict';

  var REDUCE = '(prefers-reduced-motion: reduce)';

  var IB = global.IB || {};
  IB.ease = { out: 'power3.out', inOut: 'power3.inOut', back: 'back.out(2.2)', soft: 'power2.out' };
  IB.dur = { press: 0.1, hover: 0.2, ui: 0.3, move: 0.45, reveal: 0.9, hero: 1.1 };
  IB.reduced = function () {
    return global.matchMedia(REDUCE).matches || document.documentElement.classList.contains('ib-reduced');
  };

  /* ===================================================================== */
  /* Akkordeon (Figma «Akkordeon», Zustand Zu/Offen)                         */
  /* Markup: [data-ib-akkordeon] > .ib-akkordeon[.is-offen] > button.ib-akkordeon__kopf + .ib-akkordeon__panel */
  /* ===================================================================== */
  function initAkkordeon(list) {
    if (list._ib) return; list._ib = true;
    var items = [].slice.call(list.querySelectorAll('.ib-akkordeon'));
    var einzeln = list.getAttribute('data-ib-akkordeon') !== 'mehrere';

    items.forEach(function (item) {
      var panel = item.querySelector('.ib-akkordeon__panel');
      panel.style.height = item.classList.contains('is-offen') ? 'auto' : '0px';
    });

    function toggle(item, open) {
      var btn = item.querySelector('.ib-akkordeon__kopf');
      var panel = item.querySelector('.ib-akkordeon__panel');
      item.classList.toggle('is-offen', open);
      btn.setAttribute('aria-expanded', String(open));
      if (global.gsap && !IB.reduced()) {
        gsap.to(panel, { height: open ? 'auto' : 0, duration: open ? IB.dur.move : IB.dur.ui, ease: open ? IB.ease.out : 'power2.inOut' });
        if (open) gsap.fromTo(panel.firstElementChild, { autoAlpha: 0, y: 8 }, { autoAlpha: 1, y: 0, duration: 0.4, delay: 0.1 });
      } else {
        panel.style.height = open ? 'auto' : '0px';
      }
    }

    items.forEach(function (item) {
      item.querySelector('.ib-akkordeon__kopf').addEventListener('click', function () {
        var willOpen = !item.classList.contains('is-offen');
        if (einzeln) items.forEach(function (o) { if (o !== item && o.classList.contains('is-offen')) toggle(o, false); });
        toggle(item, willOpen);
      });
    });
  }

  /* ===================================================================== */
  /* Tabs (Figma «Tab» Aktiv/Inaktiv – weisse Pille gleitet)                 */
  /* Markup: [data-ib-tabs] > [role=tablist] > [role=tab]… + [data-ib-tab-indikator]  */
  /*         Panels: [role=tabpanel] mit id = aria-controls; Elemente darin: [data-ib-item]  */
  /* ===================================================================== */
  function initTabs(root) {
    if (root._ib) return; root._ib = true;
    var list = root.querySelector('[role="tablist"]');
    if (!list) return;
    var tabs = [].slice.call(list.querySelectorAll('[role="tab"]'));
    var ind = list.querySelector('[data-ib-tab-indikator]');
    var busy = false;

    function aktiv() { return tabs.filter(function (t) { return t.getAttribute('aria-selected') === 'true'; })[0] || tabs[0]; }

    function place(tab, animate) {
      if (!ind) return;
      var props = { x: tab.offsetLeft, width: tab.offsetWidth };
      if (global.gsap && animate && !IB.reduced()) gsap.to(ind, Object.assign(props, { duration: IB.dur.move, ease: IB.ease.inOut, overwrite: true }));
      else { ind.style.transform = 'translateX(' + props.x + 'px)'; ind.style.width = props.width + 'px'; }
    }

    function select(tab, focus) {
      var cur = aktiv();
      if (tab === cur || busy) return;
      var oldP = document.getElementById(cur.getAttribute('aria-controls'));
      var newP = document.getElementById(tab.getAttribute('aria-controls'));
      tabs.forEach(function (t) { var on = t === tab; t.setAttribute('aria-selected', String(on)); t.tabIndex = on ? 0 : -1; });
      if (focus) tab.focus();
      place(tab, true);
      if (!oldP || !newP) return;
      if (!global.gsap || IB.reduced()) { oldP.hidden = true; newP.hidden = false; return; }
      busy = true;
      var oldI = oldP.querySelectorAll('[data-ib-item]');
      var newI = newP.querySelectorAll('[data-ib-item]');
      if (!oldI.length) oldI = [oldP];
      if (!newI.length) newI = [newP];
      gsap.timeline({ onComplete: function () { busy = false; if (global.ScrollTrigger) ScrollTrigger.refresh(); } })
        .to(oldI, { autoAlpha: 0, y: -12, duration: 0.25, ease: 'power2.in', stagger: 0.04 })
        .add(function () { oldP.hidden = true; gsap.set(oldI, { clearProps: 'transform', autoAlpha: 1 }); newP.hidden = false; })
        .fromTo(newI, { autoAlpha: 0, y: 24 }, { autoAlpha: 1, y: 0, duration: 0.6, ease: IB.ease.out, stagger: 0.08 });
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { select(tab, false); });
      tab.addEventListener('keydown', function (e) {
        var n = null;
        if (e.key === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        if (e.key === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === 'Home') n = tabs[0];
        if (e.key === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });

    function sync() { place(aktiv(), false); }
    sync();
    global.addEventListener('resize', function () { clearTimeout(root._t); root._t = setTimeout(sync, 120); });
    if (document.fonts) document.fonts.ready.then(sync);
  }

  /* ===================================================================== */
  /* Slider (natives Scroll-Snap, GSAP nicht nötig)                          */
  /* Markup: [data-ib-slider] > [data-slider-viewport] > Elemente; [data-slider-prev|next|dots] */
  /* ===================================================================== */
  function initSlider(root) {
    if (root._ib) return; root._ib = true;
    var vp = root.querySelector('[data-slider-viewport]');
    if (!vp) return;
    var items = [].slice.call(vp.children);
    var prev = root.querySelector('[data-slider-prev]');
    var next = root.querySelector('[data-slider-next]');
    var dotsWrap = root.querySelector('[data-slider-dots]');
    var dots = [], cur = 0;

    if (dotsWrap) items.forEach(function (_, i) {
      var d = document.createElement('button');
      d.type = 'button'; d.className = 'ib-slider__punkt';
      d.setAttribute('aria-label', 'Zu Element ' + (i + 1) + ' von ' + items.length);
      d.addEventListener('click', function () { go(i); });
      dotsWrap.appendChild(d); dots.push(d);
    });

    function max() { return vp.scrollWidth - vp.clientWidth; }
    function go(i) {
      i = Math.max(0, Math.min(items.length - 1, i));
      vp.scrollTo({ left: Math.min(items[i].offsetLeft - items[0].offsetLeft, max()), behavior: IB.reduced() ? 'auto' : 'smooth' });
    }
    function update() {
      var x = vp.scrollLeft;
      if (x >= max() - 4) cur = items.length - 1;
      else { var best = 0, bd = Infinity; items.forEach(function (it, i) { var d = Math.abs(it.offsetLeft - items[0].offsetLeft - x); if (d < bd) { bd = d; best = i; } }); cur = best; }
      dots.forEach(function (d, i) { if (i === cur) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
      if (prev) prev.disabled = x <= 4;
      if (next) next.disabled = x >= max() - 4;
    }
    if (prev) prev.addEventListener('click', function () { go(cur - 1); });
    if (next) next.addEventListener('click', function () { go(cur + 1); });
    var tick = false;
    vp.addEventListener('scroll', function () { if (tick) return; tick = true; requestAnimationFrame(function () { update(); tick = false; }); }, { passive: true });
    vp.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); }
    });
    global.addEventListener('resize', update);
    update();
  }

  /* ===================================================================== */
  /* Schriftgrösse + Menü                                                    */
  /* ===================================================================== */
  function initSchrift(btn) {
    if (btn._ib) return; btn._ib = true;
    var root = document.documentElement;
    function sync() {
      var on = root.classList.contains('ib-font-lg');
      var label = on ? 'Normale Schriftgrösse' : 'Schrift vergrössern';
      btn.setAttribute('aria-pressed', String(on)); btn.setAttribute('aria-label', label); btn.title = label;
    }
    btn.addEventListener('click', function () {
      var on = root.classList.toggle('ib-font-lg');
      try { localStorage.setItem('ib-font', on ? 'lg' : ''); } catch (e) {}
      sync();
      if (global.ScrollTrigger) ScrollTrigger.refresh();
    });
    sync();
  }

  function initMenue(toggle) {
    if (toggle._ib) return; toggle._ib = true;
    var menu = document.getElementById(toggle.getAttribute('aria-controls'));
    if (!menu) return;
    var items = menu.querySelectorAll('[data-ib-menue-item]');
    function set(open) {
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Menü schliessen' : 'Menü öffnen');
      menu.classList.toggle('is-offen', open);
      document.documentElement.classList.toggle('ib-menue-offen', open);
      if (global.gsap && !IB.reduced()) {
        if (open) {
          gsap.fromTo(menu, { autoAlpha: 0, y: -12 }, { autoAlpha: 1, y: 0, duration: IB.dur.ui, ease: IB.ease.out });
          gsap.fromTo(items, { autoAlpha: 0, y: 16 }, { autoAlpha: 1, y: 0, duration: 0.5, ease: IB.ease.out, stagger: 0.05, delay: 0.08 });
        } else gsap.to(menu, { autoAlpha: 0, y: -8, duration: 0.2, ease: 'power2.in' });
      } else menu.style.visibility = open ? 'visible' : 'hidden';
    }
    toggle.addEventListener('click', function () { set(toggle.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('is-offen')) { set(false); toggle.focus(); } });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
  }

  /* ===================================================================== */
  /* Hover-Timeline für Karten (nur Zeigegeräte)                             */
  /* ===================================================================== */
  /* Hover animiert CSS-Variablen statt transform: so kommt er sich nie mit
     Scroll-Reveal (y) oder Parallax (scale/yPercent) in die Quere.
     base.css setzt: translate: 0 var(--ib-hy) · Bild scale: var(--ib-hs) · Pfeil translate: var(--ib-hx) 0 */
  function createHover(card) {
    gsap.set(card, { '--ib-hy': '0px', '--ib-hs': 1, '--ib-hx': '0px' });
    var tl = gsap.timeline({ paused: true })
      .to(card, { '--ib-hy': '-6px', duration: IB.dur.move, ease: IB.ease.out }, 0)
      .to(card, { '--ib-hs': 1.06, duration: 0.8, ease: IB.ease.soft }, 0)
      .to(card, { '--ib-hx': '6px', duration: IB.dur.move, ease: 'back.out(3)' }, 0);
    function enter() { tl.timeScale(1).play(); }
    function leave() { tl.timeScale(1.4).reverse(); }
    function focusIn() { if (card.matches(':focus-visible') || card.matches(':focus-within')) enter(); }
    card.addEventListener('mouseenter', enter);
    card.addEventListener('mouseleave', leave);
    card.addEventListener('focusin', focusIn);
    card.addEventListener('focusout', leave);
    return function () {
      card.removeEventListener('mouseenter', enter); card.removeEventListener('mouseleave', leave);
      card.removeEventListener('focusin', focusIn); card.removeEventListener('focusout', leave);
      tl.kill(); gsap.set(card, { clearProps: '--ib-hy,--ib-hs,--ib-hx' });
    };
  }

  function initZahl(el) {
    var target = parseFloat(el.getAttribute('data-ib-zahl'));
    var from = parseFloat(el.getAttribute('data-von') || '0');
    var pre = el.getAttribute('data-praefix') || '', suf = el.getAttribute('data-suffix') || '';
    var s = { v: from };
    el.textContent = pre + Math.round(from) + suf;
    return gsap.to(s, {
      v: target, duration: 1.8, ease: 'power2.out',
      onUpdate: function () { el.textContent = pre + Math.round(s.v) + suf; },
      scrollTrigger: { trigger: el, start: 'top 85%', once: true }
    });
  }

  /* ===================================================================== */
  /* Scroll-Animationen                                                      */
  /* ===================================================================== */
  function scrollAnimationen(root, c) {
    var q = function (sel) { return gsap.utils.toArray(root.querySelectorAll(sel)); };
    var dist = c.isDesktop ? 48 : 28;
    var cleanups = [];

    q('[data-ib-reveal]').forEach(function (el) {
      var t = el.getAttribute('data-ib-reveal');
      var from = { autoAlpha: 0 }, to = { autoAlpha: 1, duration: 1, ease: IB.ease.out };
      if (t === 'scale') { from.scale = 0.94; from.y = dist / 2; to.scale = 1; to.y = 0; }
      else if (t === 'links') { from.x = c.isDesktop ? -40 : 0; from.y = c.isDesktop ? 0 : 30; to.x = 0; to.y = 0; }
      else if (t === 'rechts') { from.x = c.isDesktop ? 40 : 0; from.y = c.isDesktop ? 0 : 30; to.x = 0; to.y = 0; }
      else if (t !== 'fade') { from.y = dist; to.y = 0; }
      to.scrollTrigger = { trigger: el, start: 'top 88%', once: true };
      gsap.fromTo(el, from, to);
    });

    q('[data-ib-stagger]').forEach(function (g) {
      var items = [].filter.call(g.querySelectorAll('[data-ib-item]'), function (i) { return !i.closest('[hidden]'); });
      if (!items.length) return;
      if (c.isDesktop) {
        gsap.fromTo(items, { autoAlpha: 0, y: dist }, { autoAlpha: 1, y: 0, duration: IB.dur.reveal, ease: IB.ease.out, stagger: 0.1, scrollTrigger: { trigger: g, start: 'top 85%', once: true } });
      } else {
        gsap.set(items, { autoAlpha: 0, y: 32 });
        ScrollTrigger.batch(items, { start: 'top 90%', once: true, onEnter: function (b) { gsap.to(b, { autoAlpha: 1, y: 0, duration: 0.7, ease: IB.ease.out, stagger: 0.1, overwrite: true }); } });
      }
    });

    if (!global.SplitText) gsap.set(q('[data-ib-split]'), { autoAlpha: 1 });
    if (global.SplitText) {
      gsap.registerPlugin(SplitText);
      q('[data-ib-split]').forEach(function (t) {
        gsap.set(t, { autoAlpha: 1 });
        var sofort = t.getAttribute('data-ib-split') === 'sofort';
        var s = SplitText.create(t, {
          type: 'lines', mask: 'lines', autoSplit: true,
          onSplit: function (self) {
            return gsap.from(self.lines, { yPercent: 110, duration: IB.dur.hero, ease: 'power4.out', stagger: 0.12, delay: sofort ? 0.3 : 0,
              scrollTrigger: sofort ? null : { trigger: t, start: 'top 88%', once: true } });
          }
        });
        cleanups.push(function () { s.revert(); });
      });
      q('[data-ib-woerter]').forEach(function (w) {
        var s = SplitText.create(w, { type: 'words', autoSplit: true, onSplit: function (self) {
          return gsap.fromTo(self.words, { opacity: 0.15 }, { opacity: 1, ease: 'none', stagger: 0.1, scrollTrigger: { trigger: w, start: 'top 80%', end: 'bottom 45%', scrub: true } });
        } });
        cleanups.push(function () { s.revert(); });
      });
    }

    q('[data-ib-parallax]').forEach(function (img) {
      gsap.set(img, { scale: 1.15 });
      gsap.fromTo(img, { yPercent: -6 }, { yPercent: 6, ease: 'none', scrollTrigger: { trigger: img.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
    });

    q('[data-ib-faecher]').forEach(function (f) {
      var figs = gsap.utils.toArray(f.children).filter(function (x) { return x.offsetParent !== null; });
      gsap.from(figs, { autoAlpha: 0, y: 60, scale: 0.85, rotation: function (i) { return (i - (figs.length - 1) / 2) * 4; },
        duration: 1, ease: IB.ease.out, stagger: { each: 0.08, from: 'center' }, scrollTrigger: { trigger: f, start: 'top 85%', once: true } });
    });

    q('[data-ib-zahl]').forEach(initZahl);
    if (c.canHover) cleanups = cleanups.concat(q('[data-ib-hover]').map(createHover));
    return function () { cleanups.forEach(function (fn) { fn(); }); };
  }

  /* ===================================================================== */
  /* Init                                                                    */
  /* ===================================================================== */
  IB.init = function (root) {
    root = root || document;
    [].forEach.call(root.querySelectorAll('[data-ib-akkordeon]'), initAkkordeon);
    [].forEach.call(root.querySelectorAll('[data-ib-tabs]'), initTabs);
    [].forEach.call(root.querySelectorAll('[data-ib-slider]'), initSlider);
    [].forEach.call(root.querySelectorAll('[data-ib-schrift]'), initSchrift);
    [].forEach.call(root.querySelectorAll('[data-ib-menue-toggle]'), initMenue);

    if (!global.gsap || !global.ScrollTrigger) { document.documentElement.classList.add('ib-ohne-gsap'); return; }
    gsap.registerPlugin(ScrollTrigger);

    var mm = gsap.matchMedia();
    mm.add({ isDesktop: '(min-width: 1024px)', canHover: '(hover: hover) and (pointer: fine)', reduceMotion: REDUCE }, function (ctx) {
      var c = ctx.conditions;
      if (c.reduceMotion || document.documentElement.classList.contains('ib-reduced')) {
        gsap.set(root.querySelectorAll('[data-ib-reveal],[data-ib-item],[data-ib-split],[data-ib-faecher] > *'), { autoAlpha: 1 });
        return;
      }
      return scrollAnimationen(root, c);
    });
    IB._mm = mm;
    global.addEventListener('load', function () { ScrollTrigger.refresh(); });
  };

  global.IB = IB;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { IB.init(); });
  else IB.init();
})(window);

/* ---- komponenten/formular/formular.js ---- */
/**
 * Formular – Bewegung für Validierung und Erfolgsmeldung.
 * Markup: form[data-ib-formular] mit .ib-feld, .ib-feld__hilfe und [data-ib-meldung].
 * Hinweis: In WordPress (Gravity Forms, CF7 …) die Fehler-/Erfolgs-Events des Plugins
 * verwenden und dort IB.formFehler(felder) bzw. IB.formErfolg(meldung) aufrufen.
 */
(function () {
  'use strict';
  var IB = window.IB = window.IB || {};
  function bewegt() { return window.gsap && !(IB.reduced && IB.reduced()); }

  IB.formFehler = function (felder) {
    if (!felder.length) return;
    felder[0].querySelector('input,select,textarea') && felder[0].querySelector('input,select,textarea').focus({ preventScroll: false });
    if (bewegt()) gsap.fromTo(felder, { x: 0 }, { keyframes: { x: [-6, 6, -4, 4, 0] }, duration: 0.4, ease: 'power2.inOut', stagger: 0.03 });
  };
  IB.formErfolg = function (meldung) {
    meldung.hidden = false;
    if (bewegt()) gsap.fromTo(meldung, { autoAlpha: 0, y: 16 }, { autoAlpha: 1, y: 0, duration: 0.6, ease: 'power3.out' });
  };

  document.querySelectorAll('form[data-ib-formular]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var fehler = [];
      form.querySelectorAll('[required]').forEach(function (input) {
        var ok = input.type === 'checkbox' ? input.checked : input.checkValidity() && input.value.trim() !== '';
        var feld = input.closest('.ib-feld, .ib-wahl');
        if (!feld) return;
        feld.classList.toggle('is-fehler', !ok);
        input.setAttribute('aria-invalid', String(!ok));
        var hilfe = feld.querySelector('.ib-feld__hilfe');
        if (hilfe) hilfe.hidden = ok;
        if (!ok) fehler.push(feld);
      });
      var meldung = form.querySelector('[data-ib-meldung]');
      if (fehler.length) { if (meldung) meldung.hidden = true; IB.formFehler(fehler); }
      else if (meldung) IB.formErfolg(meldung);
    });
    form.addEventListener('input', function (e) {
      var feld = e.target.closest('.ib-feld, .ib-wahl');
      if (feld && feld.classList.contains('is-fehler') && (e.target.type === 'checkbox' ? e.target.checked : e.target.checkValidity())) {
        feld.classList.remove('is-fehler'); e.target.removeAttribute('aria-invalid');
        var h = feld.querySelector('.ib-feld__hilfe'); if (h) h.hidden = true;
      }
    });
  });
})();

/* ---- komponenten/header/header.js ---- */
/**
 * Header – Einblenden beim Laden.
 * Menü-Toggle, Schriftgrösse und Escape-Handling stecken in ib-motion.js
 * (data-ib-menue-toggle, data-ib-schrift) und laufen auch ohne GSAP.
 */
(function () {
  'use strict';
  var h = document.querySelector('[data-ib-header]');
  if (!h || !window.gsap || (window.IB && IB.reduced())) return;
  gsap.from(h, { y: -24, autoAlpha: 0, duration: 0.8, delay: 0.2, ease: 'power3.out', clearProps: 'transform' });
})();

/* ---- sektionen/hero-text-karte/hero-text-karte.js ---- */
/**
 * Sektion «Hero – Text links, Karte rechts» – Intro-Timeline + Wegscrollen
 * Figma: Desktop 278:8956 · Mobile 278:8987 · Wide 294:9912
 *
 * Markup: section.ib-s-hero > .ib-s-hero__buehne
 *           > .ib-s-hero__bild > img
 *           > .ib-s-hero__ebene > .ib-s-hero__text (h1[data-ib-split="sofort"], .ib-s-hero__aktion)
 *                               > .ib-s-hero__karte
 *
 * Laden   Bild scale 1.18 → 1, 2.2 s, power3.out
 *         Titel: ib-motion (data-ib-split="sofort", Zeilen aus Maske, 1.1 s, Start 0.3 s)
 *         Button: y 24 → 0, einblenden, 0.9 s, Start 0.7 s, power3.out
 *         Karte (nur Desktop): y 32 → 0, einblenden, 0.9 s, Start 0.9 s, power3.out
 * Scroll  Bild yPercent 0 → 12 (Parallax, scrub)
 *         Ebene (Text + Karte) Deckkraft 1 → 0, y 0 → −60 (scrub, bis 60 % der Höhe)
 *
 * prefers-reduced-motion / ?reduced=1: nichts wird animiert, alles bleibt sichtbar.
 * Ohne GSAP: statisches Bild, alles sichtbar.
 */
(function () {
  'use strict';

  function init() {
    if (!window.gsap || !window.ScrollTrigger || !window.IB) return;
    if (IB.reduced()) return;
    gsap.registerPlugin(ScrollTrigger);

    [].forEach.call(document.querySelectorAll('.ib-s-hero'), function (hero) {
      var buehne = hero.querySelector('.ib-s-hero__buehne');
      var img = hero.querySelector('.ib-s-hero__bild img');
      var ebene = hero.querySelector('.ib-s-hero__ebene');
      var aktion = hero.querySelector('.ib-s-hero__aktion');
      var karte = hero.querySelector('.ib-s-hero__karte');

      var mm = gsap.matchMedia();
      mm.add({
        isDesktop: '(min-width: 1024px)',
        reduceMotion: '(prefers-reduced-motion: reduce)'
      }, function (ctx) {
        if (ctx.conditions.reduceMotion || IB.reduced()) return;

        /* Intro */
        var tl = gsap.timeline({ defaults: { ease: IB.ease.out } });
        if (img) tl.fromTo(img, { scale: 1.18 }, { scale: 1, duration: 2.2 }, 0);
        if (aktion) tl.from(aktion, { autoAlpha: 0, y: 24, duration: IB.dur.reveal }, 0.7);
        if (karte && ctx.conditions.isDesktop) tl.from(karte, { autoAlpha: 0, y: 32, duration: IB.dur.reveal }, 0.9);

        /* Wegscrollen: Parallax + Inhalt blendet aus */
        if (img) {
          gsap.fromTo(img, { yPercent: 0 }, { yPercent: 12, ease: 'none',
            scrollTrigger: { trigger: buehne, start: 'top top', end: 'bottom top', scrub: true } });
        }
        if (ebene) {
          gsap.fromTo(ebene, { autoAlpha: 1, y: 0 }, { autoAlpha: 0, y: -60, ease: 'none', immediateRender: false,
            scrollTrigger: { trigger: buehne, start: 'top top', end: '60% top', scrub: true } });
        }
      });
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();

/* ---- sektionen/sprungnavigation/sprungnavigation.js ---- */
/**
 * Sektion «Sprungnavigation» – Scrollspy + gleitende Pille
 * Figma: Desktop 278:9589 · Mobile 278:9602 · Wide 294:9996
 *
 * Markup: [data-ib-sprung] > nav > .ib-s-sprung__liste (scrollt) > .ib-s-sprung__indikator + ul > li > a.ib-s-sprung__pille[href="#anker"]
 *
 *  - Scrollspy: pro Anker-Ziel ein ScrollTrigger (start «top 50%», end «bottom 50%»).
 *    Kreuzt ein Abschnitt die Bildschirmmitte, gleitet die Creme-Pille dorthin
 *    (x + Breite, 450 ms, power3.inOut) und der Link bekommt aria-current="true".
 *  - Mobile: die horizontal scrollbare Leiste scrollt die aktive Pille in die Mitte.
 *  - Klick: weiches Scrollen zum Anker (reduziert: Sprung ohne Animation).
 *  - prefers-reduced-motion / ?reduced=1: Pille springt ohne Animation, Scrollspy bleibt.
 *  - Ohne GSAP/ScrollTrigger: IntersectionObserver, Pille per CSS am aktiven Link.
 */
(function () {
  'use strict';

  function reduziert() {
    if (window.IB && typeof IB.reduced === 'function') return IB.reduced();
    return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  function init(root) {
    if (root._ibSprung) return; root._ibSprung = true;
    var liste = root.querySelector('.ib-s-sprung__liste');
    var ind = root.querySelector('.ib-s-sprung__indikator');
    var links = [].slice.call(root.querySelectorAll('a.ib-s-sprung__pille[href^="#"]'));
    var paare = links.map(function (a) {
      return { link: a, ziel: document.getElementById(decodeURIComponent(a.hash.slice(1))) };
    }).filter(function (p) { return p.ziel; });
    if (!liste || !paare.length) return;

    var aktiv = null;
    var gs = !!(window.gsap && window.ScrollTrigger);

    function platziere(animiert) {
      if (!aktiv || !ind || !gs) return;
      var li = aktiv.parentElement; // li ist position:relative → Masse relativ zur Liste
      var props = { x: li.offsetLeft, width: li.offsetWidth };
      if (animiert && !reduziert()) gsap.to(ind, Object.assign(props, { duration: 0.45, ease: 'power3.inOut', overwrite: true }));
      else gsap.set(ind, props);
    }

    function setze(link, animiert) {
      if (!link || link === aktiv) return;
      aktiv = link;
      links.forEach(function (l) {
        if (l === link) l.setAttribute('aria-current', 'true'); else l.removeAttribute('aria-current');
      });
      platziere(animiert);
      // aktive Pille in der (mobil scrollbaren) Leiste sichtbar halten
      if (liste.scrollWidth > liste.clientWidth) {
        var li = link.parentElement;
        var x = li.offsetLeft - (liste.clientWidth - li.offsetWidth) / 2;
        liste.scrollTo({ left: Math.max(0, x),behavior: animiert && !reduziert() ? 'smooth' : 'auto' });
      }
    }

    // Klick → weich scrollen
    paare.forEach(function (p) {
      p.link.addEventListener('click', function (e) {
        e.preventDefault();
        p.ziel.scrollIntoView({ behavior: reduziert() ? 'auto' : 'smooth', block: 'start' });
        if (history.replaceState) history.replaceState(null, '', p.link.hash);
        setze(p.link, true);
      });
    });

    setze(links[0], false);

    if (gs) {
      gsap.registerPlugin(ScrollTrigger);
      root.classList.add('is-bereit');
      var mm = gsap.matchMedia();
      // Scrollspy läuft immer; nur die Pillen-Animation hängt an reduce
      mm.add({ isDesktop: '(min-width: 1024px)', reduceMotion: '(prefers-reduced-motion: reduce)' }, function () {
        paare.forEach(function (p) {
          ScrollTrigger.create({
            trigger: p.ziel, start: 'top 50%', end: 'bottom 50%',
            onToggle: function (self) { if (self.isActive) setze(p.link, true); }
          });
        });
        platziere(false);
      });
      var t;
      window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(function () { platziere(false); }, 120); });
      if (document.fonts) document.fonts.ready.then(function () { platziere(false); });
      window.addEventListener('load', function () { platziere(false); });
    } else if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (eintraege) {
        eintraege.forEach(function (en) {
          if (!en.isIntersecting) return;
          paare.forEach(function (p) { if (p.ziel === en.target) setze(p.link, false); });
        });
      }, { rootMargin: '-50% 0px -50% 0px' });
      paare.forEach(function (p) { io.observe(p.ziel); });
    }
  }

  function start() { [].forEach.call(document.querySelectorAll('[data-ib-sprung]'), init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();

/* ---- sektionen/zeitstrahl/zeitstrahl.js ---- */
/**
 * Sektion «Zeitstrahl» – Figma 278:10844 / 278:10972 / 294:10003
 * ------------------------------------------------------------------------
 * Der Wechsel der Karten (Klick, Pfeiltasten, Home/End) läuft über die
 * Tabs-Logik von ib-motion.js ([data-ib-tabs]). Dieses Skript ergänzt nur,
 * was die data-Attribute nicht können:
 *   1. Zustände der Punkte (vergangen | aktiv | zukunft) + Fortschrittslinie
 *      gleitet zum aktiven Stopp (0.6 s, power3.inOut).
 *   2. Buttons «Zurück» / «Weiter» in der Karte (Weiter auf dem letzten Stopp
 *      = «Nochmals von vorne»).
 *   3. Scroll mit scrub: Linie zeichnet sich von links nach rechts, Punkte
 *      ploppen nacheinander auf (back.out), Tageszeiten blenden ein.
 * Markup: [data-ib-zeitstrahl] > [data-zeit-achse] (role=tablist) mit
 *         [data-zeit-spur] > [data-zeit-linie] und Stopps [role=tab];
 *         in den Panels [data-zeit-zurueck] / [data-zeit-weiter].
 * Reduzierte Bewegung (prefers-reduced-motion oder ?reduced=1): keine
 * Scroll-Animation, alles sofort sichtbar, Linie springt ohne Animation.
 * Ohne GSAP: Zustände + Buttons funktionieren, nur ohne Bewegung.
 */
(function () {
  'use strict';

  function reduziert() {
    return window.IB && IB.reduced ? IB.reduced() : window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  function init(root) {
    if (root._ibZeit) return; root._ibZeit = true;
    var achse = root.querySelector('[data-zeit-achse]');
    if (!achse) return;
    var stopps = [].slice.call(achse.querySelectorAll('[role="tab"]'));
    var spur = achse.querySelector('[data-zeit-spur]');
    var linie = achse.querySelector('[data-zeit-linie]');
    var n = stopps.length;

    function aktiv() {
      for (var i = 0; i < n; i++) if (stopps[i].getAttribute('aria-selected') === 'true') return i;
      return 0;
    }

    function zustand(animiert) {
      var i = aktiv();
      stopps.forEach(function (s, k) { s.setAttribute('data-zustand', k < i ? 'vergangen' : k === i ? 'aktiv' : 'zukunft'); });
      var anteil = n > 1 ? i / (n - 1) : 1;
      if (window.gsap && animiert && !reduziert()) {
        gsap.to(linie, { scaleX: anteil, duration: 0.6, ease: 'power3.inOut', overwrite: true });
      } else if (window.gsap) {
        gsap.set(linie, { scaleX: anteil });
      } else {
        linie.style.transform = 'scaleX(' + anteil + ')';
      }
    }

    // Auswahl wechselt (über ib-motion Tabs) → Zustände nachführen
    new MutationObserver(function () { zustand(true); })
      .observe(achse, { attributes: true, subtree: true, attributeFilter: ['aria-selected'] });

    // Zurück / Weiter in der Karte
    root.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-zeit-weiter], [data-zeit-zurueck]');
      if (!btn || !root.contains(btn)) return;
      var i = aktiv();
      var ziel = btn.hasAttribute('data-zeit-weiter') ? (i + 1) % n : i - 1;
      if (ziel < 0) return;
      stopps[ziel].click();
      // Fokus in die neue Karte setzen, damit Tastatur-Nutzer weiterblättern können
      var panel = document.getElementById(stopps[ziel].getAttribute('aria-controls'));
      var neu = panel && panel.querySelector(btn.hasAttribute('data-zeit-weiter') ? '[data-zeit-weiter]' : '[data-zeit-zurueck]:not([disabled])');
      if (neu) setTimeout(function () { neu.focus({ preventScroll: true }); }, 320);
    });

    zustand(false);

    // ---------- Scroll: Linie zeichnen, Punkte erscheinen ----------
    if (!window.gsap || !window.ScrollTrigger) return;
    gsap.registerPlugin(ScrollTrigger);
    var rahmen = stopps.map(function (s) { return s.querySelector('.ib-s-zeit__punkt-rahmen'); });
    var texte = stopps.map(function (s) { return s.querySelectorAll('.ib-s-zeit__name, .ib-s-zeit__thema'); });

    gsap.matchMedia().add({ reduce: '(prefers-reduced-motion: reduce)' }, function (ctx) {
      if (ctx.conditions.reduce || reduziert()) return;
      var tl = gsap.timeline({
        scrollTrigger: { trigger: achse, start: 'top 85%', end: 'top 40%', scrub: 0.6 }
      });
      tl.fromTo(spur, { scaleX: 0 }, { scaleX: 1, ease: 'none', duration: 1 }, 0);
      rahmen.forEach(function (r, k) {
        var t = n > 1 ? k / (n - 1) : 0;          // Punkt erscheint, wenn die Linie ihn erreicht
        tl.fromTo(r, { scale: 0 }, { scale: 1, ease: 'back.out(2.2)', duration: 0.18 }, Math.max(0, t * 0.9 - 0.04));
        tl.fromTo(texte[k], { autoAlpha: 0, y: 12 }, { autoAlpha: 1, y: 0, ease: 'power3.out', duration: 0.2, stagger: 0.04 }, Math.max(0, t * 0.9));
      });
      return function () { gsap.set([spur].concat(rahmen), { clearProps: 'transform' }); };
    });
  }

  function start() { [].forEach.call(document.querySelectorAll('[data-ib-zeitstrahl]'), init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
