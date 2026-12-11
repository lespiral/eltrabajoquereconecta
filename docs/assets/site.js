/* Menú del mòbil. El contingut no en depèn: sense JavaScript tot es veu igual (el menú es mostra obert a l'escriptori). */
(function () {
  var b = document.querySelector(".menu-btn"), m = document.getElementById("menu");
  if (!b || !m) return;
  b.addEventListener("click", function () {
    var open = m.classList.toggle("is-open");
    b.setAttribute("aria-expanded", open ? "true" : "false");
    b.setAttribute("aria-label", b.getAttribute(open ? "data-label-close" : "data-label-open"));
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && m.classList.contains("is-open")) { b.click(); b.focus(); }
  });
})();

/* Revelat: la serp i els títols (.rs[data-rs]) reben .is-in una sola vegada quan entren a la pantalla (doc 91). */
(function () {
  var els = [].slice.call(document.querySelectorAll("[data-rs]"));
  if (!els.length) return;
  function show(e) { e.classList.add("is-in"); }
  if (!("IntersectionObserver" in window)) { els.forEach(show); return; }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (en) {
      if (!en.isIntersecting) return;
      if (en.intersectionRatio >= 0.3 || en.intersectionRect.height >= window.innerHeight * 0.4) { show(en.target); io.unobserve(en.target); }
    });
  }, { threshold: [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.75, 1] });
  els.forEach(function (e) { io.observe(e); });
})();

/* Infografia animada de Caminos (doc 91, secció 5): una bola recorre el camí i va encenent els 7 passos; el botó de pausa
   (WCAG 2.2.2) i el clic en un pas aturen l'animació i obren el núvol. Amb «reduir moviment»: tot encès, sense bola ni bucle. */
(function () {
  var mq = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : { matches: false };
  var canBall = !!(window.CSS && CSS.supports && CSS.supports("offset-path", 'path("M0 0")'));
  var STEP = 2700;
  [].forEach.call(document.querySelectorAll("[data-cam]"), function (root) {
    var fig = root.parentNode;
    var nodes = [].slice.call(root.querySelectorAll(".cam-node")), pops = [].slice.call(root.querySelectorAll(".cam-pop"));
    var done = root.querySelector(".cam__done"), ball = root.querySelector(".cam__ball"), dot = root.querySelector(".cam__dot");
    var pause = fig.querySelector(".cam__pause"), status = fig.querySelector(".cam__status");
    var N = nodes.length, cur = 0, openAt = -1, paused = false, timer = null, visible = false;
    if (!canBall) root.classList.add("cam--noball");

    function names(i) { return nodes[i].querySelector(".cam-node__l").textContent.trim(); }
    function say(i) { if (status) status.textContent = status.getAttribute("data-fmt").replace("{n}", i + 1).replace("{name}", names(i)); }
    function paint(i) {
      cur = i;
      nodes.forEach(function (n, k) { n.classList.toggle("is-on", k <= i); n.classList.toggle("is-cur", k === i); });
      done.style.strokeDashoffset = String(1000 * (1 - i / (N - 1)));
      ball.style.offsetDistance = (i / (N - 1) * 100) + "%";
      dot.style.fill = nodes[i].getAttribute("data-c");
      say(i);
    }
    function staticMode() {
      root.classList.add("cam--static"); stop();
      nodes.forEach(function (n) { n.classList.add("is-on"); n.classList.remove("is-cur"); });
      done.style.strokeDashoffset = "0";
    }
    function motionMode() {
      root.classList.remove("cam--static");
      paused = false; setPauseUi();
      instant(function () { paint(0); });
      if (visible) start();
    }
    function instant(fn) {
      root.classList.add("cam--reset"); fn(); void root.offsetWidth; root.classList.remove("cam--reset");
    }
    function setPauseUi() {
      if (!pause) return;
      pause.setAttribute("aria-pressed", paused ? "true" : "false");
      pause.textContent = pause.getAttribute(paused ? "data-resume" : "data-pause");
      if (status) status.setAttribute("aria-live", paused ? "polite" : "off");
    }
    function tick() {
      if (cur < N - 1) { root.style.setProperty("--d", "1.3s"); paint(cur + 1); }
      else { instant(function () { root.style.setProperty("--d", "0s"); paint(0); }); }
    }
    function start() { if (timer || paused || mq.matches) return; timer = setInterval(tick, STEP); }
    function stop() { if (timer) { clearInterval(timer); timer = null; } }
    function userPause() { paused = true; stop(); setPauseUi(); }
    function closeCloud(focusNode) {
      var was = openAt; openAt = -1;
      pops.forEach(function (p) { p.hidden = true; });
      nodes.forEach(function (n) { n.setAttribute("aria-pressed", "false"); });
      if (focusNode && was > -1) nodes[was].focus();
    }
    function openCloud(i, focusIn) {
      openAt = i;
      pops.forEach(function (p, k) { p.hidden = k !== i; });
      nodes.forEach(function (n, k) { n.setAttribute("aria-pressed", k === i ? "true" : "false"); });
      if (!mq.matches) { userPause(); root.style.setProperty("--d", "0s"); paint(i); }
      if (focusIn) {
        var b = pops[i].querySelector(focusIn === "prev" ? ".cam-prev:not(:disabled)" : ".cam-next:not(:disabled)") || pops[i].querySelector(".cam-nav:not(:disabled)");
        if (b) b.focus();
      }
    }
    nodes.forEach(function (n, i) {
      n.addEventListener("click", function () { if (openAt === i) closeCloud(false); else openCloud(i); });
    });
    pops.forEach(function (p, i) {
      p.querySelector(".cam-cloud__x").addEventListener("click", function () { closeCloud(true); });
      p.querySelector(".cam-prev").addEventListener("click", function () { if (i > 0) openCloud(i - 1, "prev"); });
      p.querySelector(".cam-next").addEventListener("click", function () { if (i < N - 1) openCloud(i + 1, "next"); });
    });
    root.addEventListener("keydown", function (e) { if (e.key === "Escape" && openAt > -1) { e.stopPropagation(); closeCloud(true); } });
    document.addEventListener("click", function (e) { if (openAt > -1 && !root.contains(e.target)) closeCloud(false); });
    if (pause) pause.addEventListener("click", function () {
      paused = !paused; setPauseUi();
      if (paused) stop(); else start();
    });
    if (mq.addEventListener) mq.addEventListener("change", function () { if (mq.matches) staticMode(); else motionMode(); });
    document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); else if (visible) start(); });
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) {
        visible = es[0].isIntersecting;
        if (visible) start(); else stop();
      }, { threshold: 0.25 }).observe(root);
    } else { visible = true; start(); }
    setPauseUi();
    if (mq.matches) staticMode(); else paint(0);
  });
})();

/* Carrusels de Recursos: la pista es pot desplaçar amb el dit o el teclat; les fletxes avancen una targeta. */
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  [].forEach.call(document.querySelectorAll("[data-car]"), function (c) {
    var view = c.querySelector(".car__view"), track = c.querySelector(".car__track"), prev = c.querySelector(".car__prev"), next = c.querySelector(".car__next");
    if (!view || !prev || !next) return;
    function step() {
      var cs = getComputedStyle(track), gap = parseFloat(cs.columnGap || cs.gap) || 24;
      return track.children[0].getBoundingClientRect().width + gap;
    }
    function upd() {
      prev.disabled = view.scrollLeft <= 2;
      next.disabled = view.scrollLeft + view.clientWidth >= view.scrollWidth - 2;
    }
    prev.addEventListener("click", function () { view.scrollBy({ left: -step(), behavior: reduce ? "auto" : "smooth" }); });
    next.addEventListener("click", function () { view.scrollBy({ left: step(), behavior: reduce ? "auto" : "smooth" }); });
    view.addEventListener("scroll", upd, { passive: true });
    window.addEventListener("resize", upd);
    upd();
  });
})();
