/* ======================= SETTINGS: fill these in before you publish =======================
   A checkout link left as '' turns its button into an email order (it opens an email to you).
   ========================================================================================== */
var CONFIG = {
  email: 'coky.fauzi.alfi@gmail.com',
  trialUrl: 'https://doi.org/10.5281/zenodo.24109823',                                // main trial download (Zenodo)
  trialAltUrl: 'https://github.com/cokyfauzialfi/alir-releases/releases/tag/v1.0.0',  // backup download (GitHub)
  /* Each plan has two checkouts on Mayar, same price:
       full = "Full version + license key" (delivers Alir-1.0.0-installer.zip)
       key  = "License key only"           (delivers Alir-1.0.0-manuals.zip) */
  idr: {
    student:     { full: 'https://dr-coky.myr.id/pl/lisensi-pelajar-versi-lengkap-kuncistudent-full-version-key',
                   key:  'https://dr-coky.myr.id/pl/lisensi-pelajar-kunci-sajastudent-key-only' },
    standard:    { full: 'https://dr-coky.myr.id/pl/lisensi-standar-versi-lengkap-kuncistandard-full-version-key',
                   key:  'https://dr-coky.myr.id/pl/lisensi-standar-kunci-sajastandard-key-only' },
    institution: { full: 'https://dr-coky.myr.id/pl/lisensi-institusi-versi-lengkap-kunciinstitution-full-version-key',
                   key:  'https://dr-coky.myr.id/pl/lisensi-institusi-kunci-sajainstitution-key-only' }
  },
  usd: { student: { full: '', key: '' }, standard: { full: '', key: '' }, institution: { full: '', key: '' } }
};
(function () {
  var root = document.documentElement, ID = root.lang === 'id';
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function all(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) {} return null; }

  /* links: trial, backup, email */
  all('.js-trial').forEach(function (a) { if (CONFIG.trialUrl) a.href = CONFIG.trialUrl; });
  all('.js-trial-alt').forEach(function (a) { if (CONFIG.trialAltUrl) a.href = CONFIG.trialAltUrl; else a.hidden = true; });
  all('.js-mail').forEach(function (a) { a.href = 'mailto:' + CONFIG.email; });

  /* screenshots: the skeleton stays until the picture has loaded */
  all('.shot').forEach(function (s) {
    var img = s.querySelector('img'); if (!img) return;
    function done() { s.classList.remove('is-loading'); }
    if (img.complete && img.naturalWidth) done(); else { img.addEventListener('load', done); img.addEventListener('error', done); }
  });

  /* nav: the phone menu, and the current section marked in the bar */
  var toggle = document.querySelector('.nav__toggle'), menu = document.getElementById('menu');
  if (toggle && menu) {
    all('.menu__link', menu).forEach(function (a, i) { a.style.setProperty('--i', Math.min(i, 6)); });
    // while the menu is open, everything behind it is inert, so Tab and a screen reader stay in the menu and the bar
    var behind = all('body > main, body > footer, body > .skip-link');
    var setMenu = function (open, returnFocus) {
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? toggle.dataset.close : toggle.dataset.open);
      behind.forEach(function (el) { el.inert = open; });
      if (open) {
        menu.hidden = false; document.body.style.overflow = 'hidden';
        requestAnimationFrame(function () { requestAnimationFrame(function () { menu.classList.add('is-open'); }); });
        var first = menu.querySelector('a'); if (first) first.focus({ preventScroll: true });
      } else {
        menu.classList.remove('is-open'); document.body.style.overflow = '';
        setTimeout(function () { if (!menu.classList.contains('is-open')) menu.hidden = true; }, reduced ? 0 : 200);
        if (returnFocus) toggle.focus();
      }
    };
    toggle.addEventListener('click', function () { var open = toggle.getAttribute('aria-expanded') !== 'true'; setMenu(open, !open); });
    all('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false, false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') setMenu(false, true); });
    // widening past the phone layout closes the menu, so nothing stays inert
    window.matchMedia('(min-width: 640px)').addEventListener('change', function (m) { if (m.matches && toggle.getAttribute('aria-expanded') === 'true') setMenu(false, false); });
  }
  var navLinks = all('.nav__link');
  if ('IntersectionObserver' in window && navLinks.length) {
    var byId = {}; navLinks.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
    var spy = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        navLinks.forEach(function (a) { a.removeAttribute('aria-current'); });
        var a = byId[e.target.id]; if (a) a.setAttribute('aria-current', 'true');
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    all('main > section[id]').forEach(function (s) { spy.observe(s); });
  }

  /* scroll reveal, once per section */
  var reveals = all('[data-reveal]');
  if ('IntersectionObserver' in window) {
    var ro = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); ro.unobserve(e.target); } }); }, { rootMargin: '0px 0px -10% 0px' });
    reveals.forEach(function (s) { ro.observe(s); });
  } else reveals.forEach(function (s) { s.classList.add('is-in'); });

  /* tagline: each word lights up as it crosses a line 60% down the screen */
  var tag = document.querySelector('[data-words]');
  if (tag && !reduced && 'IntersectionObserver' in window) {
    var html = tag.innerHTML.split(/(<br\s*\/?>)/i).map(function (part) {
      return /^<br/i.test(part) ? part : part.split(/(\s+)/).map(function (w) { return /^\s*$/.test(w) ? w : '<span class="w">' + w + '</span>'; }).join('');
    }).join('');
    tag.innerHTML = html;
    var wo = new IntersectionObserver(function (es) {
      es.forEach(function (e) { e.target.classList.toggle('is-on', e.isIntersecting || e.boundingClientRect.top < 0); });
    }, { rootMargin: '0px 0px -40% 0px', threshold: 1 });
    all('.w', tag).forEach(function (w) { wo.observe(w); });
  }

  /* currency and the order buttons */
  // every sentence is one template per language, with named placeholders, never glued from fragments
  var T = {
    en: { subject: 'Alir {plan}: {kind}', body: 'Hello DR COKY,\n\nI would like to order Alir {plan} ({kind}), {price}.\n\nName:\nCountry:\n',
          fieldEmpty: 'Enter a number here.', fieldBad: 'Use a whole number, with no dots or commas.', stFix: 'Check the fields',
          stOk: 'Reconciled', stBad: 'Does not add up',
          ok: '{a} − {b} = {c}, the same as the records screened.', neg: 'More records are excluded than were screened.',
          bad: '{a} − {b} = {c}, not {s}. Change Records screened to {c}.' },
    id: { subject: 'Alir {plan}: {kind}', body: 'Halo DR COKY,\n\nSaya ingin memesan Alir {plan} ({kind}), {price}.\n\nNama:\nNegara:\n',
          fieldEmpty: 'Isi angka ini.', fieldBad: 'Gunakan bilangan bulat, tanpa titik atau koma.', stFix: 'Periksa isian',
          stOk: 'Cocok', stBad: 'Tidak cocok',
          ok: '{a} − {b} = {c}, sama dengan jumlah yang disaring.', neg: 'Rekaman yang dikeluarkan lebih banyak daripada yang disaring.',
          bad: '{a} − {b} = {c}, bukan {s}. Ubah Rekaman disaring menjadi {c}.' }
  }[ID ? 'id' : 'en'];
  function fill(t, v) { return t.replace(/\{(\w+)\}/g, function (m, k) { return v[k] != null ? v[k] : m; }); }
  var NF = new Intl.NumberFormat(ID ? 'id-ID' : 'en-US');
  var NAMES = { student: ['Student', 'Pelajar'], standard: ['Standard', 'Standar'], institution: ['Institution (5 seats)', 'Institusi (5 pengguna)'] };
  var KINDS = { full: ['full version + license key', 'versi lengkap + kunci lisensi'], key: ['license key only (I already installed the trial)', 'kunci lisensi saja (saya sudah memasang uji coba)'] };
  function refreshBuy() {
    var cur = root.getAttribute('data-c');
    all('a.buy').forEach(function (a) {
      var plan = a.getAttribute('data-plan'), kind = a.getAttribute('data-kind');
      var url = ((CONFIG[cur] || {})[plan] || {})[kind];
      // a checkout opens in a new tab, so the price page stays open behind it; screen readers hear "opens in a new tab"
      var note = a.querySelector('.js-newtab');
      if (!note) { note = document.createElement('span'); note.className = 'sr-only js-newtab'; note.textContent = ID ? ' (terbuka di tab baru)' : ' (opens in a new tab)'; a.appendChild(note); }
      note.hidden = !url;
      if (url) { a.href = url; a.target = '_blank'; a.rel = 'noopener'; return; }
      a.removeAttribute('target'); a.removeAttribute('rel');
      var i = ID ? 1 : 0, price = a.closest('.plan').querySelector(cur === 'usd' ? '.p-usd' : '.p-idr').textContent;
      var v = { plan: NAMES[plan][i], kind: KINDS[kind][i], price: price };
      var subj = fill(T.subject, v), body = fill(T.body, v);
      a.href = 'mailto:' + CONFIG.email + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body);
    });
  }
  // while US dollar checkout is paused (USD_CHECKOUT = False in src/gen.py) its button is disabled: always rupiah
  var usdOff = !!document.querySelector('[data-set-c="usd"]:disabled');
  function setCur(c) {
    if (usdOff) c = 'idr';
    root.setAttribute('data-c', c);
    all('[data-set-c]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-c') === c)); });
    store('alir-cur', c); refreshBuy();
  }
  all('[data-set-c]').forEach(function (b) { b.addEventListener('click', function () { setCur(b.getAttribute('data-set-c')); }); });
  if (document.querySelector('[data-set-c]')) { var saved = store('alir-cur'); setCur(saved === 'usd' || saved === 'idr' ? saved : root.getAttribute('data-c')); }

  /* the live check: made up numbers with one typing slip (542 for 524), validated as you type */
  var ids = { ident: 'dIdent', dup: 'dDup', scr: 'dScr', exc: 'dExc' }, el = {};
  for (var k in ids) el[k] = document.getElementById(ids[k]);
  var out = document.getElementById('dOut'), st = document.getElementById('demoSt'), why = document.getElementById('dScrHint');
  if (!out) return;
  var START = { ident: '939', dup: '415', scr: '542', exc: '460' };
  function fmt(v) { return NF.format(v); }
  function read(input) {
    var err = document.getElementById(input.id + 'Err'), v = input.value.trim(), ok = /^\d{1,7}$/.test(v);
    input.setAttribute('aria-invalid', String(!ok));
    err.hidden = ok;
    if (!ok) err.textContent = v === '' ? T.fieldEmpty : T.fieldBad;
    return ok ? parseInt(v, 10) : null;
  }
  function check() {
    var n = {}, bad = false;
    for (var k in el) { n[k] = read(el[k]); if (n[k] === null) bad = true; }
    if (bad) { st.className = 'status caption-3 is-bad'; st.textContent = T.stFix; out.textContent = '?'; why.textContent = ''; return; }
    var left = n.ident - n.dup, sought = n.scr - n.exc, ok = left === n.scr && sought >= 0;
    out.textContent = sought >= 0 ? fmt(sought) : '?';
    st.className = 'status caption-3 ' + (ok ? 'is-ok' : 'is-bad');
    st.textContent = ok ? T.stOk : T.stBad;
    var v = { a: fmt(n.ident), b: fmt(n.dup), c: fmt(left), s: fmt(n.scr) };
    why.textContent = ok ? fill(T.ok, v) : sought < 0 ? T.neg : fill(T.bad, v);
  }
  for (var j in el) el[j].addEventListener('input', check);
  document.getElementById('demoReset').addEventListener('click', function () { for (var j in START) el[j].value = START[j]; check(); });
  check();
})();
