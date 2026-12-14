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
