"""signs11.py : the painted signs of the census office (film 11) -> img/"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
F = "/home/user/howpuzzle/fonts/Lalezar-Regular.ttf"
import os, sys
if not os.path.exists(F):
    F = [os.path.join(d, "Lalezar-Regular.ttf") for d, _, f in os.walk("/tmp/wt") if "Lalezar-Regular.ttf" in f][0]
def sign(out, txt, size, bg, fg, fs, salt=False, frame=True):
    im = Image.new("RGB", size, bg)
    d = ImageDraw.Draw(im)
    if frame:
        d.rounded_rectangle((18, 18, size[0] - 18, size[1] - 18), 30, outline=fg, width=9)
    f = ImageFont.truetype(F, fs, layout_engine=ImageFont.Layout.RAQM)
    d.text((size[0] / 2, size[1] / 2), txt, font=f, fill=fg, anchor="mm", direction="rtl")
    if salt:
        r = np.random.default_rng(3)
        n = Image.fromarray((r.random((12, 40)) * 255).astype("uint8")).resize(size, Image.BICUBIC)
        a = np.asarray(im).astype("float32"); m = np.clip((np.asarray(n).astype("float32") / 255 - .56) * 5, 0, .8)[..., None]
        im = Image.fromarray((a * (1 - m) + np.array([238, 232, 214]) * m).astype("uint8"))
    im.save(out)
sign("img/s11_no.png", "مرفوض", (900, 420), (240, 227, 189), (176, 28, 12), 300)
sign("img/s11_yes.png", "مقبول", (900, 420), (240, 227, 189), (20, 120, 50), 300)
sign("img/s11_office.png", "مكتب الإحصاء", (1300, 330), (20, 66, 44), (250, 212, 120), 210)
sign("img/s11_pando.png", "باندو", (1100, 420), (250, 214, 120), (20, 66, 44), 330)
sign("img/s11_afraid.png", "خائف", (900, 420), (240, 227, 189), (176, 28, 12), 300)
sign("img/s11_dance.png", "يرقص", (900, 420), (240, 227, 189), (20, 120, 50), 300)
sign("img/s11_kids.png", "الأطفال", (1100, 420), (240, 227, 189), (20, 66, 44), 300)
sign("img/s11_old.png", "شيخ", (700, 420), (240, 227, 189), (120, 60, 14), 300)
