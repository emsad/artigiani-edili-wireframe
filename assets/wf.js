// Wireframe Artigiani Edili: interazioni
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // conteggio elementi mancanti / da confermare nella pagina
  var c = document.querySelector('[data-cnt]');
  if (c) {
    var miss = document.querySelectorAll('main .ph.miss, main .phone.miss, main .ba.miss, main .hyp, main .rev.miss').length;
    var tbc = document.querySelectorAll('main .tbc, main .ph.redo').length;
    c.textContent = 'In questa pagina: ' + miss + ' cose mancanti in rosso · ' + tbc + ' da confermare in arancione';
  }

  // comparsa allo scorrimento + numeri che contano
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add('in'); io.unobserve(e.target);
      if (e.target.dataset.count) count(e.target);
    });
  }, { threshold: .2 });
  document.querySelectorAll('.rv,[data-count]').forEach(function (el) { io.observe(el); });
  function count(el) {
    var to = +el.dataset.count, suf = el.dataset.suf || '', t0 = null, dur = reduce ? 0 : 1600;
    function st(t) { if (!t0) t0 = t; var p = dur ? Math.min((t - t0) / dur, 1) : 1; el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))) + suf; if (p < 1) requestAnimationFrame(st); }
    requestAnimationFrame(st);
  }

  // prima e dopo
  document.querySelectorAll('.ba input').forEach(function (r) {
    var b = r.closest('.ba');
    r.addEventListener('input', function () { b.style.setProperty('--p', r.value + '%'); });
  });
  // piccolo movimento iniziale per far capire che si trascina
  if (!reduce) {
    var bio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return; bio.unobserve(e.target);
        var b = e.target, v = 50, d = 1, n = 0;
        var t = setInterval(function () { v += d * 2; if (v > 70 || v < 30) d *= -1; if (v === 50 && ++n > 1) { clearInterval(t); } b.style.setProperty('--p', v + '%'); }, 16);
      });
    }, { threshold: .6 });
    document.querySelectorAll('.ba').forEach(function (b) { bio.observe(b); });
  }

  // caroselli telefoni
  document.querySelectorAll('[data-car]').forEach(function (w) {
    var row = w.querySelector('.phones'), step = function () { var f = row.firstElementChild; return f ? f.getBoundingClientRect().width + 22 : 250; };
    var p = w.querySelector('[data-prev]'), n = w.querySelector('[data-next]');
    if (p) p.addEventListener('click', function () { row.scrollBy({ left: -step(), behavior: 'smooth' }); });
    if (n) n.addEventListener('click', function () { row.scrollBy({ left: step(), behavior: 'smooth' }); });
    row.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') row.scrollBy({ left: step() }); if (e.key === 'ArrowLeft') row.scrollBy({ left: -step() }); });
  });

  // filtri pagina lavori
  var jobs = document.querySelectorAll('.job');
  var fs = { t: 'tutti', c: 'tutte' };
  document.querySelectorAll('[data-f]').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = b.dataset.f; fs[k] = b.dataset.v;
      document.querySelectorAll('[data-f="' + k + '"]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      var lj = document.querySelector('.jobs.lim'); if (lj) { lj.classList.remove('lim'); var mb = document.querySelector('[data-more]'); if (mb) mb.hidden = true; }
      jobs.forEach(function (j) {
        var ok = (fs.t === 'tutti' || j.dataset.t === fs.t) && (fs.c === 'tutte' || j.dataset.c === fs.c);
        j.hidden = !ok;
      });
    });
  });

  var more = document.querySelector('[data-more]');
  if (more) more.addEventListener('click', function () { document.querySelector('.jobs.lim').classList.remove('lim'); more.hidden = true; });

  // menu mobile
  var mt = document.querySelector('.mtoggle'), nav = document.getElementById('mnav');
  if (mt) mt.addEventListener('click', function () { var o = nav.classList.toggle('open'); mt.setAttribute('aria-expanded', o); mt.textContent = o ? 'Chiudi' : 'Menu'; });
  var dds = [].slice.call(document.querySelectorAll('.dd details'));
  document.addEventListener('click', function (e) { dds.forEach(function (d) { if (d.open && !d.contains(e.target)) d.open = false; }); });

  // pulsante fisso dopo l'hero
  var fab = document.querySelector('.fab'), hero = document.querySelector('.hero, .dhero');
  if (fab && hero) new IntersectionObserver(function (e) { fab.classList.toggle('on', !e[0].isIntersecting); }).observe(hero);

  // modulo: nel wireframe porta alla pagina grazie
  document.querySelectorAll('form[data-go]').forEach(function (f) {
    f.addEventListener('submit', function (e) { e.preventDefault(); location.href = f.dataset.go; });
  });

  // modale video simulato
  var m = document.getElementById('vmodal');
  if (!m) return;
  var lab = m.querySelector('.vl'), bar = m.querySelector('.vbar i'), last, tm;
  function openV(b) {
    last = b; lab.textContent = b.dataset.video;
    m.classList.toggle('v', b.dataset.v === '1');
    m.hidden = false; requestAnimationFrame(function () { m.classList.add('on'); });
    m.querySelector('.vclose').focus();
    bar.style.transition = 'none'; bar.style.width = '0';
    requestAnimationFrame(function () { requestAnimationFrame(function () { bar.style.transition = 'width 6s linear'; bar.style.width = '100%'; }); });
    clearTimeout(tm); tm = setTimeout(closeV, 6300);
  }
  function closeV() { if (m.hidden) return; clearTimeout(tm); m.classList.remove('on'); setTimeout(function () { m.hidden = true; if (last) last.focus(); }, 350); }
  document.querySelectorAll('[data-video]').forEach(function (b) { b.addEventListener('click', function () { openV(b); }); });
  m.querySelector('.vclose').addEventListener('click', closeV);
  m.addEventListener('click', function (e) { if (e.target === m) closeV(); });
  addEventListener('keydown', function (e) { if (e.key === 'Escape') closeV(); });
})();

// schede verticali dei lavori
(function () {
  document.querySelectorAll('.vtabs').forEach(function (w) {
    var ts = [].slice.call(w.querySelectorAll('[role=tab]'));
    function sel(t) {
      ts.forEach(function (x) { var on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; document.getElementById(x.getAttribute('aria-controls')).hidden = !on; });
    }
    ts.forEach(function (t, i) {
      t.addEventListener('click', function () { sel(t); });
      t.addEventListener('keydown', function (e) {
        var k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (k) { e.preventDefault(); var n = ts[(i + k + ts.length) % ts.length]; sel(n); n.focus(); }
      });
    });
  });
  // recensioni una alla volta
  document.querySelectorAll('.qs').forEach(function (q) {
    var s = [].slice.call(q.querySelectorAll('.qslide')), i = 0;
    function go(d) { s[i].hidden = true; i = (i + d + s.length) % s.length; s[i].hidden = false; }
    q.querySelector('[data-qprev]').addEventListener('click', function () { go(-1); });
    q.querySelector('[data-qnext]').addEventListener('click', function () { go(1); });
  });
})();
