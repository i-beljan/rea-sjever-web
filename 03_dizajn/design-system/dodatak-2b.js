/* REA Sjever · dodatak 2b · prepopunjen obrazac (/kontakt/?usluga=slug).
   U produkciji to radi poslužitelj (odabrana <option> u HTML-u); ovaj skript
   to oponaša u prototipu. Bez JS-a obrazac radi s ručnim odabirom. */
(function () {
  'use strict';
  var m = /[?&]usluga=([a-z0-9-]+)/.exec(location.search);
  if (!m) return;
  var sel = document.querySelector('select[name="usluga"]');
  if (!sel) return;
  for (var i = 0; i < sel.options.length; i++) {
    if (sel.options[i].value === m[1]) { sel.selectedIndex = i; break; }
  }
  var note = document.getElementById('usluga-note');
  if (note && sel.value) { note.hidden = false; var b = note.querySelector('b'); if (b) b.textContent = sel.options[sel.selectedIndex].text; }
})();
