// Serwis z Sercem – menu mobilne i formularz rezerwacji
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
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
      var lines = [
        (form.dataset.booking === 'firma' ? 'Zapytanie o współpracę (firma)' : 'Rezerwacja wizyty'),
        'Imię: ' + (d.get('imie') || ''),
        'Telefon: ' + (d.get('telefon') || ''),
        'E-mail: ' + (d.get('email') || '')
      ];
      if (d.get('firma')) lines.push('Firma: ' + d.get('firma'));
      if (d.get('flota')) lines.push('Liczba aut: ' + d.get('flota'));
      if (d.get('auto')) lines.push('Auto: ' + d.get('auto'));
      if (d.get('naped')) lines.push('Napęd: ' + d.get('naped'));
      lines.push('Opis: ' + (d.get('opis') || ''));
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

// Opinie: "Pokaż więcej opinii"
document.querySelectorAll('.reviews-toggle').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var list = document.getElementById(btn.getAttribute('aria-controls'));
    var open = list.classList.toggle('is-open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.textContent = open ? 'Pokaż mniej opinii' : 'Pokaż więcej opinii';
  });
});
