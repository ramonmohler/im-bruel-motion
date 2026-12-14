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
