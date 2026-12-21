# Nhiệm vụ: thêm ảnh thực tế và làm đẹp bố cục landing page suachuacuasat.com

Bạn là agent chạy **trên máy của người dùng** (máy Windows "An-Manu"), trong ứng dụng Claude Desktop, có trình duyệt tích hợp.
Đọc hết file này trước khi làm gì. Đường dẫn bên dưới tính từ thư mục chứa file này (thường là `E:\OneDrive\Desktop\Images Iron door\_agent\`).
Đọc `05-tien-do.md` trước tiên để biết phiên trước đã làm tới đâu. Các file khác trong thư mục:

| File | Dùng khi |
|---|---|
| `01-danh-sach-muc-thieu-anh.md` | Danh sách mục H2 chưa có ảnh (rà ngày 21/12/2026) |
| `02-quy-trinh-tung-trang.md` | Các bước làm một trang, cách sửa đúng chỗ theo loại template |
| `03-mau-bo-cuc.md` | Cách dựng từng kiểu bố cục trong WP (khối Gutenberg, HTML cho Rich text) |
| `bo-cuc.css` | CSS dán **một lần** vào Giao diện > Tùy biến > CSS bổ sung |
| `04-prompt-flow.md` | Mẫu prompt Google Flow, prompt đầy đủ cho trang thử |
| `05-tien-do.md` | Nhật ký: ghi lại sau mỗi trang (ảnh nào thật, ảnh nào Flow, prompt) |
| `scripts/ra_soat_anh.py` | Rà lại mục H2 thiếu ảnh của một hay nhiều trang (chỉ cần Python 3) |
| `scripts/chuyen_webp.py` | Đổi tên chuẩn SEO, cắt tỉ lệ, nén WebP 1600px (cần `pip install pillow`) |
| `anh-mau/` | Ảnh chụp bản dựng thử bố cục mới (ảnh đầu trang, FAQ có ảnh, banner liên hệ) |

## Mục tiêu

Sửa các landing page của https://suachuacuasat.com (WordPress, theme Pro-Metal): mỗi mục H2 đều có ảnh, có ảnh lớn ngay đầu trang,
bố cục đẹp và cân đối hơn trang mẫu https://suachuacuasat.com/cua-nhom-kinh-xingfa/.

## Quy tắc bắt buộc

1. **Mật khẩu:** không bao giờ hỏi, gõ, đọc hay lưu mật khẩu của người dùng. Mở trang đăng nhập rồi để **người dùng tự đăng nhập**:
   - WP Admin: https://suachuacuasat.com/wp-admin/
   - Google Flow: https://labs.google/fx/tools/flow
2. **Mỗi H2 phải có ảnh.** Thứ tự ưu tiên nguồn ảnh:
   1. Ảnh thực tế trong `E:\OneDrive\Desktop\Images Iron door` (thư mục đang mở, kể cả thư mục con).
   2. Ảnh thực tế đã có trong Media Library của website (tìm theo từ khóa, xem kỹ ảnh có đúng nội dung mục không).
   3. Chỉ khi không có ảnh thật phù hợp mới tạo bằng Google Flow (xem `04-prompt-flow.md`).
   Ảnh thật phải **đúng nội dung mục**: mục mái tôn không dùng ảnh cửa nhôm. Không dùng một ảnh cho hai mục trong cùng trang.
3. **Ảnh đầu trang:** mỗi trang có một ảnh thực tế lớn (16:9) cạnh hoặc ngay dưới H1 và đoạn giới thiệu, thấy ngay khi mở trang (không phải cuộn).
4. **Trước khi tải ảnh lên:** chạy `scripts/chuyen_webp.py` để có file `.webp` cạnh dài khoảng 1600px, tên không dấu, chuẩn SEO
   (ví dụ `cong-sat-2-canh-nha-pho-binh-tan.webp`). Trong Media Library điền **alt tiếng Việt mô tả đúng ảnh**
   (ví dụ "Cổng sắt 2 cánh sơn tĩnh điện màu đen ở nhà phố Bình Tân"). Ảnh tạo bằng AI: chú thích (caption) ghi **"Ảnh minh họa"**.
   Ảnh thật thì **không** ghi "Ảnh minh họa".
5. **Không xóa nội dung chữ, không đổi slug, không đổi tiêu đề H1/H2.** Chỉ được di chuyển đoạn chữ vào khối Cột/Nhóm.
   Giữ nguyên form và các nút gọi. Số hotline: **03.4444.07.17** (`tel:0344440717`), Zalo: `https://zalo.me/0344440717`.
6. **Bố cục:** bỏ kiểu ảnh hẹp (bó ~760px) hoặc ảnh dọc lồng nền mờ lệch trái để trống nửa phải. Dùng: ảnh cạnh chữ, lưới ảnh,
   FAQ dạng thẻ/accordion kèm ảnh, mục Liên hệ là banner có ảnh thực tế + nút **Gọi 03.4444.07.17** + nút **Zalo**.
7. **Làm thử MỘT trang trước**, chụp màn hình desktop (1366px) và mobile (390px), gửi người dùng xem, **dừng lại chờ duyệt**.
   Chỉ khi người dùng đồng ý mới làm các trang còn lại. Sau mỗi trang: chụp desktop + mobile, tự kiểm tra, ghi vào `05-tien-do.md`.
8. Lưu bản nháp (Save draft / Cập nhật) chỉ sau khi xem trước (Preview) thấy ổn. Nếu WordPress báo "khối có nội dung không mong muốn",
   chọn "Khôi phục khối" (Attempt recovery), không bấm "Chuyển thành HTML" nếu chưa hiểu hậu quả.
9. Không cài plugin, không sửa file theme, không đổi cài đặt site ngoài "CSS bổ sung" mà không hỏi người dùng.

## Trang thử đề xuất

- Mặc định: **thiet-ke-thi-cong-sua-chua-cua-sat-hcm** (trang cửa – cổng sắt, hợp với bộ ảnh cửa cổng; thiếu 10 mục;
  là trang template Landing nên thử được cách xử lý khó nhất).
- Nếu người dùng muốn xem bố cục Gutenberg trước: **cua-nhom-kinh-xingfa** (chỉ thiếu ảnh ở FAQ và Liên hệ, chưa có ảnh đầu trang).
- Hỏi người dùng chọn trang nào trước khi bắt đầu, nếu họ chưa nói.

## Thứ tự trang sau khi được duyệt

1. Ưu tiên cao (thiếu nhiều nhất): lam-cua-keo-tphcm, thiet-ke-thi-cong-sua-chua-cua-sat-hcm, bao-gia-cua-sat, sua-chong-dot-mai-ton,
   lan-can-cau-thang-sat, lam-mai-hien-tphcm, dich-vu-sua-chua-cua-sat-tai-nha-hcm, sua-cua-keo-tphcm, tho-han-sat-tai-nha-tphcm.
2. Chỉ thiếu FAQ + Liên hệ (và chưa có ảnh đầu trang): cua-cong-inox, cua-nhom-kinh-xingfa, cua-keo-cua-xep-nhom, vach-kinh-mat-dung-nhom,
   mai-che-khung-inox, lan-can-cau-thang-inox, sua-lan-can-cau-thang, tho-han-inox-tai-nha, thi-cong-nha-xuong, sua-mai-hien-mai-che,
   sua-cua-nhom-kinh, thi-cong-vach-ngan-panel-tphcm.

## Lưu ý kỹ thuật quan trọng

- Có **3 kiểu trang**, sửa đúng nơi chứa nội dung (chi tiết ở `02-quy-trinh-tung-trang.md`):
  1. **Trang dịch vụ (template mặc định, page.php):** nội dung là khối Gutenberg. Nhận biết: HTML có `<main class="... pm-page-wrap">`
     và `<div class="pm-page__content pm-prose">`. Ví dụ: cua-nhom-kinh-xingfa.
  2. **Trang template "Landing" (template-landing.php):** nội dung nằm trong các **Khối** Carbon Fields `landing_blocks`
     (hộp "Khối nội dung" dưới trình soạn thảo). Nhận biết: `<main class="site-main pm-lp">` và class body `page-template-template-landing`.
     Ví dụ: lam-cua-keo-tphcm, thiet-ke-thi-cong-sua-chua-cua-sat-hcm, bao-gia-cua-sat.
  3. **Landing HTML tự dựng** bọc trong `.pm-lp` ngay trong nội dung trang (template mặc định nhưng nội dung là HTML có class `pm-lp`).
     Sửa trong khối HTML tùy chỉnh / trình soạn mã, giữ nguyên cấu trúc và `<style>` có sẵn.
- **Repo GitHub chưa khớp với theme đang chạy trên website** (website có thêm các khối như formula, sol, panel, intro có tiêu đề…).
  Vì vậy: xem trường thật trong WP Admin, đừng suy ra từ code repo; không tải theme từ repo lên website.
- Thư mục ảnh nằm trong **OneDrive**: ảnh có thể chỉ ở dạng "trực tuyến" (chưa tải về máy). Nếu đọc ảnh lỗi hoặc chậm, nhờ người dùng
  bấm chuột phải thư mục > "Luôn giữ trên thiết bị này". Thư mục `_webp` và `_agent` cũng sẽ được OneDrive đồng bộ, không sao.
- Ảnh lazy-load: khi tự kiểm tra trong trình duyệt phải cuộn hết trang. Script `ra_soat_anh.py` đọc HTML gốc nên không bị ảnh hưởng.
- Cache: sau khi cập nhật, nếu trang chưa đổi thì mở lại kèm `?nocache=1` hoặc xóa cache plugin (nếu có, hỏi người dùng trước).

## Báo cáo cuối cùng

Khi xong, báo lại: danh sách trang đã sửa (link), với mỗi trang: ảnh nào là ảnh thực tế (tên file, nguồn thư mục ảnh hay Media Library),
ảnh nào tạo bằng Flow (tên file + prompt đã dùng), mục nào còn tồn đọng. Lấy từ `05-tien-do.md`.
