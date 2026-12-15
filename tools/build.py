#!/usr/bin/env python3
"""Sinh 2 trang HTML từ một khuôn: index.html (bản A) và thu-bay/index.html (bản B).
Sửa nội dung ở BAN_A / BAN_B rồi chạy:  python3 tools/build.py

Hai công tắc quan trọng (ở ngay dưới đây):
  SHOW_ALBUM  = True  -> hiện mục "Album ảnh cưới" (đặt ảnh trong ALBUM, từ 5 ảnh trở lên)
  ANH_BIA     = "..." -> hiện ảnh tiêu đề (khung vòm) trên trang bìa
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# CÔNG TẮC ẢNH
# ---------------------------------------------------------------------------
SHOW_ALBUM = True  # Album đang hiện (23 ảnh trong assets/img/album/)
# Tên file ảnh album, đặt trong assets/img/album/. Từ 5 ảnh trở lên; cứ 6 ảnh lặp một khối bố cục.
# Thứ tự = thứ tự hiển thị (ảnh 1 là ảnh ngang lớn).
ALBUM = [
    "album-1.jpg",
    "album-2.jpg",
    "album-3.jpg",
    "album-4.jpg",
    "album-5.jpg",
    "album-6.jpg",
    "album-7.jpg",
    "album-8.jpg",
    "album-9.jpg",
    "album-10.jpg",
    "album-11.jpg",
    "album-12.jpg",
    "album-13.jpg",
    "album-14.jpg",
    "album-15.jpg",
    "album-16.jpg",
    "album-17.jpg",
    "album-18.jpg",
    "album-19.jpg",
    "album-20.jpg",
    "album-21.jpg",
    "album-22.jpg",
    "album-23.jpg",
]
ALBUM_DIR = "assets/img/album"

# Ảnh tiêu đề trên trang bìa (ảnh dọc 3:4). None = không hiện.
# Ví dụ khi có ảnh: ANH_BIA = "assets/img/anh-bia.jpg"
ANH_BIA = "assets/img/anh-bia.jpg"

# Nhạc nền (nút bật/tắt ở góc phải trên). None = không có nhạc.
# File đặt trong assets/audio/. Nhạc chỉ bắt đầu khi khách bấm "Mở thiệp" hoặc bấm nút loa.
NHAC = "assets/audio/dam-cuoi.m4a"

# ---------------------------------------------------------------------------
# THÔNG TIN
# ---------------------------------------------------------------------------
TRAI = {
    "ten": "Nhà hàng Thuỳ Linh (cơ sở 2)",
    "dia_chi": "Số 92, tổ 2, Tam Điệp, Ninh Bình",
    "maps": "https://maps.google.com/?q=Nh%C3%A0+h%C3%A0ng+Thu%E1%BB%B3+Linh+92+t%E1%BB%95+2+Tam+%C4%90i%E1%BB%87p+Ninh+B%C3%ACnh",
}
GAI = {
    "ten": "HỌ VŨ TRỌNG ĐẢO HÀ NAM QUẢNG YÊN",  # đúng như Figma (tên trên Google Maps)
    "dia_chi": "Phường Phong Cốc, Đảo Hà Nam,<br>Quảng Yên, Quảng Ninh",
    "maps": "https://www.google.com/maps/place/H%E1%BB%8C+V%C5%A8+TR%E1%BB%8CNG+%C4%90%E1%BA%A2O+H%C3%80+NAM+QU%E1%BA%A2NG+Y%C3%8AN/@20.9019675,106.8073196,17z/data=!3m1!4b1!4m6!3m5!1s0x314a650049a04c4b:0xe53d7a74ad4c0e26!8m2!3d20.9019625!4d106.8098945!16s%2Fg%2F11wv8t2dzy",
}

# Quà mừng cưới: mã QR nằm ở assets/img/qr-*.svg
QUA = [
    {"vai": "Chú rể", "ten": "Vũ Thanh Tùng", "bank": "Techcombank · 1903 7916 0170 16", "qr": "/assets/img/qr-chu-re.svg"},
    {"vai": "Cô dâu", "ten": "Vũ Thị Vân Anh", "bank": "Techcombank · 1903 8362 3770 11", "qr": "/assets/img/qr-co-dau.svg"},
]

# Giờ ghi dạng "16:00 – 27/12/2026" (trang bìa). Trang thông tin tự đổi " – " thành " - " như Figma.
BAN_A = {
    "slug": "",  # trang chủ
    "variant": "a",
    "gio_trai": "16:00 – 27/12/2026",
    "am_trai": "Tức ngày 19 tháng 11 năm Bính Ngọ",
    "gio_gai": "09:00 – 27/12/2026",
    "am_gai": "Tức ngày 19 tháng 11 năm Bính Ngọ",
    "chon_trai": "Nhà trai · 27/12/2026, 16:00",
    "chon_gai": "Nhà gái · 27/12/2026, 09:00",
    "ten_mau": "Tên của bạn",
    "co_anh_bia": True,
    "mo_ta": "Thiệp mời lễ thành hôn của Thanh Tùng & Vân Anh · Chủ Nhật 27.12.2026",
}
BAN_B = {
    "slug": "thu-bay",
    "variant": "b",
    "gio_trai": "16:00 – 27/12/2026",
    "am_trai": "Tức ngày 19 tháng 11 năm Bính Ngọ",
    "gio_gai": "17:00 – 26/12/2026",
    "am_gai": "Tức ngày 18 tháng 11 năm Bính Ngọ",
    "chon_trai": "Nhà trai · 27/12/2026, 16:00",
    "chon_gai": "Nhà gái · Thứ Bảy 26.12, 17:00",
    "ten_mau": "Tên của bạn",
    "co_anh_bia": False,  # Theo thiết kế Figma, bản B chưa dùng ảnh tiêu đề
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
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,400;0,500;1,400&display=swap&subset=vietnamese" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
</head>
<body data-variant="{variant}">
<main>

<section id="bia" class="cover{cover_class}" aria-labelledby="ten-bia">
  <div class="cover__art" aria-hidden="true"></div>
  <span class="frame frame--outer" aria-hidden="true"></span>
  <span class="frame frame--inner" aria-hidden="true"></span>
  <div class="cover__body">
{anh_bia}    <p class="eyebrow">Thiệp mời lễ thành hôn</p>
    <h1 class="names" id="ten-bia"><span>Thanh Tùng</span><span class="amp" aria-hidden="true">&amp;</span><span class="visually-hidden">và</span><span>Vân Anh</span></h1>
    <span class="rule" aria-hidden="true"><i></i></span>
    <div class="cover__time">
      <p class="t-label">Nhà trai</p>
      <p class="t-time">{gio_trai}</p>
      <p class="t-lunar">{am_trai}</p>
    </div>
    <div class="cover__time">
      <p class="t-label">Nhà gái</p>
      <p class="t-time">{gio_gai}</p>
      <p class="t-lunar">{am_gai}</p>
    </div>
    <a class="btn btn--gold" id="mo-thiep" href="#thong-tin">Mở thiệp</a>
  </div>
</section>

<section id="thong-tin" class="info" aria-label="Thông tin lễ thành hôn">
  <span class="frame frame--outer" aria-hidden="true"></span>
  <span class="frame frame--inner" aria-hidden="true"></span>
  <div class="info__content">
    <div class="head">
      <p class="eyebrow">Lễ thành hôn</p>
      <h2 class="names" id="ten-chinh"><span>Thanh Tùng</span><span class="amp" aria-hidden="true">&amp;</span><span class="visually-hidden">và</span><span>Vân Anh</span></h2>
    </div>
    <span class="rule" aria-hidden="true"><b></b><i></i><b></b></span>

    <figure class="photo" style="margin:0">
      <img src="/assets/img/anh-cuoi.jpg" width="1086" height="1448" alt="Ảnh cưới của Thanh Tùng và Vân Anh" decoding="async" fetchpriority="low">
    </figure>

    <section class="venue" aria-label="Tiệc nhà trai">
      <p class="eyebrow">Tiệc nhà trai</p>
      <p class="venue__time">{info_gio_trai}</p>
      <p class="venue__lunar">{am_trai}</p>
      <h3>{trai_ten}</h3>
      <p class="addr">{trai_dia_chi}</p>
      <a class="btn btn--outline" href="{trai_maps}" target="_blank" rel="noopener">Chỉ đường<span class="visually-hidden"> đến tiệc nhà trai (mở Google Maps)</span></a>
    </section>
{ngan_dia_diem}
    <section class="venue" aria-label="Tiệc nhà gái">
      <p class="eyebrow">Tiệc nhà gái</p>
      <p class="venue__time">{info_gio_gai}</p>
      <p class="venue__lunar">{am_gai}</p>
      <h3>{gai_ten}</h3>
      <p class="addr">{gai_dia_chi}</p>
      <a class="btn btn--outline" href="{gai_maps}" target="_blank" rel="noopener">Chỉ đường<span class="visually-hidden"> đến tiệc nhà gái (mở Google Maps)</span></a>
    </section>
{album}
    <section class="rsvp" aria-labelledby="rsvp-title">
      <h2 id="rsvp-title">Xác nhận tham dự</h2>
      <form id="rsvp-form" novalidate>
        <div style="display:grid;gap:20px">
          <div class="field" data-field="ten">
            <label for="f-ten">Họ và tên</label>
            <input id="f-ten" name="ten" type="text" autocomplete="name" placeholder="{ten_mau}" required>
            <span class="field__msg" role="alert"></span>
          </div>
          <div class="field" data-field="soNguoi">
            <label for="f-so">Số người tham dự</label>
            <input id="f-so" name="soNguoi" type="number" inputmode="numeric" min="1" max="20" placeholder="Ví dụ: 2" required>
            <span class="field__msg" role="alert"></span>
          </div>
          <fieldset class="field field--group" data-field="ben">
            <legend>Bạn dự tiệc bên nào?</legend>
            <label class="check">
              <input type="checkbox" name="ben" value="trai">
              <span class="check__box" aria-hidden="true"></span>
              <span class="check__text">{chon_trai}</span>
            </label>
            <label class="check">
              <input type="checkbox" name="ben" value="gai">
              <span class="check__box" aria-hidden="true"></span>
              <span class="check__text">{chon_gai}</span>
            </label>
            <span class="field__msg" role="alert"></span>
          </fieldset>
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

    <button class="btn btn--gold btn--block" id="gui-qua" type="button" aria-haspopup="dialog">Gửi quà mừng cưới</button>

    <p class="closing">Sự hiện diện của các bạn<br>là niềm vinh hạnh của chúng tôi.</p>
  </div>
</section>

</main>

<dialog id="hop-qua" class="gift" aria-labelledby="qua-tieu-de">
  <div class="gift__panel">
    <span class="gift__handle" aria-hidden="true"></span>
    <h2 class="visually-hidden" id="qua-tieu-de">Gửi quà mừng cưới</h2>
    <div class="gift__grid">
{qua}
    </div>
    <button class="btn btn--outline" type="button" data-close>Đóng</button>
  </div>
</dialog>

{nhac}<script src="/assets/js/config.js"></script>
<script src="/assets/js/app.js"></script>
<script src="/assets/js/album.js"></script>
</body>
</html>
"""


def _qua_cards():
    out = []
    for q in QUA:
        ten = html.escape(q["ten"], quote=True)
        out.append(
            f'      <section class="gift__card" aria-label="{html.escape(q["vai"])} {ten}">\n'
            f'        <p class="eyebrow">{html.escape(q["vai"])}</p>\n'
            f'        <p class="gift__name">{ten}</p>\n'
            f'        <p class="gift__bank">{html.escape(q["bank"])}</p>\n'
            f'        <div class="gift__qr"><img src="{q["qr"]}" width="200" height="200" '
            f'alt="Mã QR chuyển khoản đến {ten}" loading="lazy" decoding="async"></div>\n'
            f'      </section>'
        )
    return "\n".join(out)


def _album_layout(n):
    """Kiểu ô: wide = ngang lớn, half = dọc, tall = dọc cao, sq = nhỏ.
    Cứ 6 ảnh là một khối; khối cuối còn 5 ảnh thì dùng bố cục 5 ảnh."""
    if n < 5:
        raise SystemExit(f"ALBUM cần ít nhất 5 ảnh (đang có {n}).")
    block6 = ["wide", "half", "half", "tall", "sq", "sq"]
    out = []
    while n - len(out) > 0:
        left = n - len(out)
        if left >= 6 and left != 7:
            out += block6
        elif left == 7:
            out += block6 + ["wide"]
        elif left == 5:
            out += ["wide", "half", "half", "half", "half"]
        else:
            raise SystemExit(f"Số ảnh album ({n}) cho khối cuối {left} ảnh: hãy dùng thêm hoặc bớt ảnh.")
    return out


def _album():
    if not SHOW_ALBUM:
        return ""
    layout = _album_layout(len(ALBUM))
    items = []
    for i, (name, kind) in enumerate(zip(ALBUM, layout), start=1):
        path = ROOT / ALBUM_DIR / name
        if not path.exists():
            raise SystemExit(f"Thiếu ảnh album: {ALBUM_DIR}/{name}")
        n = name.split("-")[1].split(".")[0]
        items.append(
            f'        <figure class="album__item album__item--{kind}">'
            f'<button type="button" class="album__open" data-full="/{ALBUM_DIR}/full/full-{n}.jpg" '
            f'aria-label="Xem ảnh {i} trên {len(ALBUM)}">'
            f'<img src="/{ALBUM_DIR}/{name}" alt="Ảnh cưới {i} của Thanh Tùng và Vân Anh" '
            f'loading="lazy" decoding="async"></button></figure>'
        )
    return (
        '\n    <section class="album" aria-labelledby="album-title">\n'
        '      <p class="eyebrow" id="album-title">Album ảnh cưới</p>\n'
        '      <p class="album__lead">Khoảnh khắc của chúng mình</p>\n'
        '      <div class="album__grid" id="album-grid">\n' + "\n".join(items) + "\n      </div>\n"
        "    </section>\n"
    )


def _anh_bia(cfg):
    if not (ANH_BIA and cfg.get("co_anh_bia")):
        return ""
    if not (ROOT / ANH_BIA).exists():
        raise SystemExit(f"Thiếu ảnh tiêu đề: {ANH_BIA}")
    return (
        '    <figure class="cover__photo"><img src="/' + ANH_BIA + '" width="760" height="1000" '
        'alt="Thanh Tùng và Vân Anh" decoding="async"></figure>\n'
    )


def _nhac():
    if not NHAC:
        return ""
    if not (ROOT / NHAC).exists():
        raise SystemExit(f"Thiếu file nhạc: {NHAC}")
    return (
        '<audio id="nhac" src="/' + NHAC + '" loop preload="none"></audio>\n'
        '<button class="music" id="nut-nhac" type="button" aria-pressed="false" aria-label="Bật nhạc" title="Bật nhạc">\n'
        '  <svg class="music__on" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4.2 4.2 0 0 1 0 6"/><path d="M18 6.5a8 8 0 0 1 0 11"/></svg>\n'
        '  <svg class="music__off" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M16 9.5l5 5"/><path d="M21 9.5l-5 5"/></svg>\n'
        '</button>\n\n'
    )


def render(cfg):
    data = dict(cfg)
    data["mono"] = MONO
    for pre, v in (("trai", TRAI), ("gai", GAI)):
        for k, val in v.items():
            data[f"{pre}_{k}"] = val
    # Escape các trường chữ thường; giữ nguyên <br> trong địa chỉ.
    for k in ("gio_trai", "am_trai", "gio_gai", "am_gai", "chon_trai", "chon_gai"):
        data[k] = html.escape(data[k], quote=False)
    data["info_gio_trai"] = data["gio_trai"].replace(" – ", " - ")
    data["info_gio_gai"] = data["gio_gai"].replace(" – ", " - ")
    data["ten_mau"] = html.escape(data["ten_mau"], quote=True)
    data["mo_ta"] = html.escape(data["mo_ta"], quote=True)
    data["anh_bia"] = _anh_bia(cfg)
    data["cover_class"] = " cover--photo" if data["anh_bia"] else ""
    data["ngan_dia_diem"] = '\n    <span class="rule" aria-hidden="true"><b></b><i></i><b></b></span>\n'
    data["album"] = _album()
    data["qua"] = _qua_cards()
    data["nhac"] = _nhac()
    return TEMPLATE.format(**data)


def main():
    for cfg in (BAN_A, BAN_B):
        out = ROOT / cfg["slug"] / "index.html" if cfg["slug"] else ROOT / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(cfg), encoding="utf-8")
        print("ghi", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
