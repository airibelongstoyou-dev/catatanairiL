import os
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMG = os.path.join(BASE, "custom_icon.png")

def generate_icons():
    if not os.path.exists(SOURCE_IMG):
        print("Error: Letakkan gambar 'custom_icon.png' di folder yang sama dulu!")
        return

    img = Image.open(SOURCE_IMG).convert("RGBA")

    # 1. Buat icon-192.png dan icon-512.png (Standar)
    img.resize((192, 192), Image.Resampling.LANCZOS).save(os.path.join(BASE, "icon-192.png"), "PNG")
    img.resize((512, 512), Image.Resampling.LANCZOS).save(os.path.join(BASE, "icon-512.png"), "PNG")

    # 2. Buat icon-maskable.png (Diberi margin aman 15% agar tidak terpotong launcher Android)
    maskable_bg = Image.new("RGBA", (512, 512), "#F5F5F5") # Warna latar bisa diganti sesuai warna tepi gambarmu
    inner_size = int(512 * 0.76)
    img_small = img.resize((inner_size, inner_size), Image.Resampling.LANCZOS)
    offset = (512 - inner_size) // 2
    maskable_bg.paste(img_small, (offset, offset), img_small)
    maskable_bg.save(os.path.join(BASE, "icon-maskable.png"), "PNG")

    print("Berhasil! Semua ikon baru siap di-upload ke GitHub.")

if __name__ == "__main__":
    generate_icons()
