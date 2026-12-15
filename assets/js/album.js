/* Album: xem thêm / ẩn bớt và xem ảnh lớn (trước / sau, vuốt, bàn phím). */
(function () {
  "use strict";
  var section = document.querySelector(".album");
  if (!section) return;
  var grid = section.querySelector(".album__grid");
  var items = Array.prototype.slice.call(grid.querySelectorAll(".album__item"));
  var buttons = items.map(function (it) { return it.querySelector(".album__open"); });
  var total = items.length;
  var FIRST = 6;

  /* ---------- Xem thêm / Ẩn bớt ---------- */
  var toggle = null;
  if (total > FIRST) {
    var wrap = document.createElement("div");
    wrap.className = "album__more";
    toggle = document.createElement("button");
    toggle.type = "button";
    toggle.className = "btn btn--outline";
    toggle.setAttribute("aria-controls", "album-grid");
    wrap.appendChild(toggle);
    grid.insertAdjacentElement("afterend", wrap);
    var expanded = false;
    var apply = function () {
      items.forEach(function (it, i) { it.hidden = !expanded && i >= FIRST; });
      toggle.setAttribute("aria-expanded", String(expanded));
      toggle.textContent = expanded ? "Ẩn bớt" : "Xem thêm " + (total - FIRST) + " ảnh";
    };
    toggle.addEventListener("click", function () {
      expanded = !expanded;
      apply();
      if (!expanded) section.scrollIntoView({ block: "start", behavior: reduce() ? "auto" : "smooth" });
    });
    apply();
  }
  function reduce() { return window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches; }

  /* ---------- Xem ảnh lớn ---------- */
  var box = document.createElement("div");
  box.className = "lightbox";
  box.hidden = true;
  box.setAttribute("role", "dialog");
  box.setAttribute("aria-modal", "true");
  box.setAttribute("aria-label", "Xem ảnh cưới");
  box.innerHTML =
    '<div class="lightbox__bar"><span class="lightbox__count" aria-live="polite"></span>' +
    '<button type="button" class="lightbox__btn lightbox__close" aria-label="Đóng">&times;</button></div>' +
    '<div class="lightbox__stage"><img class="lightbox__img" alt="" decoding="async"></div>' +
    '<button type="button" class="lightbox__btn lightbox__nav lightbox__prev" aria-label="Ảnh trước">&#8249;</button>' +
    '<button type="button" class="lightbox__btn lightbox__nav lightbox__next" aria-label="Ảnh sau">&#8250;</button>';
  document.body.appendChild(box);
  var img = box.querySelector(".lightbox__img");
  var count = box.querySelector(".lightbox__count");
  var stage = box.querySelector(".lightbox__stage");
  var closeBtn = box.querySelector(".lightbox__close");
  var prevBtn = box.querySelector(".lightbox__prev");
  var nextBtn = box.querySelector(".lightbox__next");
  var current = 0, opener = null, loadSeq = 0;

  function fullOf(i) { return buttons[i].getAttribute("data-full"); }
  function show(i) {
    current = (i + total) % total;
    var seq = ++loadSeq;
    count.textContent = (current + 1) + " / " + total;
    img.alt = buttons[current].querySelector("img").alt;
    img.classList.add("is-loading");
    var src = fullOf(current);
    var pre = new Image();
    pre.onload = pre.onerror = function () {
      if (seq !== loadSeq) return;
      img.src = src;
      img.classList.remove("is-loading");
    };
    pre.src = src;
    /* tải trước ảnh kế bên cho lướt mượt */
    [current + 1, current - 1].forEach(function (k) { new Image().src = fullOf((k + total) % total); });
  }
  function open(i) {
    opener = document.activeElement;
    box.hidden = false;
    document.documentElement.classList.add("lightbox-open");
    show(i);
    closeBtn.focus();
  }
  function close() {
    box.hidden = true;
    document.documentElement.classList.remove("lightbox-open");
    img.removeAttribute("src");
    /* ảnh vừa xem có thể đang ẩn (đã gập album): mở lại thì mới trả focus được */
    if (opener && document.contains(opener) && !opener.closest("[hidden]")) opener.focus({ preventScroll: true });
    else if (toggle) toggle.focus({ preventScroll: true });
  }
  function go(d) { show(current + d); }

  buttons.forEach(function (b, i) { b.addEventListener("click", function () { open(i); }); });
  closeBtn.addEventListener("click", close);
  prevBtn.addEventListener("click", function () { go(-1); });
  nextBtn.addEventListener("click", function () { go(1); });
  stage.addEventListener("click", function (e) { if (e.target === stage) close(); });

  document.addEventListener("keydown", function (e) {
    if (box.hidden) return;
    if (e.key === "Escape") { e.preventDefault(); close(); }
    else if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
    else if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
    else if (e.key === "Tab") {
      var f = [closeBtn, prevBtn, nextBtn], first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* vuốt ngang để chuyển ảnh */
  var sx = 0, sy = 0, tracking = false;
  stage.addEventListener("touchstart", function (e) {
    if (e.touches.length !== 1) { tracking = false; return; }
    tracking = true; sx = e.touches[0].clientX; sy = e.touches[0].clientY;
  }, { passive: true });
  stage.addEventListener("touchend", function (e) {
    if (!tracking) return;
    tracking = false;
    var t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) go(dx < 0 ? 1 : -1);
  }, { passive: true });
})();
