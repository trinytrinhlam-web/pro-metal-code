# Prompt Google Flow

Chỉ tạo ảnh bằng Flow cho mục **không có ảnh thực tế phù hợp** (đã tìm trong `E:\OneDrive\Desktop\Images Iron door` và Media Library).
Mở https://labs.google/fx/tools/flow, **để người dùng tự đăng nhập** tài khoản Google. Chọn chế độ tạo **ảnh** (không phải video).

## Cách dùng

1. Chọn tỉ lệ khung hình trong cài đặt của Flow: **16:9** cho ảnh đầu trang, **4:3** cho ảnh trong mục.
   Nếu Flow không có 4:3 thì tạo 16:9 rồi cắt bằng `chuyen_webp.py --ty-le 4:3` (chủ thể đặt giữa khung).
2. Prompt = **[Cảnh]** (theo mục) + **[Khối phong cách chung]** bên dưới. Viết tiếng Anh cho ổn định.
3. Tạo 2–4 bản, chọn bản thật nhất. **Loại bỏ** nếu có: chữ/logo/biển hiệu đọc được, tay hoặc ngón tay lạ, mặt méo, sắt cong vô lý,
   cửa không có bản lề/ray, bóng đổ sai hướng, vật thể lơ lửng, đồ vật không có ở Việt Nam. Không đạt thì sửa prompt, tạo lại.
4. Tải về bản lớn nhất, chạy `chuyen_webp.py` với tên có hậu tố `-minh-hoa`, tải lên Media Library, chú thích **"Ảnh minh họa"**.
5. Ghi prompt đã dùng vào `05-tien-do.md` (bắt buộc, người dùng cần trong báo cáo).

## Khối phong cách chung (dán cuối mọi prompt)

```
Photorealistic documentary photograph that looks like a real on-site photo, natural colors, true-to-life metal and concrete textures,
subtle real-world imperfections, realistic dust and wear, sharp focus on the main subject. Location: Ho Chi Minh City, Vietnam.
No text, no letters, no numbers, no logos, no watermark; any shop signs are far away, blurred and unreadable.
Anatomically correct people, natural hands with five fingers, no extra or missing limbs, no distorted faces.
No fantasy, no surreal objects, no CGI or 3D render look, no oversaturated HDR.
```

Khi có thợ trong ảnh, thêm đồng phục:

```
The Pro-Metal worker wears a plain black short-sleeve polo shirt with a white collar and white sleeve trim (no print, no logo),
dark grey work trousers, safety shoes and work gloves.
```

## Gợi ý chung theo bối cảnh

- Bối cảnh: nhà phố 3–4 tầng mặt tiền hẹp, hẻm bê tông 3–4 m, xe máy dựng gần, dây điện trên cao (mờ), cây kiểng chậu, gạch men nền.
- Vật liệu nói rõ: `black powder-coated steel` (sắt sơn tĩnh điện), `mirror-polished 304 stainless steel` / `brushed 304 stainless steel`,
  `Xingfa aluminium frame with tempered glass`, `corrugated metal roofing sheets` (tôn), `galvanized steel` (mạ kẽm).
- Máy ảnh: `shot on a full-frame camera, 35mm lens, f/5.6` (ảnh toàn cảnh), `50mm lens, f/4` (cảnh vừa), `85mm lens, f/2.8` (cận cảnh),
  góc `eye-level` hoặc `slightly low angle`. Ánh sáng: `soft morning light around 8 am`, `bright overcast midday`, `warm late afternoon light around 4 pm`.

## Thư viện cảnh theo kiểu mục (thay {SẢN PHẨM})

| Kiểu mục | [Cảnh] |
|---|---|
| Đầu trang 16:9 | `Wide eye-level photo of a newly installed {SẢN PHẨM} on the front of a narrow 3-storey townhouse in a Ho Chi Minh City alley, morning light around 8 am, 35mm lens, f/5.6, 16:9.` |
| Các loại / hạng mục | `Medium shot of a {SẢN PHẨM} installed at a Vietnamese townhouse, showing the whole product and its frame clearly, bright overcast light, 50mm lens, 4:3.` |
| Vật liệu, cấu tạo | `Close-up of {chi tiết: square hollow steel tubes / heavy hinge / sliding track and wheel / lock bracket} on a workshop table, metal texture visible, side window light, 85mm lens, f/4, 4:3.` |
| Khảo sát, đo | `A Pro-Metal worker measuring the opening for a {SẢN PHẨM} with a steel tape measure while the homeowner watches, in front of a townhouse, eye-level, 50mm lens, soft morning light, 4:3.` |
| Gia công, quy trình | `A Pro-Metal worker MIG-welding the frame of a {SẢN PHẨM} in a small metal workshop in Ho Chi Minh City, welding mask down, a few sparks, workbench and steel profiles around, 35mm lens, 4:3.` |
| Lắp đặt | `Two Pro-Metal workers installing a {SẢN PHẨM} at a townhouse entrance, one holding a level, drill and clamps visible, late afternoon light, 35mm lens, 4:3.` |
| Sơn, chống gỉ | `A Pro-Metal worker spray-painting grey anti-rust primer on a steel frame laid on trestles in a ventilated workshop, wearing a respirator mask, 50mm lens, 4:3.` |
| Chi phí, báo giá | `A Pro-Metal worker and a homeowner standing at a {SẢN PHẨM}, the worker pointing at the frame and hinge while explaining options, no papers with text, 50mm lens, bright overcast light, 4:3.` |
| Bảo trì | `Close-up of a gloved hand applying lubricant to the {hinge / sliding track / wheel} of a {SẢN PHẨM}, 85mm lens, shallow depth of field, 4:3.` |
| Phạm vi phục vụ | `A Pro-Metal worker riding a motorbike through a narrow Ho Chi Minh City alley carrying a folding ladder and a toolbox, motion slightly blurred background, morning light, 35mm lens, 4:3.` |
| Cam kết, bàn giao | `A homeowner testing a newly installed {SẢN PHẨM} while a Pro-Metal worker stands beside it, both relaxed, warm late afternoon light, 50mm lens, 4:3.` |
| Câu hỏi thường gặp | `A Pro-Metal worker explaining to a middle-aged Vietnamese homeowner beside a {SẢN PHẨM}, holding a small hinge sample, friendly conversation, 50mm lens, f/4, 4:3.` |
| Liên hệ | (ưu tiên tuyệt đối ảnh thật đẹp nhất) `Wide shot of a finished {SẢN PHẨM} at a clean townhouse facade at golden hour, 35mm lens, 4:3.` |

{SẢN PHẨM} mẫu: `black powder-coated two-leaf swing steel gate`, `black powder-coated steel sliding gate on a floor track`,
`steel folding grille door (accordion gate) at a shopfront`, `aluminium roller shutter door at a shopfront`,
`black powder-coated steel staircase railing`, `corrugated metal roof on a steel truss`, `steel-framed awning with corrugated polycarbonate sheets`,
`mirror-polished 304 stainless steel gate`, `Xingfa aluminium four-panel glass door`.

---

## Prompt đầy đủ cho trang thử: thiet-ke-thi-cong-sua-chua-cua-sat-hcm

Chỉ dùng cho mục không tìm được ảnh thật. Mỗi prompt dưới đây đã ghép sẵn [Cảnh]; nhớ dán thêm **Khối phong cách chung** (+ đồng phục nếu có thợ).

1. **Đầu trang (16:9)**: `Wide eye-level photo of a newly installed black powder-coated two-leaf swing steel gate with simple vertical bars on the front of a narrow 3-storey townhouse in a Ho Chi Minh City concrete alley, potted plants beside the gate, a parked motorbike slightly out of focus, soft morning light around 8 am, shot on a full-frame camera, 35mm lens, f/5.6, 16:9.`
2. **Các hạng mục cửa – cổng sắt (lưới 3 ảnh, 4:3)**:
   - `Medium shot of a black powder-coated steel sliding gate on a floor track in front of a Vietnamese townhouse, bright overcast light, 50mm lens, 4:3.`
   - `Medium shot of a dark grey powder-coated steel main door with a lower solid panel and upper bars at a townhouse entrance, eye-level, 50mm lens, 4:3.`
   - `Medium shot of black powder-coated steel window grilles on the facade of a Ho Chi Minh City townhouse, slightly low angle, 50mm lens, 4:3.`
3. **Vật liệu và cấu tạo cần ghi rõ**: `Close-up of square hollow steel tubes, a heavy-duty barrel hinge and a lock bracket laid on a worn steel workbench in a small workshop, visible metal texture and cut edges, soft side light from a window, 85mm lens, f/4, 4:3.`
4. **Khảo sát trước khi gia công**: `A Pro-Metal worker measuring the width of a gate opening with a steel tape measure at a townhouse in a Ho Chi Minh City alley, the homeowner watching beside him, eye-level, 50mm lens, soft morning light, 4:3.`
5. **Quy trình làm cửa – cổng sắt**: `A Pro-Metal worker MIG-welding the frame of a steel gate laid flat on trestles in a small metal workshop in Ho Chi Minh City, welding mask down, a few bright sparks, steel profiles stacked in the background, 35mm lens, 4:3.`
6. **Sơn và chống gỉ**: `A Pro-Metal worker spray-painting grey anti-rust primer on a welded steel gate frame laid on trestles in a ventilated workshop, wearing a respirator mask and gloves, fine paint mist visible, 50mm lens, 4:3.`
7. **Chi phí phụ thuộc vào đâu?**: `A Pro-Metal worker and a homeowner standing at an old rusty steel gate of a townhouse, the worker pointing at the hinge and frame size while explaining options, no papers with text, bright overcast light, 50mm lens, 4:3.`
8. **Phạm vi phục vụ**: `A Pro-Metal worker riding a motorbike through a narrow Ho Chi Minh City alley carrying a folding aluminium ladder and a toolbox, houses with steel gates on both sides, morning light, 35mm lens, 4:3.`
9. **Cam kết làm việc**: `A homeowner opening a newly installed black powder-coated steel swing gate for the first time while a Pro-Metal worker stands beside it, both relaxed and smiling naturally, warm late afternoon light around 4 pm, 50mm lens, 4:3.`
10. **Câu hỏi thường gặp**: `A Pro-Metal worker explaining to a middle-aged Vietnamese homeowner beside a black steel sliding gate, holding a small gate wheel sample in his gloved hand, friendly conversation, 50mm lens, f/4, 4:3.`
11. **Liên hệ** (chỉ khi thật sự không có ảnh thật): `Wide shot of a finished black powder-coated two-leaf steel gate on a clean townhouse facade in Ho Chi Minh City at golden hour, gate slightly open, 35mm lens, 4:3.`
