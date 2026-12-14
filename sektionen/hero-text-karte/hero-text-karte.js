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
