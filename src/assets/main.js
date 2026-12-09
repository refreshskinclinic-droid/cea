// Language + asset base for /en/ pages
var CEA_EN = document.documentElement.lang === 'en';
var CEA_BASE = document.documentElement.getAttribute('data-base') || '';
(function () {
  document.documentElement.classList.remove('no-js');

  // Mobile menu
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? (CEA_EN ? 'Close menu' : 'Цэс хаах') : (CEA_EN ? 'Open menu' : 'Цэс нээх'));
      document.body.style.overflow = open ? 'hidden' : '';
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      }
    });
  }

  // Submenu toggles
  document.querySelectorAll('.sub-toggle').forEach(function (b) {
    b.addEventListener('click', function (e) {
      e.stopPropagation();
      var g = b.closest('.nav-group');
      var open = g.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.nav-group')) document.querySelectorAll('.nav-group.open').forEach(function (g) {
      if (window.innerWidth > 1560) { g.classList.remove('open'); g.querySelector('.sub-toggle').setAttribute('aria-expanded', 'false'); }
    });
  });

  // Hide images that fail to load, so the brand-colour background shows instead
  document.querySelectorAll('img[data-fallback]').forEach(function (img) {
    function hide() { img.style.display = 'none'; }
    if (img.complete && img.naturalWidth === 0) hide();
    img.addEventListener('error', hide);
  });
  document.querySelectorAll('video[data-fallback]').forEach(function (v) {
    v.addEventListener('error', function () { v.remove(); }, true);
    var src = v.querySelector('source');
    if (src) src.addEventListener('error', function () { v.remove(); });
  });

  // Reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // News filter
  var filters = document.querySelectorAll('.filter');
  filters.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var cat = btn.getAttribute('data-cat');
      filters.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      document.querySelectorAll('[data-news-cat]').forEach(function (card) {
        card.hidden = !(cat === 'all' || card.getAttribute('data-news-cat') === cat);
      });
    });
  });

  // Forms: until a form backend is connected, open the visitor's mail app with the message filled in.
  document.querySelectorAll('form[data-mailto]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var status = form.querySelector('.form-status');
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }
      var data = new FormData(form);
      var subject = data.get('subject') || form.getAttribute('data-subject') || (CEA_EN ? 'Website enquiry' : 'Вэбсайтаас ирсэн хүсэлт');
      var lines = [];
      data.forEach(function (val, key) {
        if (key !== 'subject' && val) lines.push(form.querySelector('[name="' + key + '"]').getAttribute('data-label') + ': ' + val);
      });
      var href = 'mailto:' + form.getAttribute('data-mailto') +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(lines.join('\n'));
      window.location.href = href;
      if (status) {
        status.className = 'form-status ok';
        status.textContent = CEA_EN ? (form.id === 'apply-form' ? 'Your email app has opened with your application. Please attach your CV and send it. If it did not open, write to info@cea.mn.' : 'Your email app will open. If it does not, please write to info@cea.mn.') : (form.id === 'apply-form' ? 'Таны и-мэйл програм анкеттай нээгдлээ. CV-гээ хавсаргаад илгээнэ үү. Нээгдэхгүй бол info@cea.mn хаяг руу шууд бичнэ үү.' : 'Таны и-мэйл програм нээгдэнэ. Нээгдэхгүй бол info@cea.mn хаяг руу шууд бичнэ үү.');
      }
    });
  });

  // Job "apply" buttons preselect the position
  document.querySelectorAll('[data-apply]').forEach(function (a) {
    a.addEventListener('click', function () {
      var sel = document.getElementById('a-pos');
      if (sel) sel.value = (a.getAttribute('data-apply-prefix') || 'Ажлын анкет: ') + a.getAttribute('data-apply');
    });
  });

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();

// Header: solid background after scrolling
(function () {
  var h = document.querySelector('.site-header');
  if (!h) return;
  function upd() { h.classList.toggle('solid', window.scrollY > 40); }
  upd(); window.addEventListener('scroll', upd, { passive: true });
})();

// Hero slider with progress bars
(function () {
  var hero = document.querySelector('[data-slider]');
  if (!hero) return;
  var slides = hero.querySelectorAll('.slide');
  var tabs = hero.querySelectorAll('.slide-tab');
  var play = hero.querySelector('.hero-play');
  var DUR = 7000, i = 0, timer = null, paused = false;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  hero.style.setProperty('--dur', DUR / 1000 + 's');
  function show(n) {
    i = (n + slides.length) % slides.length;
    slides.forEach(function (s, k) {
      var on = k === i;
      s.classList.toggle('active', on);
      s.setAttribute('aria-hidden', on ? 'false' : 'true');
      s.querySelectorAll('a').forEach(function (a) { on ? a.removeAttribute('tabindex') : a.setAttribute('tabindex', '-1'); });
    });
    document.dispatchEvent(new CustomEvent('slidechange', { detail: slides[i] }));
    tabs.forEach(function (t, k) {
      t.classList.remove('active'); void t.offsetWidth;
      if (k === i) { t.classList.add('active'); t.setAttribute('aria-current', 'true'); } else t.removeAttribute('aria-current');
    });
    schedule();
  }
  function schedule() {
    clearTimeout(timer);
    if (!paused) timer = setTimeout(function () { show(i + 1); }, DUR);
  }
  tabs.forEach(function (t) { t.addEventListener('click', function () { show(+t.getAttribute('data-slide')); }); });
  function setPaused(p) {
    paused = p;
    hero.classList.toggle('paused', p);
    if (play) {
      play.setAttribute('aria-pressed', p ? 'true' : 'false');
      play.setAttribute('aria-label', p ? (CEA_EN ? 'Play slideshow' : 'Слайдыг үргэлжлүүлэх') : (CEA_EN ? 'Pause slideshow' : 'Слайдыг зогсоох'));
      play.querySelector('.i-pause').style.display = p ? 'none' : '';
      play.querySelector('.i-play').style.display = p ? '' : 'none';
    }
    var v = hero.querySelector('video');
    if (v) { try { p ? v.pause() : v.play(); } catch (e) {} }
    p ? clearTimeout(timer) : show(i);
  }
  if (play) play.addEventListener('click', function () { setPaused(!paused); });
  if (reduce) setPaused(true); else schedule();
})();

// Word-by-word blur reveal
(function () {
  var els = document.querySelectorAll('.words');
  els.forEach(function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.setAttribute('aria-label', el.textContent.trim());
    el.innerHTML = words.map(function (w, i) {
      return '<span class="w" aria-hidden="true" style="transition-delay:' + (i * 0.09).toFixed(2) + 's">' + w + '</span>';
    }).join(' ');
  });
  var standalone = Array.prototype.filter.call(els, function (el) { return !el.closest('.slide'); });
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.3 });
    standalone.forEach(function (el) { io.observe(el); });
  } else standalone.forEach(function (el) { el.classList.add('in'); });
  var first = document.querySelector('.slide.active .words');
  if (first) setTimeout(function () { first.classList.add('in'); }, 150);
  document.addEventListener('slidechange', function (e) {
    document.querySelectorAll('.slide .words').forEach(function (w) { w.classList.remove('in'); });
    var w = e.detail && e.detail.querySelector('.words');
    if (w) setTimeout(function () { w.classList.add('in'); }, 60);
  });
})();

// Globe: real countries (d3-geo + world-atlas) with Mongolian names; falls back to a dotted sphere
(function () {
  var c = document.getElementById('globe');
  if (!c || !c.getContext) return;
  var ctx = c.getContext('2d');
  var wrap = c.parentNode;
  var tip = document.createElement('div');
  tip.className = 'globe-tip';
  tip.setAttribute('aria-hidden', 'true');
  wrap.appendChild(tip);
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var dpr = Math.min(window.devicePixelRatio || 1, 2), size = 0;
  function resize() { size = c.clientWidth; c.width = size * dpr; c.height = size * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
  resize();
  var visible = false, onFrame = null;
  new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) start(); }).observe(c);
  var running = false;
  function start() {
    if (running || !onFrame) return;
    running = true;
    var last = performance.now();
    (function tick(t) {
      if (!visible) { running = false; return; }
      onFrame(t, Math.min((t - last) / 1000, 0.05)); last = t;
      if (reduce) { running = false; return; }
      requestAnimationFrame(tick);
    })(last);
  }
  function loadScript(src) {
    return new Promise(function (res, rej) { var s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = rej; document.head.appendChild(s); });
  }
  var TSETSII = [105.6, 43.7]; // Tsogttsetsii, Umnugovi (approx.)

  function countriesGlobe(topo) {
    var feats = topojson.feature(topo, topo.objects.countries).features;
    var borders = topojson.mesh(topo, topo.objects.countries, function (a, b) { return a !== b; });
    var coast = topojson.mesh(topo, topo.objects.countries, function (a, b) { return a === b; });
    var home = feats.filter(function (f) { return f.properties.home; })[0];
    var proj = d3.geoOrthographic().clipAngle(90).precision(0.6);
    var path = d3.geoPath(proj, ctx);
    var grat = d3.geoGraticule10();
    var rot = [-TSETSII[0] - 50, -28, 0], hover = null, dragging = null, idleUntil = 0;
    c.style.cursor = 'grab';
    c.style.touchAction = 'pan-y';
    function draw(t) {
      var R = size * 0.47;
      proj.scale(R).translate([size / 2, size / 2]).rotate(rot);
      ctx.clearRect(0, 0, size, size);
      var g = ctx.createRadialGradient(size / 2 - R * 0.35, size / 2 - R * 0.35, R * 0.1, size / 2, size / 2, R);
      g.addColorStop(0, '#16424b'); g.addColorStop(1, '#06141a');
      ctx.beginPath(); path({ type: 'Sphere' }); ctx.fillStyle = g; ctx.fill();
      ctx.beginPath(); path(grat); ctx.strokeStyle = 'rgba(142,211,217,.08)'; ctx.lineWidth = 0.6; ctx.stroke();
      for (var i = 0; i < feats.length; i++) {
        var f = feats[i];
        ctx.beginPath(); path(f);
        ctx.fillStyle = f === home ? 'rgba(200,243,29,.9)' : (f === hover ? '#3f7e89' : '#21515b');
        ctx.fill();
      }
      ctx.beginPath(); path(coast); ctx.strokeStyle = 'rgba(214,236,240,.75)'; ctx.lineWidth = 1; ctx.stroke();
      ctx.beginPath(); path(borders); ctx.strokeStyle = 'rgba(214,236,240,.55)'; ctx.lineWidth = 0.8; ctx.setLineDash([3, 2]); ctx.stroke(); ctx.setLineDash([]);
      if (hover && hover !== home) { ctx.beginPath(); path(hover); ctx.strokeStyle = '#C8F31D'; ctx.lineWidth = 1.2; ctx.stroke(); }
      ctx.beginPath(); path({ type: 'Sphere' }); ctx.strokeStyle = 'rgba(142,211,217,.35)'; ctx.lineWidth = 1; ctx.stroke();
      // Tsetsii wind farm marker
      var visibleMark = d3.geoDistance(TSETSII, [-rot[0], -rot[1]]) < Math.PI / 2;
      if (visibleMark) {
        var p = proj(TSETSII), pulse = (t / 1600) % 1;
        ctx.strokeStyle = 'rgba(255,255,255,' + (1 - pulse).toFixed(2) + ')'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(p[0], p[1], 5 + pulse * 20, 0, Math.PI * 2); ctx.stroke();
        ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(p[0], p[1], 4.5, 0, Math.PI * 2); ctx.fill();
        ctx.font = '600 13px Inter, sans-serif'; ctx.fillStyle = '#fff';
        var rt = p[0] > size * 0.62; ctx.textAlign = rt ? 'right' : 'left';
        ctx.fillText(CEA_EN ? 'Tsetsii Wind Farm' : 'Цэций салхин парк', p[0] + (rt ? -12 : 12), p[1] + 4); ctx.textAlign = 'left';
      }
    }
    onFrame = function (t, dt) {
      if (!dragging && t > idleUntil && !reduce) rot[0] += dt * 5;
      draw(t);
    };
    function placeTip(hit) {
      var cr = c.getBoundingClientRect(), wr = wrap.getBoundingClientRect();
      tip.style.left = (cr.left - wr.left + hit.x) + 'px';
      tip.style.top = (cr.top - wr.top + hit.y) + 'px';
      tip.classList.add('on');
    }
    function pick(e) {
      var r = c.getBoundingClientRect();
      var x = e.clientX - r.left, y = e.clientY - r.top;
      var ll = proj.invert([x, y]);
      if (!ll || d3.geoDistance(ll, [-rot[0], -rot[1]]) > Math.PI / 2) return null;
      for (var i = 0; i < feats.length; i++) if (d3.geoContains(feats[i], ll)) return { f: feats[i], x: x, y: y };
      return null;
    }
    c.addEventListener('pointermove', function (e) {
      if (dragging) {
        var k = 75 / (size * 0.47);
        rot[0] = dragging.r0 + (e.clientX - dragging.x) * k * 1.4;
        rot[1] = Math.max(-70, Math.min(70, dragging.r1 - (e.clientY - dragging.y) * k * 1.4));
        if (reduce) draw(performance.now());
        return;
      }
      var hit = pick(e);
      hover = hit ? hit.f : null;
      if (hit && hit.f.properties.name) {
        tip.textContent = (CEA_EN && hit.f.properties.en) || hit.f.properties.name;
        placeTip(hit);
      } else tip.classList.remove('on');
      if (reduce) draw(performance.now());
    });
    c.addEventListener('pointerleave', function () { hover = null; tip.classList.remove('on'); });
    c.addEventListener('pointerdown', function (e) {
      if (e.pointerType === 'touch') { var hit = pick(e); hover = hit ? hit.f : null; if (hit) { tip.textContent = (CEA_EN && hit.f.properties.en) || hit.f.properties.name; placeTip(hit); } }
      dragging = { x: e.clientX, y: e.clientY, r0: rot[0], r1: rot[1] };
      c.style.cursor = 'grabbing';
      try { c.setPointerCapture(e.pointerId); } catch (err) {}
    });
    function end() { if (dragging) { dragging = null; idleUntil = performance.now() + 2500; c.style.cursor = 'grab'; } }
    c.addEventListener('pointerup', end); c.addEventListener('pointercancel', end);
    window.addEventListener('resize', function () { resize(); draw(performance.now()); });
    draw(0);
    start();
  }

  function dottedGlobe() {
    var N = 1400, pts = [], golden = Math.PI * (3 - Math.sqrt(5));
    for (var i = 0; i < N; i++) {
      var y = 1 - (i / (N - 1)) * 2, r = Math.sqrt(1 - y * y), th = golden * i;
      pts.push([Math.cos(th) * r, y, Math.sin(th) * r]);
    }
    var lat = 46 * Math.PI / 180, lon = 105 * Math.PI / 180;
    var mn = [Math.cos(lat) * Math.cos(lon), Math.sin(lat), Math.cos(lat) * Math.sin(lon)];
    var tilt = 0.45, rot = Math.PI / 2 - lon - 0.5;
    function rotPt(p, a) {
      var x = p[0] * Math.cos(a) - p[2] * Math.sin(a), z = p[0] * Math.sin(a) + p[2] * Math.cos(a), y = p[1];
      return [x, y * Math.cos(tilt) - z * Math.sin(tilt), y * Math.sin(tilt) + z * Math.cos(tilt)];
    }
    function draw(t) {
      var R = size * 0.46, cx = size / 2, cy = size / 2;
      ctx.clearRect(0, 0, size, size);
      var g = ctx.createRadialGradient(cx - R * 0.3, cy - R * 0.3, R * 0.1, cx, cy, R);
      g.addColorStop(0, '#163a42'); g.addColorStop(1, '#071519');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.fill();
      for (var i = 0; i < N; i++) {
        var q = rotPt(pts[i], rot);
        if (q[2] < 0) continue;
        ctx.fillStyle = 'rgba(201,214,218,' + (0.15 + q[2] * 0.75).toFixed(2) + ')';
        ctx.beginPath(); ctx.arc(cx + q[0] * R, cy - q[1] * R, 0.6 + q[2] * 1.1, 0, Math.PI * 2); ctx.fill();
      }
      var m = rotPt(mn, rot);
      if (m[2] > 0) {
        var mx = cx + m[0] * R, my = cy - m[1] * R, pulse = (t / 1600) % 1;
        ctx.strokeStyle = 'rgba(200,243,29,' + (1 - pulse).toFixed(2) + ')';
        ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(mx, my, 6 + pulse * 22, 0, Math.PI * 2); ctx.stroke();
        ctx.fillStyle = '#C8F31D'; ctx.beginPath(); ctx.arc(mx, my, 6, 0, Math.PI * 2); ctx.fill();
        ctx.font = '600 13px Inter, sans-serif'; ctx.fillStyle = '#fff'; ctx.fillText(CEA_EN ? 'Tsetsii, Mongolia' : 'Цэций, Монгол', mx + 14, my - 10);
      }
    }
    onFrame = function (t, dt) { if (!reduce) rot += dt * 0.12; draw(t); };
    window.addEventListener('resize', function () { resize(); draw(performance.now()); });
    draw(0);
    start();
  }

  Promise.all([
    fetch(CEA_BASE + 'assets/countries.json').then(function (r) { if (!r.ok) throw new Error('no map'); return r.json(); }),
    loadScript(CEA_BASE + 'assets/vendor/d3-array.min.js').then(function () { return loadScript(CEA_BASE + 'assets/vendor/d3-geo.min.js'); }),
    loadScript(CEA_BASE + 'assets/vendor/topojson-client.min.js')
  ]).then(function (res) {
    if (!window.d3 || !d3.geoOrthographic || !window.topojson) throw new Error('libs');
    countriesGlobe(res[0]);
  }).catch(dottedGlobe);
})();
