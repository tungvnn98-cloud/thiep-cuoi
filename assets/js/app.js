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

  /* ---------- Gửi quà mừng cưới (hộp thoại QR) ---------- */
  var giftBtn = document.getElementById("gui-qua");
  var dlg = document.getElementById("hop-qua");
  if (giftBtn && dlg) {
    giftBtn.addEventListener("click", function () {
      if (typeof dlg.showModal === "function") dlg.showModal(); else dlg.setAttribute("open", "");
    });
    function closeDlg() {
      if (typeof dlg.close === "function") dlg.close(); else dlg.removeAttribute("open");
      giftBtn.focus();
    }
    dlg.querySelector("[data-close]").addEventListener("click", closeDlg);
    dlg.addEventListener("click", function (e) { if (e.target === dlg) closeDlg(); }); /* bấm nền tối để đóng */
  }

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
    var input = field.querySelector("input");
    if (input) input.setAttribute("aria-invalid", msg ? "true" : "false");
  }

  /* Bên dự tiệc: một hoặc cả hai hộp chọn */
  function benChon() {
    return Array.prototype.slice.call(form.querySelectorAll('input[name="ben"]:checked')).map(function (i) { return i.value; });
  }
  function benNhan(chon) {
    if (chon.length === 2) return "Cả hai bên";
    return chon[0] === "trai" ? "Nhà trai" : "Nhà gái";
  }

  /* Xoá thông báo lỗi ngay khi khách sửa lại */
  form.addEventListener("change", function (e) {
    if (e.target.name === "ben" && benChon().length) setError("ben", "");
  });
  form.addEventListener("input", function (e) {
    if (e.target.name === "ten" && e.target.value.trim()) setError("ten", "");
    if (e.target.name === "soNguoi" && parseInt(e.target.value, 10) >= 1) setError("soNguoi", "");
  });

  function validate() {
    var ok = true, first = null;
    var ten = form.ten.value.trim();
    var so = parseInt(form.soNguoi.value, 10);
    var ben = benChon();
    setError("ten", ""); setError("soNguoi", ""); setError("ben", "");
    if (!ten) { setError("ten", "Vui lòng nhập họ và tên."); ok = false; first = first || form.ten; }
    if (!(so >= 1 && so <= 20)) { setError("soNguoi", "Vui lòng nhập số người từ 1 đến 20."); ok = false; first = first || form.soNguoi; }
    if (!ben.length) { setError("ben", "Vui lòng chọn ít nhất một bữa tiệc bạn tham dự."); ok = false; first = first || form.querySelector('input[name="ben"]'); }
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
    data.set("ben", benNhan(benChon()));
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
