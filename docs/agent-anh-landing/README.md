# Thư mục làm việc cho agent: ảnh landing page suachuacuasat.com

Thư mục này chứa mọi thông tin một agent Claude cần để thêm ảnh thực tế và làm đẹp bố cục các landing page,
làm việc **trên máy của bạn** (nơi có thư mục `E:\OneDrive\Desktop\Images Iron door`, trình duyệt tích hợp, đăng nhập WP Admin và Google Flow).

## Cách dùng

1. Tải thư mục này về máy, chép **toàn bộ nội dung** vào `E:\OneDrive\Desktop\Images Iron door\_agent\`
   (hoặc chép `CLAUDE.md` ra ngay `E:\OneDrive\Desktop\Images Iron door\` để agent tự đọc khi mở phiên ở thư mục đó, các file còn lại để trong `_agent`).
2. Trên máy, mở ứng dụng Claude Desktop > Claude Code, tạo phiên mới chạy **trên máy này** (không phải cloud) với thư mục `E:\OneDrive\Desktop\Images Iron door`.
3. Câu mở đầu gợi ý:

   > Đọc `_agent\CLAUDE.md` và làm theo. Bắt đầu với trang thử thiet-ke-thi-cong-sua-chua-cua-sat-hcm. Mở trang đăng nhập WP Admin để tôi tự đăng nhập.

4. Agent làm xong trang thử sẽ gửi ảnh chụp và dừng chờ bạn duyệt. Các phiên sau đọc `05-tien-do.md` để làm tiếp.

## Nội dung

- `CLAUDE.md`: nhiệm vụ, quy tắc bắt buộc, lưu ý kỹ thuật (đọc đầu tiên).
- `01-danh-sach-muc-thieu-anh.md`: các mục H2 chưa có ảnh (rà ngày 21/12/2026).
- `02-quy-trinh-tung-trang.md`: các bước làm một trang, cách sửa theo từng loại template.
- `03-mau-bo-cuc.md` + `bo-cuc.css`: mẫu bố cục (ảnh đầu trang, ảnh cạnh chữ, lưới ảnh, FAQ có ảnh, banner Liên hệ).
- `04-prompt-flow.md`: mẫu prompt Google Flow và prompt đầy đủ cho trang thử.
- `05-tien-do.md`: nhật ký tiến độ, kho ảnh, prompt đã dùng.
- `scripts/ra_soat_anh.py`: rà mục H2 thiếu ảnh (Python 3, không cần cài thêm).
- `scripts/chuyen_webp.py`: đổi tên SEO, cắt tỉ lệ, nén WebP (cần `pip install pillow`).
- `anh-mau/`: ảnh chụp bản dựng thử bố cục mới trên bản sao trang cua-nhom-kinh-xingfa (chưa đưa lên website).
