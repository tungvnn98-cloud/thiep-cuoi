#!/usr/bin/env python3
"""Sinh 2 trang HTML từ một khuôn: index.html (bản A) và thu-bay/index.html (bản B).
Sửa nội dung ở BAN_A / BAN_B rồi chạy:  python3 tools/build.py
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

TRAI = {
    "ten": "Nhà hàng Thuỳ Linh (cơ sở 2)",
    "dia_chi": "Số 92, tổ 2, Tam Điệp, Ninh Bình",
    "maps": "https://maps.google.com/?q=Nh%C3%A0+h%C3%A0ng+Thu%E1%BB%B3+Linh+92+t%E1%BB%95+2+Tam+%C4%90i%E1%BB%87p+Ninh+B%C3%ACnh",
}
GAI = {
    "ten": "Nhà thờ họ Vũ Trọng",
    "dia_chi": "Phường Phong Cốc, Đảo Hà Nam,<br>Quảng Yên, Quảng Ninh",
    "maps": "https://www.google.com/maps/place/H%E1%BB%8C+V%C5%A8+TR%E1%BB%8CNG+%C4%90%E1%BA%A2O+H%C3%80+NAM+QU%E1%BA%A2NG+Y%C3%8AN/@20.9019675,106.8073196,17z/data=!3m1!4b1!4m6!3m5!1s0x314a650049a04c4b:0xe53d7a74ad4c0e26!8m2!3d20.9019625!4d106.8098945!16s%2Fg%2F11wv8t2dzy",
}

BAN_A = {
    "slug": "",  # trang chủ
    "variant": "a",
    "ngay": "Chủ Nhật · 27.12.2026",
    "am": "Tức ngày 19 tháng 11 năm Bính Ngọ",
    "bia_trai": "Nhà trai · 16:00 · Tam Điệp, Ninh Bình",
    "bia_gai": "Nhà gái · 09:00 · Phong Cốc, Quảng Yên",
    "nhan_trai": "Tiệc nhà trai · 16:00",
    "nhan_gai": "Tiệc nhà gái · 09:00",
    "chon_trai": "Nhà trai · 16:00 Chủ Nhật 27.12",
    "chon_gai": "Nhà gái · 09:00 Chủ Nhật 27.12",
    "mo_ta": "Thiệp mời lễ thành hôn của Thanh Tùng & Vân Anh · Chủ Nhật 27.12.2026",
}
BAN_B = {
    "slug": "thu-bay",
    "variant": "b",
    "ngay": "26 – 27.12.2026",
    "am": "Tức ngày 18 – 19 tháng 11 năm Bính Ngọ",
    "bia_trai": "Nhà trai · 16:00 · Chủ Nhật 27.12",
    "bia_gai": "Nhà gái · 17:00 · Thứ Bảy 26.12",
    "nhan_trai": "Tiệc nhà trai · 16:00 · Chủ Nhật 27.12",
    "nhan_gai": "Tiệc nhà gái · 17:00 · Thứ Bảy 26.12",
    "chon_trai": "Nhà trai · 16:00 Chủ Nhật 27.12",
    "chon_gai": "Nhà gái · 17:00 Thứ Bảy 26.12",
    "mo_ta": "Thiệp mời lễ thành hôn của Thanh Tùng & Vân Anh · 26 – 27.12.2026",
}

MONO = """<div class="mono" role="img" aria-label="T và A, 2026">
  <div class="mono__letters" aria-hidden="true"><span>T</span><span class="mono__amp">&amp;</span><span>A</span></div>
  <div class="mono__year" aria-hidden="true">2026</div>
</div>"""

TEMPLATE = """<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Thiệp mời · Thanh Tùng &amp; Vân Anh</title>
<meta name="description" content="{mo_ta}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#1b2a41">
<meta property="og:type" content="website">
<meta property="og:title" content="Thiệp mời · Thanh Tùng &amp; Vân Anh">
<meta property="og:description" content="{mo_ta}">
<meta property="og:image" content="/assets/img/anh-cuoi.jpg">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600&family=Playfair+Display:ital,wght@0,400;0,500;1,400&display=swap&subset=vietnamese" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
</head>
<body data-variant="{variant}">
<main>

<section id="bia" class="cover" aria-labelledby="ten-bia">
  <div class="cover__art" aria-hidden="true"></div>
  <span class="frame frame--outer" aria-hidden="true"></span>
  <span class="frame frame--inner" aria-hidden="true"></span>
  <div class="cover__body">
    {mono}
    <p class="eyebrow">Thiệp mời lễ thành hôn</p>
    <h1 class="names" id="ten-bia"><span>Thanh Tùng</span><span class="amp" aria-hidden="true">&amp;</span><span class="visually-hidden">và</span><span>Vân Anh</span></h1>
    <span class="rule" aria-hidden="true"><i></i></span>
    <p class="date">{ngay}</p>
    <p class="lunar">{am}</p>
    <p class="lines">{bia_trai}<br>{bia_gai}</p>
    <a class="btn btn--gold" id="mo-thiep" href="#thong-tin">Mở thiệp</a>
  </div>
</section>

<section id="thong-tin" class="info" aria-label="Thông tin lễ thành hôn">
  <span class="frame frame--outer" aria-hidden="true"></span>
  <span class="frame frame--inner" aria-hidden="true"></span>
  <div class="info__content">
    {mono}
    <div class="head">
      <p class="eyebrow">Lễ thành hôn</p>
      <h2 class="names" id="ten-chinh"><span>Thanh Tùng</span><span class="amp" aria-hidden="true">&amp;</span><span class="visually-hidden">và</span><span>Vân Anh</span></h2>
    </div>
    <span class="rule" aria-hidden="true"><i></i></span>

    <figure class="photo" style="margin:0">
      <img src="/assets/img/anh-cuoi.jpg" width="1086" height="1448" alt="Ảnh cưới của Thanh Tùng và Vân Anh" decoding="async" fetchpriority="low">
    </figure>

    <div class="when">
      <p class="date">{ngay}</p>
      <p class="lunar">{am}</p>
    </div>

    <section class="venue" aria-label="Tiệc nhà trai">
      <p class="eyebrow">{nhan_trai}</p>
      <h3>{trai_ten}</h3>
      <p class="addr">{trai_dia_chi}</p>
      <a class="btn btn--outline" href="{trai_maps}" target="_blank" rel="noopener">Chỉ đường<span class="visually-hidden"> đến tiệc nhà trai (mở Google Maps)</span></a>
    </section>

    <section class="venue" aria-label="Tiệc nhà gái">
      <p class="eyebrow">{nhan_gai}</p>
      <h3>{gai_ten}</h3>
      <p class="addr">{gai_dia_chi}</p>
      <a class="btn btn--outline" href="{gai_maps}" target="_blank" rel="noopener">Chỉ đường<span class="visually-hidden"> đến tiệc nhà gái (mở Google Maps)</span></a>
    </section>

    <section class="rsvp" aria-labelledby="rsvp-title">
      <h2 id="rsvp-title">Xác nhận tham dự</h2>
      <form id="rsvp-form" novalidate>
        <div style="display:grid;gap:20px">
          <div class="field" data-field="ten">
            <label for="f-ten">Họ và tên</label>
            <input id="f-ten" name="ten" type="text" autocomplete="name" placeholder="Nguyễn Văn A" required>
            <span class="field__msg" role="alert"></span>
          </div>
          <div class="field" data-field="soNguoi">
            <label for="f-so">Số người tham dự</label>
            <input id="f-so" name="soNguoi" type="number" inputmode="numeric" min="1" max="20" placeholder="Ví dụ: 2" required>
            <span class="field__msg" role="alert"></span>
          </div>
          <div class="field" data-field="ben">
            <label for="f-ben">Bạn dự tiệc bên nào?</label>
            <select id="f-ben" name="ben" required>
              <option value="">Chọn…</option>
              <option value="trai">{chon_trai}</option>
              <option value="gai">{chon_gai}</option>
              <option value="ca-hai">Cả hai bên</option>
            </select>
            <span class="field__msg" role="alert"></span>
          </div>
          <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
          <button class="btn btn--navy" type="submit">Gửi xác nhận</button>
          <p class="rsvp__status" id="rsvp-status" role="status" aria-live="polite"></p>
        </div>
      </form>
      <div class="thanks" id="rsvp-thanks" hidden>
        <h3>Cảm ơn bạn!</h3>
        <p>Chúng mình đã nhận được xác nhận của bạn. Hẹn gặp bạn trong ngày vui.</p>
      </div>
    </section>

    <p class="closing">Sự hiện diện của các bạn<br>là niềm vinh hạnh của chúng tôi.</p>
  </div>
</section>

</main>
<script src="/assets/js/config.js"></script>
<script src="/assets/js/app.js"></script>
</body>
</html>
"""


def render(cfg):
    data = dict(cfg)
    data["mono"] = MONO
    for pre, v in (("trai", TRAI), ("gai", GAI)):
        for k, val in v.items():
            data[f"{pre}_{k}"] = val
    # Escape các trường chữ thường; giữ nguyên <br> trong địa chỉ.
    for k in ("ngay", "am", "bia_trai", "bia_gai", "nhan_trai", "nhan_gai", "chon_trai", "chon_gai"):
        data[k] = html.escape(data[k], quote=False)
    data["mo_ta"] = html.escape(data["mo_ta"], quote=True)
    return TEMPLATE.format(**data)


def main():
    for cfg in (BAN_A, BAN_B):
        out = ROOT / cfg["slug"] / "index.html" if cfg["slug"] else ROOT / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(cfg), encoding="utf-8")
        print("ghi", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
