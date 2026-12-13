(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.add("js");

  var body = document.body;
  var cover = document.getElementById("bia");
  var info = document.getElementById("thong-tin");
  var openBtn = document.getElementById("mo-thiep");

  function sync(focus) {
    var opened = location.hash === "#thong-tin";
    body.classList.toggle("opened", opened);
    window.scrollTo(0, 0);
    if (focus) {
      var target = opened ? document.getElementById("ten-chinh") : document.getElementById("ten-bia");
      if (target) { target.setAttribute("tabindex", "-1"); target.focus({ preventScroll: true }); }
    }
  }
  if (openBtn) {
    openBtn.addEventListener("click", function (e) {
      e.preventDefault();
      location.hash = "#thong-tin";
    });
  }
  window.addEventListener("hashchange", function () { sync(true); });
  sync(false);

  /* ---------- Biểu mẫu xác nhận tham dự ---------- */
  var form = document.getElementById("rsvp-form");
  if (!form) return;
  var cfg = window.THIEP_CONFIG || {};
  var statusEl = document.getElementById("rsvp-status");
  var submit = form.querySelector("button[type=submit]");

  function setError(name, msg) {
    var field = form.querySelector('[data-field="' + name + '"]');
    if (!field) return;
    field.classList.toggle("field--error", !!msg);
    var m = field.querySelector(".field__msg");
    if (m) m.textContent = msg || "";
    var input = field.querySelector("input,select");
    if (input) input.setAttribute("aria-invalid", msg ? "true" : "false");
  }

  function validate() {
    var ok = true, first = null;
    var ten = form.ten.value.trim();
    var so = parseInt(form.soNguoi.value, 10);
    var ben = form.ben.value;
    setError("ten", ""); setError("soNguoi", ""); setError("ben", "");
    if (!ten) { setError("ten", "Vui lòng nhập họ và tên."); ok = false; first = first || form.ten; }
    if (!(so >= 1 && so <= 20)) { setError("soNguoi", "Vui lòng nhập số người từ 1 đến 20."); ok = false; first = first || form.soNguoi; }
    if (!ben) { setError("ben", "Vui lòng chọn bữa tiệc bạn tham dự."); ok = false; first = first || form.ben; }
    if (first) first.focus();
    return ok;
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    statusEl.textContent = ""; statusEl.className = "rsvp__status";
    if (form.website.value) return; /* ô bẫy bot */
    if (!validate()) return;
    if (!cfg.RSVP_URL) {
      statusEl.textContent = "Biểu mẫu chưa được kết nối. Bạn vui lòng báo trực tiếp cho cô dâu chú rể nhé.";
      statusEl.classList.add("is-error");
      return;
    }
    var data = new URLSearchParams();
    data.set("ten", form.ten.value.trim());
    data.set("soNguoi", String(parseInt(form.soNguoi.value, 10)));
    data.set("ben", form.ben.options[form.ben.selectedIndex].text);
    data.set("ban", body.getAttribute("data-variant") || "");
    submit.disabled = true; var label = submit.textContent; submit.textContent = "Đang gửi…";
    fetch(cfg.RSVP_URL, { method: "POST", mode: "no-cors", body: data })
      .then(function () {
        form.hidden = true;
        var t = document.getElementById("rsvp-thanks");
        t.hidden = false; t.setAttribute("tabindex", "-1"); t.focus();
      })
      .catch(function () {
        submit.disabled = false; submit.textContent = label;
        statusEl.textContent = "Chưa gửi được. Bạn kiểm tra mạng rồi thử lại giúp mình nhé.";
        statusEl.classList.add("is-error");
      });
  });
})();
