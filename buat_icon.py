import os
from PIL import Image, ImageOps

BASE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(BASE, "logo_baru.png")   # ganti nama file gambarmu di sini

def buat_ikon(path, size, output_name):
    img = Image.open(path).convert("RGBA")
    # Potong tengah jadi kotak 1:1
    img = ImageOps.fit(img, (size, size), method=Image.Resampling.LANCZOS)
    out = os.path.join(BASE, output_name)
    img.save(out, "PNG")
    print("Tersimpan:", out)

if __name__ == "__main__":
    if not os.path.exists(INPUT):
        print("File tidak ditemukan:", INPUT)
    else:
        buat_ikon(INPUT, 192, "icon-192.png")
        buat_ikon(INPUT, 512, "icon-512.png")