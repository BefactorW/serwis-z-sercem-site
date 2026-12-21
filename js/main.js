// Serwis z Sercem – menu mobilne, wybór języka i formularz rezerwacji
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) document.querySelectorAll('details.lang[open]').forEach(function (d) { d.removeAttribute('open'); });
    });
    document.querySelectorAll('details.lang').forEach(function (d) {
      d.addEventListener('toggle', function () {
        if (d.open && nav.classList.contains('is-open')) {
          nav.classList.remove('is-open');
          toggle.setAttribute('aria-expanded', 'false');
        }
      });
    });
  }

  // Formularz: strona jest statyczna (bez serwera), więc zgłoszenie
  // wysyłamy przez WhatsApp albo e-mail z gotową, wypełnioną wiadomością.
  var PHONE = '48500450121';
  var EMAIL = 'serwiszsercem@gmail.com';

  document.querySelectorAll('form[data-booking]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var d = new FormData(form);
      // Podpisy w wiadomości są w języku strony (data-msg z build.py)
      var M = {};
      try { M = JSON.parse(form.dataset.msg || '{}'); } catch (err) {}
      function t(k, pl) { return M[k] || pl; }
      var lines = [
        t('title', form.dataset.booking === 'firma' ? 'Zapytanie o współpracę (firma)' : 'Rezerwacja wizyty'),
        t('imie', 'Imię') + ': ' + (d.get('imie') || ''),
        t('telefon', 'Telefon') + ': ' + (d.get('telefon') || ''),
        t('email', 'E-mail') + ': ' + (d.get('email') || '')
      ];
      if (d.get('firma')) lines.push(t('firma', 'Firma') + ': ' + d.get('firma'));
      if (d.get('flota')) lines.push(t('flota', 'Liczba aut') + ': ' + d.get('flota'));
      if (d.get('auto')) lines.push(t('auto', 'Auto') + ': ' + d.get('auto'));
      if (d.get('naped')) lines.push(t('naped', 'Napęd') + ': ' + d.get('naped'));
      lines.push(t('opis', 'Opis') + ': ' + (d.get('opis') || ''));
      var text = lines.join('\n');
      var via = e.submitter && e.submitter.value === 'email' ? 'email' : 'whatsapp';
      if (via === 'email') {
        window.location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(lines[0]) + '&body=' + encodeURIComponent(text);
      } else {
        window.open('https://wa.me/' + PHONE + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
      }
    });
  });

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();

// Wybór języka: zamknij listę po kliknięciu obok albo klawiszem Esc
document.addEventListener('click', function (e) {
  document.querySelectorAll('details.lang[open]').forEach(function (d) {
    if (!d.contains(e.target)) d.removeAttribute('open');
  });
});
document.addEventListener('keydown', function (e) {
  if (e.key !== 'Escape') return;
  document.querySelectorAll('details.lang[open]').forEach(function (d) {
    d.removeAttribute('open');
    var s = d.querySelector('summary');
    if (s) s.focus();
  });
});
