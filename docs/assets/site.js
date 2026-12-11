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

/* Infografia clicable de Caminos: un núvol obert alhora; el camí recorregut i el caminant avancen fins al pas triat. */
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  [].forEach.call(document.querySelectorAll("[data-cam]"), function (root) {
    var nodes = [].slice.call(root.querySelectorAll(".cam-node")), pops = [].slice.call(root.querySelectorAll(".cam-pop"));
    var done = root.querySelector(".cam__done"), walker = root.querySelector(".cam__walker"), cur = -1;
    function place(i) {
      done.style.strokeDashoffset = String(1 - i / (nodes.length - 1));
      walker.style.transform = "translate(" + (i % 2 ? 480 : 120) + "px," + (60 + 105 * i) + "px)";
    }
    function close(focusNode) {
      var was = cur;
      cur = -1;
      pops.forEach(function (p) { p.hidden = true; });
      nodes.forEach(function (n) { n.setAttribute("aria-pressed", "false"); });
      if (focusNode && was > -1) nodes[was].focus();
    }
    function open(i, focusIn) {
      cur = i;
      pops.forEach(function (p, k) { p.hidden = k !== i; });
      nodes.forEach(function (n, k) { n.setAttribute("aria-pressed", k === i ? "true" : "false"); });
      place(i);
      if (focusIn) {
        var b = pops[i].querySelector(focusIn === "prev" ? ".cam-prev:not(:disabled)" : ".cam-next:not(:disabled)") || pops[i].querySelector(".cam-nav:not(:disabled)");
        if (b) b.focus();
      }
    }
    nodes.forEach(function (n, i) {
      n.addEventListener("click", function () { if (cur === i) close(false); else open(i); });
    });
    pops.forEach(function (p, i) {
      p.querySelector(".cam-cloud__x").addEventListener("click", function () { close(true); });
      p.querySelector(".cam-prev").addEventListener("click", function () { if (i > 0) open(i - 1, "prev"); });
      p.querySelector(".cam-next").addEventListener("click", function () { if (i < pops.length - 1) open(i + 1, "next"); });
    });
    root.addEventListener("keydown", function (e) { if (e.key === "Escape" && cur > -1) { e.stopPropagation(); close(true); } });
    document.addEventListener("click", function (e) { if (cur > -1 && !root.contains(e.target)) close(false); });
    if (reduce) { done.style.transition = "none"; walker.style.transition = "none"; }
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
