# Mẫu bố cục

Xem ảnh dựng thử trong `anh-mau/` để biết kết quả mong muốn. CSS cho mọi mẫu dưới đây nằm trong `bo-cuc.css`
(dán một lần vào Giao diện > Tùy biến > CSS bổ sung).

**Cách dựng an toàn nhất là dùng giao diện trình soạn thảo**: chèn khối, rồi ở thanh bên phải > Nâng cao >
"Lớp CSS bổ sung" gõ tên class. Mã khối bên dưới chỉ để tham khảo hoặc dán vào Trình soạn mã; nếu WordPress báo khối lỗi
thì chọn "Khôi phục khối". Thay `ID`, `URL`, `ALT` bằng giá trị thật trong Media Library (nên dùng URL bản `-1024x…`).

Màu, bo góc, đổ bóng lấy theo biến của theme (`--pm-brand`, `--pm-accent`, `--pm-r-md`…), không tự đặt màu khác.

---

## A. Trang Gutenberg (template mặc định)

### A1. Ảnh đầu trang — khối Cột, class `pm-hero-photo`

Cột trái 48%: các đoạn giới thiệu có sẵn (di chuyển vào, không sửa chữ) + bản sao khối Nút Gọi/Zalo của mục Liên hệ.
Cột phải 52%: ảnh thực tế 16:9. Trên mobile ảnh tự lên trên chữ.

```html
<!-- wp:columns {"verticalAlignment":"center","className":"pm-hero-photo"} -->
<div class="wp-block-columns are-vertically-aligned-center pm-hero-photo"><!-- wp:column {"verticalAlignment":"center","width":"48%"} -->
<div class="wp-block-column is-vertically-aligned-center" style="flex-basis:48%"><!-- wp:paragraph -->
<p>(đoạn giới thiệu có sẵn)</p>
<!-- /wp:paragraph -->

<!-- (dán bản sao khối Nút Gọi 03.4444.07.17 / Nhắn Zalo ở đây) --></div>
<!-- /wp:column -->

<!-- wp:column {"verticalAlignment":"center","width":"52%"} -->
<div class="wp-block-column is-vertically-aligned-center" style="flex-basis:52%"><!-- wp:image {"id":ID,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="URL" alt="ALT" class="wp-image-ID"/></figure>
<!-- /wp:image --></div>
<!-- /wp:column --></div>
<!-- /wp:columns -->
```

Nếu đoạn giới thiệu quá dài (trên 3 đoạn): để đoạn đầu trong cột trái, các đoạn còn lại ngay dưới khối Cột.

### A2. Ảnh cạnh chữ — khối Cột, class `pm-split` (đảo bên: thêm `pm-split--dao`)

Ngay dưới H2. Cột ảnh 40% (ảnh 4:3), cột chữ 60% (đoạn văn / danh sách có sẵn của mục). Các mục liên tiếp nên xen kẽ trái/phải.

```html
<!-- wp:columns {"className":"pm-split"} -->
<div class="wp-block-columns pm-split"><!-- wp:column {"width":"40%"} -->
<div class="wp-block-column" style="flex-basis:40%"><!-- wp:image {"id":ID,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="URL" alt="ALT" class="wp-image-ID"/></figure>
<!-- /wp:image --></div>
<!-- /wp:column -->

<!-- wp:column {"width":"60%"} -->
<div class="wp-block-column" style="flex-basis:60%"><!-- (danh sách / đoạn văn có sẵn của mục) --></div>
<!-- /wp:column --></div>
<!-- /wp:columns -->
```

### A3. Lưới ảnh — khối Thư viện, class `pm-photo-grid`, 3 cột, bật "Cắt ảnh cho vừa"

Dùng khi mục liệt kê nhiều loại (ví dụ "Các hạng mục…"): 3 hoặc 6 ảnh, mỗi ảnh một loại.

```html
<!-- wp:gallery {"columns":3,"linkTo":"none","className":"pm-photo-grid"} -->
<figure class="wp-block-gallery has-nested-images columns-3 is-cropped pm-photo-grid"><!-- wp:image {"id":ID,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="URL" alt="ALT" class="wp-image-ID"/></figure>
<!-- /wp:image -->
<!-- (lặp lại khối ảnh) --></figure>
<!-- /wp:gallery -->
```

### A4. Sửa ảnh đơn bị bó hẹp / lệch

Ảnh đang có `width:760px` (Kích thước ảnh tùy chỉnh): chọn ảnh > thanh bên > Đặt lại kích thước, rồi chuyển vào mẫu A2,
hoặc thêm class `pm-anh-rong` để ảnh rộng hết cột, tỉ lệ 16:9. Ảnh dọc có nền mờ hai bên (đã ghép sẵn trong file): thay bằng ảnh gốc
đã cắt 4:3 bằng `chuyen_webp.py`.

### A5. FAQ có ảnh — khối Cột, class `pm-faq-photo`

Cột trái 36%: ảnh 4:3 (thợ tư vấn cho chủ nhà / sản phẩm đã lắp); trên desktop ảnh dính khi cuộn.
Cột phải 64%: mỗi câu hỏi là một khối **Chi tiết (Details)**: phần tóm tắt = câu hỏi (chép nguyên văn từ H3 cũ),
nội dung = đoạn trả lời (chép nguyên văn). Câu đầu tiên để mở sẵn. Xóa cặp H3 + đoạn cũ **sau khi** đã chép đủ.

```html
<!-- wp:columns {"className":"pm-faq-photo"} -->
<div class="wp-block-columns pm-faq-photo"><!-- wp:column {"width":"36%"} -->
<div class="wp-block-column" style="flex-basis:36%"><!-- wp:image {"id":ID,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="URL" alt="ALT" class="wp-image-ID"/></figure>
<!-- /wp:image --></div>
<!-- /wp:column -->

<!-- wp:column {"width":"64%"} -->
<div class="wp-block-column" style="flex-basis:64%"><!-- wp:details {"showContent":true} -->
<details class="wp-block-details" open><summary>Câu hỏi 1 (nguyên văn)</summary><!-- wp:paragraph -->
<p>Trả lời 1 (nguyên văn)</p>
<!-- /wp:paragraph --></details>
<!-- /wp:details -->

<!-- wp:details -->
<details class="wp-block-details"><summary>Câu hỏi 2 (nguyên văn)</summary><!-- wp:paragraph -->
<p>Trả lời 2 (nguyên văn)</p>
<!-- /wp:paragraph --></details>
<!-- /wp:details --></div>
<!-- /wp:column --></div>
<!-- /wp:columns -->
```

### A6. Banner Liên hệ — khối Nhóm, class `pm-contact-banner`

Nền xanh navy của thương hiệu, chữ trắng. Bên trong là khối Cột: trái 58% = H2 "Liên hệ…" + đoạn mô tả + **khối Nút có sẵn**
(Gọi 03.4444.07.17 + Nhắn Zalo; kéo khối cũ vào, không tạo lại); phải 42% = ảnh thực tế 4:3. Mobile: ảnh lên trên, nút rộng hết.

```html
<!-- wp:group {"className":"pm-contact-banner"} -->
<div class="wp-block-group pm-contact-banner"><!-- wp:columns {"verticalAlignment":"center"} -->
<div class="wp-block-columns are-vertically-aligned-center"><!-- wp:column {"verticalAlignment":"center","width":"58%"} -->
<div class="wp-block-column is-vertically-aligned-center" style="flex-basis:58%"><!-- (H2 Liên hệ có sẵn) -->
<!-- (đoạn mô tả có sẵn) -->
<!-- (khối Nút Gọi / Zalo có sẵn) --></div>
<!-- /wp:column -->

<!-- wp:column {"verticalAlignment":"center","width":"42%"} -->
<div class="wp-block-column is-vertically-aligned-center" style="flex-basis:42%"><!-- wp:image {"id":ID,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="URL" alt="ALT" class="wp-image-ID"/></figure>
<!-- /wp:image --></div>
<!-- /wp:column --></div>
<!-- /wp:columns --></div>
<!-- /wp:group -->
```

Nếu trang không có sẵn khối Nút ở mục Liên hệ thì thêm khối HTML tùy chỉnh dùng nút của theme:

```html
<p><a class="pm-btn pm-btn--call pm-btn--lg" href="tel:0344440717"><span>Gọi 03.4444.07.17</span></a>
<a class="pm-btn pm-btn--zalo pm-btn--lg" href="https://zalo.me/0344440717" target="_blank" rel="nofollow noopener"><span>Nhắn Zalo</span></a></p>
```

---

## B. Trang template Landing (Carbon Fields, Rich text)

Sửa trong tab **Văn bản / Text** của trường Rich text (không dùng tab Trực quan cho đoạn HTML này, vì nó có thể làm hỏng thẻ `div`).

### B1. Ảnh cạnh chữ trong khối có H2 — `pm-split-html`

Bọc nội dung cũ của khối vào cột phải, thêm ảnh vào cột trái:

```html
<div class="pm-split-html">
<figure><img src="URL-1024" alt="ALT" width="1024" height="768" loading="lazy"></figure>
<div>
(nội dung cũ của khối, giữ nguyên)
</div>
</div>
```

### B2. Hàng ảnh cho khối không có trường ảnh — `pm-anh-luoi`

Thêm một khối "Giới thiệu / nội dung" **không có tiêu đề** ngay sau khối Thẻ / Cam kết / Khu vực / FAQ, nội dung:

```html
<div class="pm-anh-luoi">
<figure><img src="URL-1" alt="ALT-1" width="1024" height="768" loading="lazy"></figure>
<figure><img src="URL-2" alt="ALT-2" width="1024" height="768" loading="lazy"></figure>
<figure><img src="URL-3" alt="ALT-3" width="1024" height="768" loading="lazy"><figcaption>Ảnh minh họa</figcaption></figure>
</div>
```

2 ảnh: dùng `class="pm-anh-luoi pm-anh-luoi--2"`. `figcaption` "Ảnh minh họa" chỉ cho ảnh tạo bằng AI.
Sau khi lưu, chạy `ra_soat_anh.py` để chắc ảnh được tính cho đúng H2 phía trên, và xem ảnh chụp để chắc khối mới không trông rời rạc.
