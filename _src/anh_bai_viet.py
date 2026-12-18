"""Chuyển ảnh tải về (ChatGPT, Canva...) thành ảnh bìa bài viết: cắt 16:9, xuất webp 800 và 1600.
Cách dùng:  python3 _src/anh_bai_viet.py <file-anh-tai-ve> <ten-anh>
Ví dụ:      python3 _src/anh_bai_viet.py ~/Downloads/canva.jpg bai-viet-ke-hoach-nam
Kết quả:    assets/img/bai-viet-ke-hoach-nam-800.webp và -1600.webp; trong bài ghi  anh: bai-viet-ke-hoach-nam
"""
import os, sys
from PIL import Image

def main(src, name):
    if not name.startswith("bai-viet-"): name = "bai-viet-" + name
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img")
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if w / h > 16 / 9:                      # rộng quá: cắt hai bên
        nw = round(h * 16 / 9); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:                                   # cao quá: cắt trên dưới, giữ phần trên nhiều hơn
        nh = round(w * 9 / 16); top = (h - nh) // 3; im = im.crop((0, top, w, top + nh))
    for width, q in ((1600, 80), (800, 78)):
        f = os.path.join(out, f"{name}-{width}.webp")
        im.resize((width, width * 9 // 16), Image.LANCZOS).save(f, "WEBP", quality=q, method=6)
        print(f"{os.path.normpath(f)}  {os.path.getsize(f) // 1024} KB")
    print(f"Trong bài ghi:  anh: {name}")

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
