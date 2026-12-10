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
