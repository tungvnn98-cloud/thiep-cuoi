# Thiệp cưới online · Thanh Tùng & Vân Anh

Website tĩnh (HTML/CSS/JS thuần, không cần build), chạy thẳng trên Vercel.

| Đường dẫn | Nội dung |
|---|---|
| `/` | Bản A: nhà trai 16:00, nhà gái 09:00 · Chủ Nhật 27.12.2026 |
| `/thu-bay` | Bản B: nhà gái 17:00 Thứ Bảy 26.12, nhà trai 16:00 Chủ Nhật 27.12 |

## 1. Sửa nội dung
Sửa chữ/giờ trong `tools/build.py` (mục `BAN_A`, `BAN_B`, `TRAI`, `GAI`) rồi chạy `python3 tools/build.py`
để sinh lại `index.html` và `thu-bay/index.html`. Đổi ảnh cưới bằng cách thay `assets/img/anh-cuoi.jpg`.

### Thêm ảnh tiêu đề và album ảnh cưới
Hai phần này đang **tắt** (chưa có ảnh). Khi đã có ảnh:
- **Ảnh tiêu đề** (khung vòm trên trang bìa, ảnh dọc 3:4): chép ảnh vào `assets/img/anh-bia.jpg`, trong `tools/build.py` đặt `ANH_BIA = "assets/img/anh-bia.jpg"`. Bản B đang để `co_anh_bia: False` theo thiết kế Figma; đổi thành `True` nếu muốn bản B cũng có.
- **Album** (5, 6 hoặc 7 ảnh): chép ảnh vào `assets/img/album/`, sửa danh sách `ALBUM` cho khớp tên file, đặt `SHOW_ALBUM = True`.
- Chạy `python3 tools/build.py`, commit và đẩy lên GitHub. Vercel tự cập nhật. Thay ảnh cũ bằng ảnh mới **cùng tên** thì không phải sửa code.
- Nên nén ảnh trước (chiều dài cạnh dài ≤ 1600 px, khoảng 200–400 KB mỗi ảnh) để thiệp tải nhanh trên điện thoại.

### Nhạc nền

- File nhạc: `assets/audio/dam-cuoi.m4a`. Đường dẫn khai báo bằng `NHAC` ở đầu `tools/build.py` (đặt `NHAC = None` để bỏ nhạc và nút loa).
- Nút loa tròn ở góc phải dưới. Nhạc mặc định BẬT: web thử tự phát ngay khi mở. Nhiều trình duyệt (nhất là điện thoại) chặn nhạc khi khách chưa chạm vào trang, khi đó nhạc phát ở lần chạm đầu tiên (thường là bấm "Mở thiệp"). Khách bấm nút loa để tắt/bật; nếu đã tắt thì lần sau vào lại nhạc không tự bật.
- Đổi bài: thay file cùng tên rồi push. Nên để dưới khoảng 4 MB (AAC 128 kbps, dưới 4 phút).
- Chạy `python3 tools/build.py` sau khi đổi `NHAC`.

### Quà mừng cưới
Nút "Gửi quà mừng cưới" mở hộp thoại hai mã QR (`assets/img/qr-chu-re.svg`, `qr-co-dau.svg`). Tên và số tài khoản nằm ở mục `QUA` trong `tools/build.py`.

## 2. Nối biểu mẫu "Xác nhận tham dự" với Google Sheet
1. Tạo một Google Sheet mới → **Tiện ích mở rộng → Apps Script**.
2. Dán nội dung file `rsvp/apps-script.gs`, lưu.
3. **Triển khai → Triển khai mới → Ứng dụng web**; "Thực thi với tư cách": *Tôi*; "Ai có quyền truy cập": *Bất kỳ ai*. Cấp quyền khi được hỏi.
4. Sao chép địa chỉ "Ứng dụng web" (kết thúc bằng `/exec`) và dán vào `RSVP_URL` trong `assets/js/config.js`, rồi commit.

Ô "Bạn dự tiệc bên nào?" là hai hộp chọn; cột "Bên" trong Sheet ghi `Nhà trai`, `Nhà gái` hoặc `Cả hai bên`.

Khi `RSVP_URL` còn trống, biểu mẫu báo "chưa được kết nối" thay vì giả vờ gửi thành công.

## 3. Ghi chú
- Trang đặt `noindex` để Google không đưa thiệp vào kết quả tìm kiếm.
- Chữ dùng Google Fonts (Playfair Display, Be Vietnam Pro).

### Hai tên miền

- `thanh-tung-van-anh-wedding-27.vercel.app` mở bản A (chỉ ngày 27/12).
- `thanh-tung-van-anh-wedding-26-27.vercel.app` mở bản B (26 + 27/12). Tên miền này chuyển `/` sang `/thu-bay` bằng `redirects` theo tên host trong `vercel.json` (rewrite không chạy được vì file tĩnh `index.html` được ưu tiên).
- Tên miền cũ `thiep-cuoi-q7hg.vercel.app` vẫn mở bản A ở `/` và bản B ở `/thu-bay`.
