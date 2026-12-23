import os
from PIL import Image, ImageDraw, ImageFont
import numpy as np

FONT_DIR = r"C:\Windows\Fonts"
ROOT = r"D:\Pustaka Quran Hadis\Pustaka\landing-src"
MASTER = os.path.join(ROOT, "logo-master.png")
SCALE = 5
WARNA = "#0E8579"   # teal logo (sampel badan logo: ~#0E8579 / median #0B7C7A)

def potong(img):
    a = np.array(img); ys, xs = np.where(a[:, :, 3] > 0)
    return img.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))

def teks_img(font, teks, warna, x_pad=20):
    a, d = font.getmetrics()
    img = Image.new("RGBA", (int(round(font.getlength(teks))) + 2 * x_pad, a + d + 40), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((x_pad, 20), teks, font=font, fill=warna)
    return potong(img)

def skala_lebar(img, lebar):
    return img.resize((lebar, max(1, round(img.height * lebar / img.width))), Image.LANCZOS)

f_b = ImageFont.truetype(os.path.join(FONT_DIR, "segoeuib.ttf"), 21 * SCALE)
f_l = ImageFont.truetype(os.path.join(FONT_DIR, "segoeuil.ttf"), 21 * SCALE)
f_t = ImageFont.truetype(os.path.join(FONT_DIR, "segoeui.ttf"), 12 * SCALE)

# ---------- 1) wordmark sahaja (tanpa v1.0.0) ----------
p = 12 * SCALE
t1, t2 = "Pustaka", "Hadith"
w1, w2 = f_b.getlength(t1), f_l.getlength(t2)
a1, d1 = f_b.getmetrics(); a2, d2 = f_l.getmetrics()
asc, desc = max(a1, a2), max(d1, d2)
wm = Image.new("RGBA", (int(round(w1 + w2)) + 2 * p, asc + desc + 2 * p), (0, 0, 0, 0))
d = ImageDraw.Draw(wm)
d.text((p, p), t1, font=f_b, fill=WARNA)
d.text((p + w1, p), t2, font=f_l, fill=WARNA)

out1 = os.path.join(ROOT, "logo-wordmark.png")
wm.save(out1)
print("1)", out1, wm.size, os.path.getsize(out1), "bait")

# ---------- 2) logo + wordmark + tagline ----------
master = Image.open(MASTER).convert("RGBA")
a = np.array(master); ys, xs = np.where(a[:, :, 3] > 20)
ikon = master.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
IW, IH = ikon.size
wm2 = skala_lebar(potong(wm), IW)
tg2 = skala_lebar(teks_img(f_t, "Perpustakaan Hadis Digital Anda", WARNA), IW)
gap1, gap2 = round(IH * 0.045), round(IH * 0.030)
H = IH + gap1 + wm2.height + gap2 + tg2.height
k = Image.new("RGBA", (IW, H), (0, 0, 0, 0))
k.paste(ikon, (0, 0)); k.paste(wm2, (0, IH + gap1)); k.paste(tg2, (0, IH + gap1 + wm2.height + gap2))
out2 = os.path.join(ROOT, "logo-stacked.png")
k.save(out2)
print("2)", out2, k.size, os.path.getsize(out2), "bait")

# semakan warna & penjajaran
for nama, img in (("wordmark", wm), ("stacked", k)):
    arr = np.array(img)
    op = arr[arr[:, :, 3] > 200][:, :3]
    print(nama, "warna median", "#%02X%02X%02X" % tuple(np.median(op, axis=0).astype(int)))
for nama, (y0, y1) in {"ikon": (0, IH), "wordmark": (IH + gap1, IH + gap1 + wm2.height), "tagline": (IH + gap1 + wm2.height + gap2, H)}.items():
    b = arr[y0:y1]; ys3, xs3 = np.where(b[:, :, 3] > 20)
    print("  ", nama, "x", xs3.min(), "-", xs3.max(), "lebar", xs3.max() - xs3.min() + 1, "/", IW)
