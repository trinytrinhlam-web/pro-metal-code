#!/usr/bin/env python3
"""Đổi tên chuẩn SEO + nén ảnh sang WebP (~1600px) trước khi tải lên WordPress.

Cần: Python 3 và Pillow  ->  pip install pillow

Cách dùng (Windows, PowerShell):
    python chuyen_webp.py "E:\\OneDrive\\Desktop\\Images Iron door\\IMG_1234.jpg" cong-sat-2-canh-nha-pho-binh-tan
    python chuyen_webp.py anh.jpg ten-file --ty-le 16:9      # cắt giữa về 16:9 (ảnh đầu trang)
    python chuyen_webp.py anh.jpg ten-file --ty-le 4:3       # cắt giữa về 4:3 (ảnh trong mục)
    python chuyen_webp.py anh.jpg ten-file --rong 1600 --chat-luong 80 --ra "E:\\OneDrive\\Desktop\\Images Iron door\\_webp"

Mặc định: cạnh dài tối đa 1600px, chất lượng 80, lưu vào thư mục "_webp" cạnh ảnh gốc.
Ảnh gốc KHÔNG bị sửa. Tên file: tự bỏ dấu, chữ thường, nối bằng gạch ngang.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Thiếu Pillow. Cài bằng: pip install pillow")


def slugify(text):
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return re.sub(r"-{2,}", "-", text)


def crop_ratio(img, ratio):
    w, h = img.size
    rw, rh = (float(x) for x in ratio.split(":"))
    target = rw / rh
    if abs(w / h - target) < 0.01:
        return img
    if w / h > target:  # quá ngang -> cắt hai bên
        nw = int(h * target)
        x = (w - nw) // 2
        return img.crop((x, 0, x + nw, h))
    nh = int(w / target)  # quá dọc -> cắt trên dưới (lệch lên 1/3 để giữ phần chính)
    y = (h - nh) // 3
    return img.crop((0, y, w, y + nh))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("anh", help="đường dẫn ảnh gốc (jpg/png/webp/heic đã đổi sang jpg)")
    ap.add_argument("ten", help="tên file mong muốn, có dấu cũng được, sẽ tự bỏ dấu")
    ap.add_argument("--rong", type=int, default=1600, help="cạnh dài tối đa (px), mặc định 1600")
    ap.add_argument("--chat-luong", type=int, default=80, help="chất lượng WebP, mặc định 80")
    ap.add_argument("--ty-le", default=None, help="cắt về tỉ lệ, ví dụ 16:9 hoặc 4:3")
    ap.add_argument("--ra", default=None, help="thư mục lưu; mặc định <thư mục ảnh gốc>/_webp")
    a = ap.parse_args()

    src = Path(a.anh)
    out_dir = Path(a.ra) if a.ra else src.parent / "_webp"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / (slugify(Path(a.ten).stem) + ".webp")

    img = ImageOps.exif_transpose(Image.open(src))  # xoay đúng chiều theo EXIF
    img = img.convert("RGB")
    if a.ty_le:
        img = crop_ratio(img, a.ty_le)
    img.thumbnail((a.rong, a.rong), Image.LANCZOS)
    img.save(out, "WEBP", quality=a.chat_luong, method=6)  # không chép EXIF/GPS
    kb = out.stat().st_size / 1024
    print(f"{out}  {img.size[0]}x{img.size[1]}  {kb:.0f} KB")
    if kb > 400:
        print("  ! Hơi nặng: thử --chat-luong 72")


if __name__ == "__main__":
    main()
