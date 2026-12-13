# Thiệp cưới online · Thanh Tùng & Vân Anh

Website tĩnh (HTML/CSS/JS thuần, không cần build), chạy thẳng trên Vercel.

| Đường dẫn | Nội dung |
|---|---|
| `/` | Bản A: nhà trai 16:00, nhà gái 09:00 · Chủ Nhật 27.12.2026 |
| `/thu-bay` | Bản B: nhà gái 17:00 Thứ Bảy 26.12, nhà trai 16:00 Chủ Nhật 27.12 |

## 1. Sửa nội dung
Sửa chữ/giờ trong `tools/build.py` (mục `BAN_A`, `BAN_B`, `TRAI`, `GAI`) rồi chạy `python3 tools/build.py`
để sinh lại `index.html` và `thu-bay/index.html`. Đổi ảnh cưới bằng cách thay `assets/img/anh-cuoi.jpg`.

## 2. Nối biểu mẫu "Xác nhận tham dự" với Google Sheet
1. Tạo một Google Sheet mới → **Tiện ích mở rộng → Apps Script**.
2. Dán nội dung file `rsvp/apps-script.gs`, lưu.
3. **Triển khai → Triển khai mới → Ứng dụng web**; "Thực thi với tư cách": *Tôi*; "Ai có quyền truy cập": *Bất kỳ ai*. Cấp quyền khi được hỏi.
4. Sao chép địa chỉ "Ứng dụng web" (kết thúc bằng `/exec`) và dán vào `RSVP_URL` trong `assets/js/config.js`, rồi commit.

Khi `RSVP_URL` còn trống, biểu mẫu báo "chưa được kết nối" thay vì giả vờ gửi thành công.

## 3. Ghi chú
- Trang đặt `noindex` để Google không đưa thiệp vào kết quả tìm kiếm.
- Chữ dùng Google Fonts (Playfair Display, Be Vietnam Pro).
