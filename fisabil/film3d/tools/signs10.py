"""signs10.py : the painted signs of the hotel (film 10) -> img/"""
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
sign("img/s_view.png", "إطلالة على البحر", (1200, 360), (250, 214, 120), (10, 92, 96), 190)
sign("img/s_view2.png", "إطلالة على البحر", (1200, 360), (206, 176, 110), (22, 80, 80), 190, True)
sign("img/s_hotel.png", "فندق برغي", (1400, 330), (140, 28, 14), (255, 214, 120), 250)
