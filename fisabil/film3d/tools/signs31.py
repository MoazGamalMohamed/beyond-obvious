"""signs31.py : the painted boards of film 31 (img/s31_*.png)."""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = "/tmp/wt/l6/fisabil/howpuzzle/fonts/Lalezar-Regular.ttf"


def sign(name, text, size, fg, bg, edge=None, w=1400, h=460, sub=None):
    im = Image.new("RGB", (w, h), bg)
    n = Image.effect_noise((w // 6, h // 6), 38).resize((w, h)).filter(ImageFilter.GaussianBlur(3))
    im = Image.blend(im, Image.merge("RGB", (n,) * 3), .07)
    d = ImageDraw.Draw(im)
    if edge:
        d.rounded_rectangle((26, 26, w - 26, h - 26), 34, outline=edge, width=12)
    f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM)
    d.text((w / 2, h / 2 + (0 if not sub else -50)), text, font=f, fill=fg, anchor="mm", direction="rtl")
    im.save("/home/user/film3d/img/" + name)


sign("s31_night.png", "ليلة الكذابين", 230, (255, 196, 60), (92, 24, 10), (255, 196, 60))
sign("s31_sorry.png", "نعتذر", 250, (60, 26, 12), (232, 204, 150), None, 1000, 620)
