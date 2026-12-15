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
