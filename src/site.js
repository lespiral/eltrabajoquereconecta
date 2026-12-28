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

/* ===== Pràctica guiada "Elegir la vida cuando el mundo tiembla" (doc 96) =====
   Tot el contingut ja és al HTML. Aquest codi només mostra un pas / una pestanya / un estat cada cop i fa funcionar el cronòmetre. */
(function () {
  function qs(r, s) { return r.querySelector(s); }
  function qsa(r, s) { return [].slice.call(r.querySelectorAll(s)); }

  /* Mapa interior: interruptor Piloto automático / Presencia */
  qsa(document, "[data-map]").forEach(function (map) {
    var btns = qsa(map, ".pg-switch__b"), panels = qsa(map, "[data-panel]");
    function show(i) {
      btns.forEach(function (b, k) { b.setAttribute("aria-pressed", k === i ? "true" : "false"); });
      panels.forEach(function (p, k) { p.hidden = k !== i; });
    }
    btns.forEach(function (b, k) { b.addEventListener("click", function () { show(k); }); });
    show(0);
  });

  /* Els tres passos: un cada cop (sense JS es veuen els tres seguits) */
  qsa(document, "[data-stepper]").forEach(function (root) {
    var steps = qsa(root, ".pg-step"), pills = qsa(root, ".pg-pill"), prev = qs(root, "[data-prev]"), next = qs(root, "[data-next]");
    var cur = 0;
    root.classList.add("is-on");
    function go(i, focus) {
      cur = Math.max(0, Math.min(steps.length - 1, i));
      steps.forEach(function (s, k) { s.classList.toggle("is-active", k === cur); });
      pills.forEach(function (p, k) { if (k === cur) p.setAttribute("aria-current", "step"); else p.removeAttribute("aria-current"); });
      prev.disabled = cur === 0;
      next.hidden = cur === steps.length - 1;
      root.classList.toggle("is-last", cur === steps.length - 1);
      if (focus) { var h = qs(steps[cur], "h3"); if (h) h.focus({ preventScroll: false }); }
    }
    pills.forEach(function (p, k) { p.addEventListener("click", function () { go(k, true); }); });
    prev.addEventListener("click", function () { go(cur - 1, true); });
    next.addEventListener("click", function () { go(cur + 1, true); });
    go(0, false);
  });

  /* Les quatre maneres: pestanyes accessibles (fletxes, Inici, Final) */
  qsa(document, "[data-ways]").forEach(function (root) {
    var list = qs(root, "[data-tabs]"), tabs = qsa(root, ".pg-tab"), panels = qsa(root, ".pg-way");
    var sec = root.closest("section"), h = sec && sec.querySelector("h2");
    root.classList.add("is-on");
    list.setAttribute("role", "tablist");
    if (h) list.setAttribute("aria-label", h.textContent);
    tabs.forEach(function (t, k) { t.setAttribute("role", "tab"); panels[k].setAttribute("role", "tabpanel"); panels[k].setAttribute("aria-labelledby", t.id); panels[k].tabIndex = 0; });
    function sel(i, focus) {
      tabs.forEach(function (t, k) { t.setAttribute("aria-selected", k === i ? "true" : "false"); t.tabIndex = k === i ? 0 : -1; panels[k].hidden = k !== i; });
      if (focus) tabs[i].focus();
    }
    tabs.forEach(function (t, k) {
      t.addEventListener("click", function () { sel(k, false); });
      t.addEventListener("keydown", function (e) {
        var n = tabs.length, to = null;
        if (e.key === "ArrowRight" || e.key === "ArrowDown") to = (k + 1) % n;
        else if (e.key === "ArrowLeft" || e.key === "ArrowUp") to = (k + n - 1) % n;
        else if (e.key === "Home") to = 0; else if (e.key === "End") to = n - 1;
        if (to !== null) { e.preventDefault(); sel(to, true); }
      });
    });
    sel(0, false);
  });

  /* Laboratori, model 1: capacitat de presència */
  qsa(document, "[data-presence]").forEach(function (root) {
    var range = qs(root, "[data-range]"), out = qs(root, "[data-out]"), states = qsa(root, ".pg-state");
    var field = qs(root, ".pg-pres__f"), arm = qs(root, ".pg-pres__a"), core = qs(root, ".pg-dose__core"), ring = qs(root, ".pg-dose__ring");
    var circles = qsa(root, ".pg-sp__c"), halo = qs(root, ".pg-sp__h");
    var cuts = root.dataset.cuts ? root.dataset.cuts.split(",").map(Number) : null, fmt = root.dataset.fmt || "";   /* pràctica 3: talls 0-29 / 30-67 / 68-100 i text «N% d'espai» */
    function upd() {
      var v = +range.value, i = cuts ? (v < cuts[0] ? 0 : (v < cuts[1] ? 1 : 2)) : (v < 30 ? 0 : (v <= 70 ? 1 : 2));
      var shown = fmt ? fmt.replace("{n}", v) : v + " %";
      out.textContent = shown;
      range.setAttribute("aria-valuetext", shown + ", " + states[i].getAttribute("data-name"));
      states.forEach(function (s, k) { s.hidden = k !== i; });
      if (circles.length) {   /* pràctica 3: les tres veus se separen del centre i el halo de l'espai creix */
        var d = 6 + v * 0.62;
        circles.forEach(function (c) { c.style.transform = "translate(" + (c.getAttribute("data-ax") * d).toFixed(1) + "px," + (c.getAttribute("data-ay") * d).toFixed(1) + "px)"; });
        if (halo) halo.setAttribute("r", (18 + v * 0.9).toFixed(1));
        return;
      }
      if (core && ring) {   /* pràctica 2: el cercle del cor creix; l'anell (límit) queda fix i s'afluixa quan el cor el desborda */
        core.setAttribute("r", (14 + v * 0.9).toFixed(1));
        ring.setAttribute("stroke-dasharray", i === 0 ? "none" : (i === 1 ? "10 6" : "4 14"));
        ring.setAttribute("stroke-width", i === 2 ? "5" : "8");
        return;
      }
      var f = 34 + v * 0.74;
      field.setAttribute("r", f.toFixed(1));
      arm.setAttribute("r", (f + 6).toFixed(1));
      arm.setAttribute("stroke-width", (16 - v * 0.12).toFixed(1));
      arm.setAttribute("stroke-dasharray", i === 0 ? "none" : (i === 1 ? "10 6" : "4 14"));
    }
    range.addEventListener("input", upd);
    upd();
  });

  /* Laboratori, model 2: el pèndol */
  qsa(document, "[data-pendulum]").forEach(function (root) {
    var btns = qsa(root, ".pg-pb:not([data-auto])"), steps = qsa(root, ".pg-pstep"), fig = qs(root, "[data-pend-fig]"), auto = qs(root, "[data-auto]");
    var pos = 0, timer = null;
    function show(i) {
      pos = i;
      btns.forEach(function (b, k) { b.setAttribute("aria-pressed", k === i ? "true" : "false"); });
      steps.forEach(function (s, k) { s.hidden = k !== i; });
      fig.setAttribute("data-pos", i);
    }
    function stop() {
      if (timer) { clearInterval(timer); timer = null; }
      if (auto) { auto.classList.remove("is-on"); auto.textContent = auto.getAttribute("data-off"); }
    }
    btns.forEach(function (b, k) { b.addEventListener("click", function () { stop(); show(k); }); });
    if (auto) {
      /* "Alternança suau": comença desactivada, canvia de paraula cada 4 s i no s'ofereix amb prefers-reduced-motion: reduce */
      var mq = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
      function rm() { auto.hidden = !!(mq && mq.matches); if (auto.hidden) stop(); }
      rm();
      if (mq && mq.addEventListener) mq.addEventListener("change", rm);
      auto.addEventListener("click", function () {
        if (timer) { stop(); return; }
        auto.classList.add("is-on"); auto.textContent = auto.getAttribute("data-on");
        timer = setInterval(function () { show((pos + 1) % btns.length); }, 4000);
      });
    }
    show(0);
  });

  /* Cronòmetre d'1 minut: es pot pausar i reiniciar; el missatge només canvia en quatre trams (aria-live); els segons no s'anuncien */
  qsa(document, "[data-timer]").forEach(function (root) {
    var TOTAL = 60000, CIRC = 326.7;
    var secEl = qs(root, "[data-sec]"), msgEl = qs(root, "[data-msg]"), go = qs(root, "[data-go]"), reset = qs(root, "[data-reset]"), bar = qs(root, ".pg-ring__bar");
    var L = { start: root.dataset.start, pause: root.dataset.pause, resume: root.dataset.resume, again: root.dataset.again };
    var M = [root.dataset.m0, root.dataset.m1, root.dataset.m2, root.dataset.m3, root.dataset.m4, root.dataset.m5];
    var state = "idle", elapsed = 0, t0 = 0, tick = null, band = 0, shown = 60;
    function remaining() { return Math.max(0, Math.ceil((TOTAL - elapsed) / 1000)); }
    var B = root.dataset.bands ? root.dataset.bands.split(",").map(Number) : [47, 32, 17];   /* pràctica 3: 60-46, 45-31, 30-16, 15-1 */
    function bandOf(r) { return r === 0 ? 5 : (r >= B[0] ? 1 : (r >= B[1] ? 2 : (r >= B[2] ? 3 : 4))); }
    function paint() {
      var r = remaining();
      if (r !== shown) { shown = r; secEl.textContent = r; }
      if (bar) bar.style.strokeDashoffset = (CIRC * Math.min(1, elapsed / TOTAL)).toFixed(1);
      var b = state === "idle" ? 0 : bandOf(r);
      if (b !== band) { band = b; if (msgEl.textContent !== M[b]) msgEl.textContent = M[b]; }
    }
    function label() { root.setAttribute("data-state", state); go.textContent = state === "running" ? L.pause : (state === "paused" ? L.resume : (state === "done" ? L.again : L.start)); }
    function stop() { if (tick) { clearInterval(tick); tick = null; } }
    function run() {
      state = "running"; t0 = performance.now() - elapsed;
      stop();
      tick = setInterval(function () {
        elapsed = performance.now() - t0;
        if (elapsed >= TOTAL) { elapsed = TOTAL; state = "done"; stop(); label(); }
        paint();
      }, 200);
      label(); paint();
    }
    function init() { stop(); state = "idle"; elapsed = 0; band = -1; shown = -1; label(); paint(); }
    go.addEventListener("click", function () {
      if (state === "idle") run();
      else if (state === "running") { elapsed = performance.now() - t0; stop(); state = "paused"; label(); paint(); }
      else if (state === "paused") run();
      else { elapsed = 0; run(); }
    });
    reset.addEventListener("click", init);
    init();
  });

  /* Pràctica 3: l'enllaç «Anar a la pausa» del darrer pas porta a la pausa i, si encara no ha començat, en posa en marxa el compte enrere */
  qsa(document, "[data-tolink-start]").forEach(function (a) {
    a.addEventListener("click", function () {
      var t = document.getElementById((a.getAttribute("href") || "").slice(1)), g = t && qs(t, "[data-go]");
      if (g && t.getAttribute("data-state") === "idle") g.click();
    });
  });
})();

/* Alta al butlletí (Brevo): l'usen el formulari de contacte i el bloc del final dels articles.
   no-cors: no es pot llegir la resposta de Brevo; només s'envia el correu (OPT_IN, sense clau API) i Brevo fa la confirmació per correu.
   Torna la promesa del fetch: falla només si no s'ha pogut fer la connexió. */
function brevoSubscribe(url, mail, signal) {
  var b = new URLSearchParams({ EMAIL: mail, OPT_IN: "1", email_address_check: "", locale: "en" });
  return fetch(url, { method: "POST", mode: "no-cors", credentials: "omit", keepalive: true, body: b, signal: signal });
}

/* Formulari de contacte: valida, envia al servei (POST URLSearchParams) i només diu que s'ha enviat si respon {ok:true}.
   No desa res al navegador. Si falla, el text escrit es conserva. */
(function () {
  var box = document.querySelector("[data-cform]");
  if (!box || !window.fetch || !window.URLSearchParams) return;
  var form = box.querySelector("form"), status = box.querySelector(".cform__status"), btn = form.querySelector("button");
  var label = btn.textContent, busy = false, d = form.dataset;
  var fields = [].slice.call(form.querySelectorAll("[required]"));
  box.hidden = false;

  function errEl(f) { return document.getElementById(f.id + "-e"); }
  function valid(f) {
    if (f.type === "checkbox") return f.checked;
    var v = f.value.trim();
    /* Telèfon: de 9 a 15 xifres; s'admeten +, espais, guions, punts i parèntesis. */
    if (f.type === "tel") { var n = v.replace(/\D/g, "").length; return /^\+?[\d\s().-]+$/.test(v) && n >= 9 && n <= 15; }
    return f.type === "email" ? /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) : v !== "";
  }
  function mark(f, bad) {
    var e = errEl(f);
    e.textContent = bad ? e.getAttribute(f.type === "tel" && f.value.trim() ? "data-msg-bad" : "data-msg") : "";
    if (bad) f.setAttribute("aria-invalid", "true"); else f.removeAttribute("aria-invalid");
  }
  fields.forEach(function (f) {
    f.addEventListener(f.type === "checkbox" ? "change" : "input", function () {
      if (f.getAttribute("aria-invalid")) mark(f, !valid(f));
    });
  });
  function say(code) {
    var t = d["err" + code.charAt(0).toUpperCase() + code.slice(1)] || d.errOther;
    status.textContent = t.replace("{phone}", d.phone).replace("{contact}", d.contact);
  }
  function done() { busy = false; btn.disabled = false; btn.textContent = label; }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (busy) return;
    var first = null;
    fields.forEach(function (f) {
      var bad = !valid(f);
      mark(f, bad);
      if (bad && !first) first = f;
    });
    if (first) { say("dades"); first.focus(); return; }
    busy = true; btn.disabled = true; btn.textContent = d.sending; status.textContent = "";
    /* El servei ignora els enviaments de menys de 3 s des que s'ha carregat la pàgina: esperem. */
    setTimeout(send, Math.max(0, 3050 - performance.now()));
  });

  var news = form.querySelector("#cf-newsletter");
  function subscribe(url, mail) { brevoSubscribe(url, mail).catch(function () {}); }
  function send() {
    form.elements.pagina.value = location.pathname;
    form.elements.t.value = Math.floor(performance.now() / 1000);
    var data = new URLSearchParams(new FormData(form));
    var email = form.querySelector('[type="email"]').value.trim();
    var ctl = window.AbortController ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctl) ctl.abort(); }, 30000);
    fetch(d.endpoint, { method: "POST", body: data, signal: ctl ? ctl.signal : undefined })
      .then(function (r) { return r.json(); })
      .then(function (res) {
        clearTimeout(timer); done();
        if (res && res.ok === true) {
          var msg = d.ok.replace("{email}", email);
          /* Casella del butlletí (opcional): només el correu, al formulari públic de Brevo (sense clau API; Brevo envia el correu de confirmació). */
          if (news && news.checked) { subscribe(news.getAttribute("data-brevo"), email); msg += " " + news.getAttribute("data-ok"); }
          form.hidden = true;
          status.textContent = msg;
          status.focus();
        } else { say(String((res && res.error) || "other")); btn.focus(); }
      })
      .catch(function () { clearTimeout(timer); done(); say("other"); btn.focus(); });
  }
})();

/* Bloc de butlletí al final dels articles. Res de Brevo es carrega ni es contacta fins que es prem el botó.
   Sense JavaScript es veu només l'enllaç d'alta. No desa res al navegador. Com que la resposta de Brevo no es pot llegir,
   mai no diu «ja estàs apuntat»: demana confirmar l'alta des del correu. */
(function () {
  var box = document.querySelector("[data-nl]");
  if (!box || !window.fetch || !window.URLSearchParams) return;
  var form = box.querySelector("form"), nojs = box.querySelector(".nl__nojs"), ok = box.querySelector(".nl__ok"), fail = box.querySelector(".nl__fail");
  var mail = form.querySelector('[type="email"]'), check = form.querySelector('[type="checkbox"]'), hp = form.querySelector("#nl-hp"), btn = form.querySelector("button");
  var label = btn.textContent, busy = false, d = form.dataset, fields = [mail, check];
  nojs.hidden = true; form.hidden = false;

  function valid(f) { return f.type === "checkbox" ? f.checked : /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.value.trim()); }
  function mark(f, bad) {
    var e = document.getElementById(f.id + "-e");
    e.textContent = bad ? e.getAttribute("data-msg") : "";
    if (bad) f.setAttribute("aria-invalid", "true"); else f.removeAttribute("aria-invalid");
  }
  fields.forEach(function (f) {
    f.addEventListener(f.type === "checkbox" ? "change" : "input", function () {
      if (f.getAttribute("aria-invalid")) mark(f, !valid(f));
    });
  });
  function done() { busy = false; btn.disabled = false; btn.textContent = label; }
  function showOk(address) {
    var p = ok.querySelector(".nl__okp");
    p.textContent = p.getAttribute("data-tpl").replace("{email}", address);
    form.hidden = true; ok.hidden = false;
    ok.querySelector(".nl__okt").focus();
  }
  function showFail() { done(); fail.hidden = false; fail.focus(); }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (busy) return;
    fail.hidden = true;
    var first = null;
    fields.forEach(function (f) { var bad = !valid(f); mark(f, bad); if (bad && !first) first = f; });
    if (first) { first.focus(); return; }
    var address = mail.value.trim();
    /* Camp trampa: si un robot l'omple, es fa veure que tot ha anat bé i no s'envia res. */
    if (hp.value) { showOk(address); return; }
    busy = true; btn.disabled = true; btn.textContent = d.sending;
    var ctl = window.AbortController ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctl) ctl.abort(); }, 20000);
    brevoSubscribe(d.brevo, address, ctl ? ctl.signal : undefined)
      .then(function () { clearTimeout(timer); done(); showOk(address); }, function () { clearTimeout(timer); showFail(); });
  });
})();

/* Infografies (doc 98): prémer una part en mostra el text (ja és a l'HTML); tornar-hi el treu. */
(function () {
  var still = window.matchMedia("(prefers-reduced-motion: reduce)");
  [].forEach.call(document.querySelectorAll("[data-esp]"), function (f) {
    var stage = f.querySelector(".esp__stage"), ball = f.querySelector(".esp__ball");
    var btns = [].slice.call(f.querySelectorAll(".esp__b")), txts = f.querySelectorAll(".esp__txt");
    var start = null, visible = false, raf = 0;
    function show(n) { btns.forEach(function (b, i) { b.setAttribute("aria-pressed", i === n ? "true" : "false"); txts[i].classList.toggle("is-on", i === n); }); }
    btns.forEach(function (b, i) { b.addEventListener("click", function () { show(b.getAttribute("aria-pressed") === "true" ? -1 : i); }); });
    /* Recorregut de la boleta: el contorn de la pista (bucle) o, al mòbil, la columna i la corba de tornada */
    var path = document.createElementNS("http://www.w3.org/2000/svg", "path");
    function measure() {
      var s = stage.getBoundingClientRect(), t = f.querySelector(".esp__track").getBoundingClientRect();
      var x = t.left - s.left + 2, y = t.top - s.top + 2, w = t.width - 4, h = t.height - 4, d;
      if (window.matchMedia("(min-width: 760px)").matches) {
        var r = Math.min(128, h / 2, w / 2);
        d = "M" + (x + r) + " " + y + "H" + (x + w - r) + "A" + r + " " + r + " 0 0 1 " + (x + w) + " " + (y + r) + "V" + (y + h - r) + "A" + r + " " + r + " 0 0 1 " + (x + w - r) + " " + (y + h) + "H" + (x + r) + "A" + r + " " + r + " 0 0 1 " + x + " " + (y + h - r) + "V" + (y + r) + "A" + r + " " + r + " 0 0 1 " + (x + r) + " " + y + "Z";
      } else {
        var dot = f.querySelector(".esp__dot").getBoundingClientRect(), cx = dot.left - s.left + dot.width / 2, q = 20;
        d = "M" + cx + " " + y + "V" + (y + h) + "H" + (x + q) + "Q" + x + " " + (y + h) + " " + x + " " + (y + h - q) + "V" + (y + q) + "Q" + x + " " + y + " " + (x + q) + " " + y + "Z";
      }
      path.setAttribute("d", d);
    }
    function frame(now) {
      if (start === null) start = now;
      measure();
      var p = path.getPointAtLength((((now - start) / 18000) % 1) * path.getTotalLength());
      ball.style.transform = "translate(" + p.x + "px," + p.y + "px)";
      raf = visible && !still.matches ? requestAnimationFrame(frame) : 0;
    }
    function run() { if (!raf && !still.matches) raf = requestAnimationFrame(frame); }
    if ("IntersectionObserver" in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; if (visible) run(); }).observe(f);
    else { visible = true; run(); }
    f.querySelector("[data-replay]").addEventListener("click", function () { show(-1); start = null; run(); });
  });
  [].forEach.call(document.querySelectorAll("[data-hope]"), function (f) {
    var btns = f.querySelectorAll(".hope__b"), panels = f.querySelectorAll(".hope__p");
    function show(k) {
      [].forEach.call(btns, function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-p") === k ? "true" : "false"); });
      [].forEach.call(panels, function (p) { p.classList.toggle("is-on", p.getAttribute("data-k") === k); });
    }
    [].forEach.call(btns, function (b) { b.addEventListener("click", function () { show(b.getAttribute("aria-pressed") === "true" ? "0" : b.getAttribute("data-p")); }); });
    function play() { f.classList.remove("is-play"); void f.offsetWidth; f.classList.add("is-play"); }
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { play(); io.disconnect(); } }, { threshold: 0.3 });
      io.observe(f.querySelector(".hope__stage"));
    }
    f.querySelector("[data-replay]").addEventListener("click", function () { show("0"); play(); });
  });
})();
