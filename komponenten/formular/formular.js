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
