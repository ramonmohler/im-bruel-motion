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
