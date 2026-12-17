import os
from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.abspath(__file__))

def make_icon(size, filename):
    S = size * 2
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # Latar kuning muda rounded
    d.rounded_rectangle([0, 0, S, S], radius=int(S * 0.22), fill="#FFF8B8")

    # Bola lampu
    cx, cy = S // 2, int(S * 0.43)
    r = int(S * 0.23)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#F9AB00")
    d.arc([cx - int(r*0.75), cy - int(r*0.75), cx + int(r*0.75), cy + int(r*0.75)],
          200, 340, fill="#FFF8B8", width=max(4, int(S * 0.035)))

    # Soket lampu
    d.rounded_rectangle([int(S*0.40), int(S*0.63), int(S*0.60), int(S*0.74)],
                        radius=int(S*0.03), fill="#80868B")
    d.rounded_rectangle([int(S*0.43), int(S*0.74), int(S*0.57), int(S*0.83)],
                        radius=int(S*0.03), fill="#5F6368")

    img = img.resize((size, size), Image.Resampling.LANCZOS)
    out = os.path.join(BASE, filename)
    img.save(out, "PNG")
    print("Tersimpan:", out)

if __name__ == "__main__":
    make_icon(192, "icon-192.png")
    make_icon(512, "icon-512.png")