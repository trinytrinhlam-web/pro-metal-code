# Quy trình làm một trang

## 0. Chuẩn bị (một lần cho cả đợt)

1. Mở https://suachuacuasat.com/wp-admin/ trong trình duyệt tích hợp, **để người dùng tự đăng nhập**.
2. Kiểm tra Giao diện > Tùy biến > **CSS bổ sung** đã có đoạn `bo-cuc.css` chưa (tìm dòng "Bố cục ảnh cho landing page").
   Chưa có thì dán nguyên file vào cuối, bấm Đăng. Chỉ làm bước này một lần, và nói cho người dùng biết.
3. Cài Pillow nếu chưa có: `pip install pillow`. Kiểm tra: `python scripts\chuyen_webp.py -h`.
4. Lập danh mục ảnh thật trong `E:\OneDrive\Desktop\Images Iron door`: liệt kê thư mục con, xem nhanh từng ảnh (mở bằng công cụ đọc ảnh),
   ghi vào `05-tien-do.md` phần "Kho ảnh thật" theo nhóm: cửa sắt, cổng sắt, cửa kéo, cửa cuốn, lan can, cầu thang, mái tôn,
   mái hiên, hàn sắt, inox, nhôm kính, thợ đang làm, xưởng. Ghi chú ảnh nào đã dùng ở trang nào để không lặp.

## 1. Rà trang

```
python scripts\ra_soat_anh.py <slug>
```

In ra: có ảnh đầu trang không, từng H2 bao nhiêu ảnh, mục nào THIẾU. Mở thêm trang trên trình duyệt, cuộn hết, chụp desktop + mobile
"trước khi sửa" để so sánh.

Xác định loại trang (xem CLAUDE.md): Gutenberg (`pm-page-wrap`), template Landing (`pm-lp` trong `<main>`), hay HTML `.pm-lp` trong nội dung.

## 2. Lập bảng ảnh cho trang (trước khi sửa gì)

Với mỗi H2 (kể cả mục đã có ảnh nhưng bố cục xấu), ghi vào `05-tien-do.md`:

| Mục H2 | Cần ảnh gì | Nguồn | File / prompt |
|---|---|---|---|
| (đầu trang) | ảnh lớn 16:9 đúng dịch vụ | Thư mục ảnh … | cong-sat-… .webp |
| … | … | Media Library / Flow | … |

Gợi ý nội dung ảnh theo kiểu mục:

| Kiểu mục | Ảnh phù hợp |
|---|---|
| Các hạng mục / loại sản phẩm | lưới 3 ảnh: mỗi ảnh một loại |
| Chọn loại theo nhu cầu | ảnh cạnh chữ: sản phẩm lắp tại nhà phố / cửa hàng |
| Thông số, vật liệu, cấu tạo | cận cảnh: thanh sắt hộp, bản lề, ray, bánh xe, lá cửa cuốn, mối hàn |
| Khảo sát, đo | thợ Pro-Metal cầm thước đo ô cửa / cổng |
| Quy trình | thợ cắt, hàn, mài trong xưởng; lắp đặt tại nhà |
| Sơn, chống gỉ | sơn lót chống gỉ, sơn tĩnh điện, bề mặt hoàn thiện |
| Chi phí, báo giá | thợ đo và trao đổi với chủ nhà ở cửa (không có giấy tờ có chữ) |
| Bảo trì | tra dầu bản lề, vệ sinh ray, kiểm tra bánh xe |
| Phạm vi phục vụ, chi nhánh | thợ chở đồ nghề bằng xe máy trong hẻm, hoặc cửa hàng/xưởng chi nhánh |
| Cam kết | thợ bàn giao, chủ nhà thử mở cửa |
| Câu hỏi thường gặp | thợ giải thích cho chủ nhà cạnh sản phẩm |
| Liên hệ | công trình đã hoàn thiện đẹp nhất của trang, hoặc thợ trước cổng vừa lắp |

## 3. Chuẩn bị file ảnh

```
python scripts\chuyen_webp.py "E:\OneDrive\Desktop\Images Iron door\...\IMG_1234.jpg" "cong sat 2 canh nha pho binh tan" --ty-le 16:9
python scripts\chuyen_webp.py "E:\OneDrive\Desktop\Images Iron door\...\IMG_2200.jpg" "tho do o cua sat" --ty-le 4:3
```

- `--ty-le 16:9` cho ảnh đầu trang, `--ty-le 4:3` cho ảnh trong mục. Ảnh lưu ở thư mục `_webp` cạnh ảnh gốc; ảnh gốc giữ nguyên.
- Ảnh dọc (người chụp điện thoại) mà cắt 4:3 bị mất chủ thể: cân nhắc dùng ảnh khác, hoặc đặt ảnh dọc trong lưới ảnh.
  Không tự ghép ảnh dọc lên nền mờ.
- Tên file: mô tả nội dung + địa điểm nếu biết, không dấu, gạch ngang. Không đặt tên chung chung như `anh-1.webp`.
- Ảnh Flow tải về cũng đi qua script này (tên file nên có hậu tố `-minh-hoa`, ví dụ `tho-do-o-cong-sat-minh-hoa.webp`).

Tải lên Media Library (Media > Thêm mới). Mỗi ảnh: điền **Văn bản thay thế (alt)** tiếng Việt mô tả đúng ảnh;
ảnh Flow thì **Chú thích** = "Ảnh minh họa". Ghi ID ảnh vào bảng tiến độ.

## 4. Sửa trang theo loại

### 4a. Trang Gutenberg (template mặc định)

Mở Trang > Sửa. Dùng mẫu trong `03-mau-bo-cuc.md`:

1. **Đầu trang:** gom các đoạn giới thiệu đầu tiên (trước H2 đầu) vào khối Cột `pm-hero-photo`: cột trái là các đoạn đó + bản sao
   khối Nút (Gọi/Zalo) lấy từ mục Liên hệ; cột phải là ảnh 16:9.
2. **Mỗi mục H2:** nếu chưa có ảnh, thêm khối Cột `pm-split` (ảnh 4:3 bên trái 40%, chữ/danh sách bên phải 60%; mục kế tiếp đảo bên bằng
   `pm-split--dao`) hoặc Thư viện `pm-photo-grid` 3 cột khi mục liệt kê nhiều loại.
   Ảnh đơn đang bị bó 760px căn giữa: bỏ kích thước cố định (Đặt lại kích thước) và chuyển vào khối Cột, hoặc thêm class `pm-anh-rong`.
3. **FAQ:** khối Cột `pm-faq-photo`: trái ảnh, phải các câu hỏi. Đổi từng cặp H3 + đoạn trả lời thành khối **Chi tiết (Details)**:
   tiêu đề = câu hỏi, nội dung = đoạn trả lời (chép nguyên văn).
4. **Liên hệ:** khối Nhóm `pm-contact-banner` chứa khối Cột: trái là H2 Liên hệ + đoạn mô tả + khối Nút có sẵn (kéo vào, không tạo nút mới),
   phải là ảnh thực tế.
5. Xem trước, kiểm tra mobile (thanh công cụ Xem trước > Di động), rồi Cập nhật.

### 4b. Trang template Landing (Carbon Fields)

Nội dung không nằm trong trình soạn thảo mà trong hộp **"Khối nội dung"** (danh sách khối dọc bên trái). Mở từng khối và xem trường thật
(theme đang chạy có thể có nhiều trường hơn mô tả dưới đây):

| Khối (section trên trang) | Cách thêm ảnh |
|---|---|
| Hero dịch vụ (`pm-lp-hero`) | Trường "Ảnh minh hoạ": đặt ảnh thực tế 16:9 đẹp nhất. Đây là ảnh đầu trang. |
| Giới thiệu / nội dung (`pm-lp-intro-sec`, có H2) | Trường Rich text: chèn ảnh ở đầu nội dung (nút Thêm Media), hoặc dán HTML "ảnh cạnh chữ" `pm-split-html` (xem 03). |
| Quy trình (`pm-lp-process-sec`) | Trường "Ảnh minh hoạ" của khối (đang trống). |
| Form liên hệ (`pm-lp-form-sec`, H2 "Liên hệ…" / "Gửi thông tin…") | Trường "Ảnh minh hoạ" của khối form (đang trống). |
| Thư viện ảnh (`pm-lp-gallery-sec`) | Đã có ảnh; thay ảnh minh họa bằng ảnh thật nếu có. |
| Thẻ (`pm-lp-cards-sec`), Cam kết (`pm-lp-commit-sec`), Khu vực / chi nhánh (`pm-lp-areas-sec`), FAQ (`pm-lp-faq-sec`) và khối khác **không có trường ảnh** | Thêm một khối **"Giới thiệu / nội dung" KHÔNG điền tiêu đề** ngay **sau** khối đó, nội dung là hàng ảnh `pm-anh-luoi` (xem 03). Ảnh sẽ thuộc về H2 của khối phía trên. |

Lưu ý với cách "khối không tiêu đề":
- Kiểm tra lại bằng `ra_soat_anh.py` rằng ảnh được tính cho đúng H2.
- Nhìn ảnh chụp: khối mới có nền trắng, khối phía trên có thể nền xám nhạt (`--alt`); nếu trông rời rạc thì báo người dùng.
- Cách đẹp hơn lâu dài là thêm trường "Ảnh" cho các khối Thẻ/Cam kết/Khu vực/FAQ trong theme. Việc này **phải hỏi người dùng** và cần
  lấy file theme đang chạy trên website (repo GitHub chưa khớp), không tự làm.

### 4c. Trang HTML `.pm-lp` trong nội dung

Mở trình soạn mã (Ctrl+Shift+Alt+M hoặc menu ⋮ > Trình soạn mã). Chỉ chèn thẻ `<figure><img …></figure>` / khối ảnh vào trong
section tương ứng, giữ nguyên `<style>`, class và script có sẵn. Dùng URL ảnh từ Media Library (bản 1024px hoặc full).

## 5. Kiểm tra sau khi sửa

1. `python scripts\ra_soat_anh.py <slug>`: không còn mục THIẾU, có ảnh đầu trang.
2. Trình duyệt: mở trang thật (thêm `?nocache=1`), cuộn hết, chụp **desktop 1366px** và **mobile 390px**: ít nhất phần đầu trang,
   một mục giữa trang, FAQ và Liên hệ.
3. Tự soát: ảnh đầu trang thấy ngay không cần cuộn; không có khoảng trống nửa màn hình; ảnh không bị méo, không vỡ; ảnh đúng nội dung mục;
   nút Gọi/Zalo và form vẫn chạy (bấm thử link `tel:` không cần gọi); chữ không mất câu nào so với ảnh "trước khi sửa".
4. Ghi kết quả vào `05-tien-do.md`.
5. Trang thử: gửi ảnh chụp cho người dùng và **dừng chờ duyệt**.
