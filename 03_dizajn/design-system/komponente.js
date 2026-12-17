/* REA Sjever · design system · ponašanje komponenata (v1.0)
   Progresivno poboljšanje: sve radi bez ovog skripta (izbornik otvoren, filtri
   i obrasci kao GET/POST, karta s tablicom). Skript dodaje samo udobnost.
   Bez biblioteka; ~4 KB nesažeto. */
(function () {
  'use strict';
  var d = document;
  d.documentElement.classList.add('js');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, c) { return (c || d).querySelector(s); }
  function $$(s, c) { return [].slice.call((c || d).querySelectorAll(s)); }

  /* 1. Mobilni izbornik (disclosure): aria-expanded, Esc zatvara i vraća fokus */
  var mb = $('#mnav-btn'), mn = $('#mnav');
  if (mb && mn) {
    mb.addEventListener('click', function (e) {
      e.preventDefault();
      var o = mb.getAttribute('aria-expanded') === 'true';
      mb.setAttribute('aria-expanded', String(!o));
      mn.setAttribute('data-open', String(!o));
    });
  }

  /* 2. Podizbornik „Usluge” (poveznica + zaseban gumb za otvaranje) */
  $$('.nav__toggle').forEach(function (t) {
    var p = d.getElementById(t.getAttribute('aria-controls'));
    if (!p) return;
    t.addEventListener('click', function () {
      var o = t.getAttribute('aria-expanded') === 'true';
      t.setAttribute('aria-expanded', String(!o)); p.hidden = o;
    });
    d.addEventListener('click', function (e) {
      if (!p.hidden && !p.contains(e.target) && e.target !== t && !t.contains(e.target)) { t.setAttribute('aria-expanded', 'false'); p.hidden = true; }
    });
    p.addEventListener('focusout', function (e) {
      if (e.relatedTarget && !p.contains(e.relatedTarget) && e.relatedTarget !== t) { t.setAttribute('aria-expanded', 'false'); p.hidden = true; }
    });
  });
  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    $$('.nav__toggle[aria-expanded="true"]').forEach(function (t) { t.click(); t.focus(); });
    if (mb && mb.getAttribute('aria-expanded') === 'true') { mb.click(); mb.focus(); }
  });

  /* 3. VIREAS i drugi AI asistenti: ništa se ne učitava prije klika */
  $$('[data-ai-launch]').forEach(function (b) {
    var n = d.getElementById(b.getAttribute('aria-controls'));
    b.addEventListener('click', function () {
      var o = b.getAttribute('aria-expanded') === 'true';
      b.setAttribute('aria-expanded', String(!o)); if (n) n.hidden = o;
      /* U produkciji: ovdje se tek dinamički učitava skripta asistenta. */
    });
  });

  /* 4. Karta suradnje: izbor JLS-a, isticanje razreda, primjer „7 općina” */
  var svg = d.getElementById('kkz');
  if (svg) {
    var paths = $$('path.m', svg), out = $('#readout p');
    var CAT = { 3: '3 ili više usluga i projekata', 2: '2 usluge ili projekta', 1: '1 usluga ili projekt', 0: 'još ne surađujemo' };
    var HINT = 'Odaberite grad ili općinu s popisa ili na karti.';
    var show = function (p) { out.textContent = p.getAttribute('data-n') + ' · ' + p.getAttribute('data-t') + ' · ' + CAT[p.getAttribute('data-c')]; };
    var clearSel = function () { paths.forEach(function (p) { p.classList.remove('sel'); }); };
    paths.forEach(function (p) { p.addEventListener('mouseenter', function () { show(p); }); });
    var sel = $('#jls');
    if (sel) sel.addEventListener('change', function () {
      clearSel(); var p = svg.querySelector('path[data-n="' + sel.value + '"]');
      if (p) { p.classList.add('sel'); show(p); } else out.textContent = HINT;
    });
    var leg = $('#legend'); if (leg) leg.hidden = false;
    var btns = leg ? $$('button', leg) : [];
    var cb = $('#case-btn'); if (cb) cb.hidden = false;
    var resetCase = function () {
      svg.removeAttribute('data-h'); $$('.hl', svg).forEach(function (p) { p.classList.remove('hl'); });
      if (cb) { cb.setAttribute('aria-pressed', 'false'); cb.textContent = 'Prikaži na karti'; }
    };
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        var on = b.getAttribute('aria-pressed') === 'true';
        btns.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); }); resetCase();
        if (on) svg.removeAttribute('data-f'); else { b.setAttribute('aria-pressed', 'true'); svg.setAttribute('data-f', b.getAttribute('data-f')); }
      });
    });
    var SEVEN = ['Legrad', 'Đelekovec', 'Hlebine', 'Gola', 'Novigrad Podravski', 'Peteranec', 'Koprivnički Ivanec'];
    if (cb) cb.addEventListener('click', function () {
      if (cb.getAttribute('aria-pressed') === 'true') { resetCase(); out.textContent = HINT; return; }
      svg.removeAttribute('data-f'); btns.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
      $$('path.m,text', svg).forEach(function (p) { if (SEVEN.indexOf(p.getAttribute('data-n')) > -1) p.classList.add('hl'); });
      svg.setAttribute('data-h', '1'); cb.setAttribute('aria-pressed', 'true'); cb.textContent = 'Ukloni s karte';
      out.textContent = 'Zajednički SECAP: ' + SEVEN.join(', ');
      var mf = $('.map__fold'); if (mf) mf.open = true;
      $('.map__fig').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
    });
  }

  /* 5. Obrazac: provjera pri slanju, greška uz polje + sažetak s poveznicama.
        Poruke su u data-err na polju. Fokus ide na sažetak. */
  $$('form[data-validate]').forEach(function (f) {
    var sum = $('.error-summary', f);
    f.addEventListener('submit', function (e) {
      var errs = [];
      $$('[data-err]:not(fieldset)', f).forEach(function (inp) {
        var wrap = inp.closest('.field'), msg = $('.error-msg', wrap), bad = false;
        if (inp.type === 'email') bad = !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(inp.value.trim());
        else bad = !inp.value.trim();
        wrap.classList.toggle('field--error', bad);
        if (msg) { msg.hidden = !bad; }
        if (bad) { inp.setAttribute('aria-invalid', 'true'); errs.push({ id: inp.id, t: inp.getAttribute('data-err'), el: inp }); }
        else inp.removeAttribute('aria-invalid');
      });
      /* obvezna skupina izbora (radio): fieldset[data-req-group]; poruka u data-err, prvi radio je odredište poveznice */
      $$('fieldset[data-req-group]', f).forEach(function (fs) {
        var first = $('input[type=radio]', fs), msg = $('.error-msg', fs), bad = !$('input[type=radio]:checked', fs);
        fs.classList.toggle('field--error', bad);
        if (msg) msg.hidden = !bad;
        if (bad) { fs.setAttribute('aria-invalid', 'true'); errs.push({ id: first.id, t: fs.getAttribute('data-err'), el: fs }); }
        else fs.removeAttribute('aria-invalid');
      });
      errs.sort(function (a, b) { return a.el.compareDocumentPosition(b.el) & 4 ? -1 : 1; }); /* redoslijed kao u obrascu */
      if (errs.length) {
        e.preventDefault();
        if (sum) {
          $('ul', sum).innerHTML = errs.map(function (x) { return '<li><a href="#' + x.id + '">' + x.t + '</a></li>'; }).join('');
          sum.hidden = false; sum.focus();
        }
      } else {
        e.preventDefault(); /* prototip: nema slanja */
        var ok = $('.confirm', f.parentNode); if (ok) { f.hidden = true; ok.hidden = false; ok.focus(); }
      }
    });
  });

  /* 6. „Gdje živite?” — rezultat bez ponovnog učitavanja (aria-live) */
  $$('form.where').forEach(function (f) {
    var res = $$('[data-for]', f.parentNode), btn = $('button[type=submit]', f);
    if (btn) btn.hidden = true;
    var upd = function () {
      var v = (f.querySelector('input:checked') || {}).value;
      res.forEach(function (r) { r.hidden = r.getAttribute('data-for') !== (v === 'drugo' ? 'drugo' : (v ? 'osnivac' : '')); });
      res.forEach(function (r) { var s = $('[data-grad]', r); if (s && v && v !== 'drugo') s.textContent = v; });
    };
    f.addEventListener('change', upd); upd();
  });

  /* 7. Obavijest o kolačićima: prikaz samo uz ?kolacici (prototip) */
  var ck = $('#cookie');
  if (ck) {
    if (/kolacici/.test(location.search)) ck.hidden = false;
    $$('[data-cookie]', ck).forEach(function (b) { b.addEventListener('click', function () { ck.hidden = true; }); });
  }
  $$('[data-cookie-open]').forEach(function (b) { b.addEventListener('click', function () { if (ck) { ck.hidden = false; ck.scrollIntoView(); var h = $('h2', ck); if (h) { h.tabIndex = -1; h.focus(); } } }); });

  /* 8. „Na ovoj stranici”: oznaka trenutnog odjeljka (samo okomita inačica) */
  var toc = $('.toc--side');
  if (toc && 'IntersectionObserver' in window) {
    var links = $$('a[href^="#"]', toc);
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) {
        if (x.isIntersecting) links.forEach(function (a) { a.setAttribute('aria-current', String(a.getAttribute('href') === '#' + x.target.id)); });
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    links.forEach(function (a) { var s = d.getElementById(a.getAttribute('href').slice(1)); if (s) io.observe(s); });
  }

  /* 9. Prepopunjen obrazac: kontakt.html?usluga=pitai (u produkciji to radi poslužitelj; bez JS-a ručni odabir) */
  var um = /[?&]usluga=([a-z0-9-]+)/.exec(location.search), us = $('select[name="usluga"]');
  if (um && us) {
    for (var i = 0; i < us.options.length; i++) { if (us.options[i].value === um[1]) { us.selectedIndex = i; break; } }
    var un = d.getElementById('usluga-note');
    if (un && us.value) { un.hidden = false; var ub = $('b', un); if (ub) ub.textContent = us.options[us.selectedIndex].text; }
  }

  /* 10. Filtar sklopljen na mobitelu (.filter__fold = details). Bez JS-a je details otvoren.
         < 760 px: sklopljen, osim ako je neki filtar već odabran; ≥ 760 px: uvijek otvoren. */
  var mq = window.matchMedia ? matchMedia('(max-width: 759px)') : null;
  $$('.filter__fold').forEach(function (fold) {
    var cnt = $('.filter__count', fold);
    function active() {
      return $$('select, input', fold).filter(function (el) {
        if (el.disabled || el.type === 'hidden') return false;
        return el.tagName === 'SELECT' ? el.selectedIndex > 0 : el.value.trim() !== '';
      }).length;
    }
    function label() { var n = active(); if (cnt) cnt.textContent = '\u00b7 ' + n + ' odabrano'; return n; }
    function place(init) {
      var n = label();
      if (!mq) return;
      if (!mq.matches) fold.open = true; else if (init) fold.open = false;
    }
    fold.addEventListener('change', label);
    fold.addEventListener('input', label);
    place(true);
    if (mq) { var h = function () { if (mq.matches) fold.open = false; else fold.open = true; }; if (mq.addEventListener) mq.addEventListener('change', h); else mq.addListener(h); }
  });

  /* 11. Sklopivo ispod prijelomne točke (details[data-fold="899"]): karta na naslovnici (I1-A3a).
         Bez JS-a details je otvoren; iznad točke uvijek otvoren, ispod sklopljen pri učitavanju. */
  $$('details[data-fold]').forEach(function (fd) {
    if (!window.matchMedia) return;
    var q = matchMedia('(max-width: ' + fd.getAttribute('data-fold') + 'px)');
    fd.open = !q.matches;
    var h = function () { fd.open = !q.matches; };
    if (q.addEventListener) q.addEventListener('change', h); else q.addListener(h);
  });

  /* 12. Filtar publike na katalogu usluga (.aud-filter): radio čipovi, GET ?publika= bez JS-a.
         S JS-om: odmah filtrira retke [data-aud], skriva prazne grupe, broj u aria-live, gumb skriven. */
  $$('form[data-aud-filter]').forEach(function (f) {
    var rows = $$('[data-aud]'), out = $('[data-aud-count]'), btn = $('button[type=submit]', f);
    if (btn) btn.hidden = true;
    var LBL = { '': 'sve publike' };
    $$('input[name=publika]', f).forEach(function (r) { LBL[r.value] = r.parentNode.textContent.trim().toLowerCase(); });
    var m = /[?&]publika=([a-z]+)/.exec(location.search);
    if (m) { var pre = $('input[name=publika][value="' + m[1] + '"]', f); if (pre) pre.checked = true; }
    function apply() {
      var v = (f.querySelector('input[name=publika]:checked') || {}).value || '', n = 0;
      rows.forEach(function (r) { var ok = !v || r.getAttribute('data-aud').split(' ').indexOf(v) > -1; r.hidden = !ok; if (ok) n++; });
      $$('[data-aud-group]').forEach(function (g) { g.hidden = !$$('[data-aud]', g).some(function (r) { return !r.hidden; }); });
      if (out) out.textContent = 'Prikazano: ' + n + (n === 1 ? ' usluga' : (n > 1 && n < 5 ? ' usluge' : ' usluga')) + (v ? ' · ' + LBL[v] : '');
    }
    f.addEventListener('change', apply); apply();
  });
  /* 13. Zakažite savjetovanje (form[data-savjet], I1-A3b): ?tema= i ?grad= prepopuniju obrazac;
         izbor mjesta ispisuje poruku u aria-live (grad osnivač: „Savjet je za vas besplatan”). Bez JS-a vrijedi statična uputa. */
  $$('form[data-savjet]').forEach(function (f) {
    var sel = $('select[name="tema"]', f), res = $$('[data-for]', f.parentNode);
    var mt = /[?&]tema=([a-z0-9-]+)/.exec(location.search), mg = /[?&]grad=([A-Za-z%0-9]+)/.exec(location.search);
    if (mt && sel) { for (var i = 0; i < sel.options.length; i++) { if (sel.options[i].value === mt[1]) { sel.selectedIndex = i; break; } } }
    if (mg) { var g = decodeURIComponent(mg[1]), r = $('input[name="mjesto"][value="' + g + '"]', f); if (r) r.checked = true; }
    function upd() {
      var v = (f.querySelector('input[name="mjesto"]:checked') || {}).value;
      res.forEach(function (x) { x.hidden = x.getAttribute('data-for') !== (v === 'drugo' ? 'drugo' : (v ? 'osnivac' : '')); var s = $('[data-grad]', x); if (s && v && v !== 'drugo') s.textContent = v; });
    }
    f.addEventListener('change', upd); upd();
  });
})();
