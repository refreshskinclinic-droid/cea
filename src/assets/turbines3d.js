/* Home hero: sunset photo (turbines removed) + 3D silhouette wind turbines that spin, with depth parallax.
   Without WebGL the original photo (with its own turbines) stays visible. three.js r128. */
(function () {
  var hero = document.querySelector('.hero');
  var host = hero && hero.querySelector('.hero-media');
  var photo = host && host.querySelector('.hero-photo');
  if (!host || !photo || typeof THREE === 'undefined') return;

  // Photo geometry: horizon line of hero.jpg (1080x718) is at y = 670
  var IMG_W = 1080, IMG_H = 718, HORIZON = 670, BLEED = 24;

  var canvas = document.createElement('canvas');
  canvas.className = 'hero-3d';
  canvas.setAttribute('aria-hidden', 'true');
  var renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true });
  } catch (e) { return; }
  if (!renderer.getContext()) return;

  // Swap to the cleaned photo only once it has loaded, so turbines never vanish without replacements
  var clean = new Image();
  clean.onload = function () {
    host.appendChild(canvas);
    host.classList.add('has-3d');
    start();
  };
  clean.src = (document.documentElement.getAttribute('data-base') || '') + 'images/hero-clean.jpg';

  function start() {
    var isMobile = window.innerWidth < 720;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

    var scene = new THREE.Scene();
    var camera = new THREE.PerspectiveCamera(38, 1, 0.1, 1000);
    var EYE = 1.6;

    var near = new THREE.MeshBasicMaterial({ color: 0x06080d });
    var far = new THREE.MeshBasicMaterial({ color: 0x0d1018 });
    var lightMat = new THREE.MeshBasicMaterial({ color: 0xff2a1a, transparent: true, opacity: 1 });

    // Turbine geometry (≈ Vestas V110: 80 m tower, 55 m blades → 1 unit ≈ 10 m)
    var towerGeo = new THREE.CylinderGeometry(0.13, 0.27, 8, 16);
    towerGeo.translate(0, 4, 0);
    var nacelleGeo = new THREE.BoxGeometry(0.45, 0.42, 1.25);
    nacelleGeo.translate(0, 0, -0.25);
    var hubGeo = new THREE.SphereGeometry(0.2, 16, 12);
    hubGeo.scale(1, 1, 1.6);
    var lampGeo = new THREE.SphereGeometry(0.07, 8, 6);

    var shape = new THREE.Shape();
    shape.moveTo(-0.08, 0);
    shape.bezierCurveTo(-0.26, 0.5, -0.22, 1.4, -0.12, 2.6);
    shape.lineTo(-0.02, 5.4);
    shape.lineTo(0.03, 5.4);
    shape.bezierCurveTo(0.1, 3, 0.13, 0.9, 0.08, 0);
    shape.lineTo(-0.08, 0);
    var bladeGeo = new THREE.ExtrudeGeometry(shape, { depth: 0.05, bevelEnabled: false, curveSegments: 12 });
    bladeGeo.translate(0, 0.14, -0.025);

    function makeTurbine(mat, lamp) {
      var t = new THREE.Group();
      t.add(new THREE.Mesh(towerGeo, mat));
      var head = new THREE.Group();
      head.position.y = 8.15;
      head.add(new THREE.Mesh(nacelleGeo, mat));
      var rotor = new THREE.Group();
      rotor.position.z = 0.5;
      rotor.add(new THREE.Mesh(hubGeo, mat));
      for (var b = 0; b < 3; b++) {
        var pivot = new THREE.Group();
        pivot.rotation.z = (b * Math.PI * 2) / 3;
        var blade = new THREE.Mesh(bladeGeo, mat);
        blade.rotation.y = 0.18; // blade pitch, gives real 3D twist when the rotor turns
        pivot.add(blade);
        rotor.add(pivot);
      }
      head.add(rotor);
      var light = null;
      if (lamp) {
        light = new THREE.Mesh(lampGeo, lightMat);
        light.position.set(0, 0.3, -0.6);
        head.add(light);
      }
      t.add(head);
      t.userData = { rotor: rotor, head: head };
      return t;
    }

    // Layout in screen fractions so the composition holds at every aspect ratio:
    // [x position 0..1, distance, yaw]
    var layout = isMobile
      ? [[0.66, 30, 0.5], [0.86, 70, 0.55], [0.95, 120, 0.55], [0.2, 150, 0.5], [0.42, 210, 0.5]]
      : [[0.69, 28, 0.5], [0.79, 58, 0.55], [0.855, 88, 0.55], [0.895, 118, 0.55], [0.925, 150, 0.55],
         [0.948, 185, 0.55], [0.08, 175, 0.45], [0.36, 230, 0.5], [0.55, 200, 0.5]];

    var turbines = layout.map(function (l, i) {
      var t = makeTurbine(i < 3 ? near : far, i < 4);
      t.userData.frac = l[0];
      t.userData.dist = l[1];
      t.rotation.y = l[2];
      t.userData.speed = 0.62 + ((i * 37) % 10) / 40;
      t.userData.rotor.rotation.z = i * 1.3;
      scene.add(t);
      return t;
    });

    var W = 0, H = 0, horizonNdc = 0;
    function layoutScene() {
      W = host.clientWidth; H = host.clientHeight;
      if (!W || !H) return;
      renderer.setSize(W, H, false);
      camera.aspect = W / H;
      camera.fov = camera.aspect < 0.9 ? 52 : 38;
      camera.updateProjectionMatrix();
      // Where the photo's horizon lands on screen (photo is background-size: cover, bottom-aligned, with bleed)
      var bw = W + BLEED * 2, bh = H + BLEED * 2;
      var s = Math.max(bw / IMG_W, bh / IMG_H);
      var horizonY = -BLEED + (bh - IMG_H * s) + HORIZON * s;
      horizonNdc = 1 - (2 * horizonY) / H;
      applyHorizon();
      var tanV = Math.tan((camera.fov * Math.PI) / 360), tanH = tanV * camera.aspect;
      turbines.forEach(function (t) {
        var d = t.userData.dist;
        t.position.set((2 * t.userData.frac - 1) * tanH * d, 0, -d);
      });
    }
    // Shift the projection so a level camera's horizon sits exactly on the photo's horizon
    function applyHorizon() {
      camera.projectionMatrix.elements[9] = -horizonNdc;
      camera.projectionMatrixInverse.copy(camera.projectionMatrix).invert();
    }
    window.addEventListener('resize', layoutScene);
    layoutScene();

    var mx = 0, my = 0, tx = 0, ty = 0;
    if (!isMobile) {
      window.addEventListener('pointermove', function (e) {
        tx = e.clientX / window.innerWidth - 0.5;
        ty = e.clientY / window.innerHeight - 0.5;
      }, { passive: true });
    }

    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var visible = true, running = false, last = performance.now(), t0 = last;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) loop(); }).observe(hero);
    }

    function frame(now) {
      var dt = Math.min((now - last) / 1000, 0.05);
      last = now;
      var time = (now - t0) / 1000;
      var spin = !hero.classList.contains('paused') && !reduce;
      if (spin) turbines.forEach(function (t) { t.userData.rotor.rotation.z -= t.userData.speed * dt; });
      lightMat.opacity = (Math.floor(time * 1.1) % 2) ? 1 : 0.15; // aviation light blink
      mx += (tx - mx) * 0.05; my += (ty - my) * 0.05;
      var drift = reduce ? 0 : Math.sin(time * 0.08);
      // Camera slides sideways: near turbines move more than far ones → depth
      camera.position.set(drift * 1.4 + mx * 2.4, EYE - my * 0.5, 0);
      camera.rotation.set(0, 0, 0);
      camera.updateMatrixWorld();
      applyHorizon();
      // Photo is "at infinity": it shifts only slightly
      photo.style.transform = 'translate3d(' + (-(drift * 4 + mx * 10)).toFixed(2) + 'px,' + (my * 6).toFixed(2) + 'px,0)';
      renderer.render(scene, camera);
    }
    function loop() {
      if (running) return;
      running = true;
      last = performance.now();
      (function tick(now) {
        if (!visible || document.hidden) { running = false; return; }
        frame(now);
        if (reduce) { running = false; return; }
        requestAnimationFrame(tick);
      })(performance.now());
    }
    document.addEventListener('visibilitychange', function () { if (!document.hidden) loop(); });
    loop();
  }
})();
