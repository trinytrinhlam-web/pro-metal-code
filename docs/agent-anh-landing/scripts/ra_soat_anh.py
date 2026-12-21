#!/usr/bin/env python3
"""Rà soát ảnh theo từng mục H2 của landing page suachuacuasat.com.

Chỉ dùng thư viện chuẩn Python 3 (không cần cài thêm). Đọc HTML do máy chủ
trả về, nên ảnh lazy-load vẫn được đếm (thẻ <img> có sẵn trong HTML).

Cách dùng:
    python ra_soat_anh.py                      # rà tất cả trang trong danh sách
    python ra_soat_anh.py cua-nhom-kinh-xingfa # rà một hoặc vài slug
    python ra_soat_anh.py --md bao-cao.md      # ghi thêm báo cáo Markdown

Mỗi trang in ra:
  - có ảnh trước H2 đầu tiên không (ảnh đầu trang),
  - từng H2 và số ảnh trong mục đó, mục nào 0 ảnh thì đánh dấu THIẾU,
  - ảnh có alt rỗng, ảnh ghi "Ảnh minh họa".
"""
import sys
import urllib.request
from html.parser import HTMLParser

SITE = "https://suachuacuasat.com/"
SLUGS = [
    "lam-cua-keo-tphcm", "thiet-ke-thi-cong-sua-chua-cua-sat-hcm", "bao-gia-cua-sat",
    "sua-chong-dot-mai-ton", "lan-can-cau-thang-sat", "lam-mai-hien-tphcm",
    "dich-vu-sua-chua-cua-sat-tai-nha-hcm", "sua-cua-keo-tphcm", "tho-han-sat-tai-nha-tphcm",
    "cua-cong-inox", "cua-nhom-kinh-xingfa", "cua-keo-cua-xep-nhom", "vach-kinh-mat-dung-nhom",
    "mai-che-khung-inox", "lan-can-cau-thang-inox", "sua-lan-can-cau-thang", "tho-han-inox-tai-nha",
    "thi-cong-nha-xuong", "sua-mai-hien-mai-che", "sua-cua-nhom-kinh", "thi-cong-vach-ngan-panel-tphcm",
]


class Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = 0
        self.in_h = None
        self.h_text = ""
        self.sections = [["(đầu trang, trước H2 đầu tiên)", []]]
        self.h1 = ""
        self.captions = 0
        self._cap = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.in_main += 1
        if not self.in_main:
            return
        if tag in ("h1", "h2"):
            self.in_h, self.h_text = tag, ""
        elif tag == "img":
            src = a.get("src") or a.get("data-src") or ""
            if src.startswith("data:") or src.endswith(".svg"):
                return  # bỏ icon SVG / placeholder
            self.sections[-1][1].append((src.rsplit("/", 1)[-1], (a.get("alt") or "").strip()))
        elif tag == "figcaption":
            self._cap = True

    def handle_endtag(self, tag):
        if tag == "main" and self.in_main:
            self.in_main -= 1
        if tag == self.in_h:
            text = " ".join(self.h_text.split())
            if tag == "h1":
                self.h1 = text
            else:
                self.sections.append([text, []])
            self.in_h = None
        if tag == "figcaption":
            self._cap = False

    def handle_data(self, data):
        if self.in_h:
            self.h_text += data
        if self._cap and "minh họa" in data.lower():
            self.captions += 1


def fetch(slug):
    req = urllib.request.Request(SITE + slug.strip("/") + "/", headers={"User-Agent": "Mozilla/5.0 (ra-soat-anh)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def scan(slug):
    p = Scan()
    p.feed(fetch(slug))
    return p


def main(argv):
    md_path = None
    if "--md" in argv:
        i = argv.index("--md")
        md_path = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    slugs = argv or SLUGS
    md = ["# Rà soát ảnh theo mục H2\n"]
    for slug in slugs:
        try:
            p = scan(slug)
        except Exception as e:  # noqa: BLE001
            print(f"\n== {slug}: LỖI tải trang: {e}")
            continue
        head, rest = p.sections[0], p.sections[1:]
        missing = [s for s in rest if not s[1]]
        print(f"\n== {slug}  |  H1: {p.h1}")
        print(f"   Ảnh đầu trang (trước H2 đầu): {'CÓ' if head[1] else 'KHÔNG'} ({len(head[1])})")
        md.append(f"\n## {slug}\n\n- Ảnh đầu trang: {'có' if head[1] else '**không**'}\n"
                  f"- Mục H2: {len(rest)}, thiếu ảnh: **{len(missing)}**\n")
        for title, imgs in rest:
            flag = "THIẾU" if not imgs else f"{len(imgs)} ảnh"
            print(f"   [{flag:>6}] {title}")
            md.append(f"- [{'x' if imgs else ' '}] {title} ({len(imgs)} ảnh)")
        no_alt = [s for sec in p.sections for s in sec[1] if not s[1]]
        if no_alt:
            print(f"   ! {len(no_alt)} ảnh alt rỗng: " + ", ".join(n for n, _ in no_alt[:6]))
            md.append(f"\n- Ảnh alt rỗng: {len(no_alt)}")
        print(f"   Chú thích 'Ảnh minh họa': {p.captions}")
    if md_path:
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(md) + "\n")
        print(f"\nĐã ghi {md_path}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
