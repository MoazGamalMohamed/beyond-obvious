"""signs32.py : the painted boards of film 32 (img/s32_*.png)."""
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






def poster():
    """Theia's portrait and one word."""
    W, H = 900, 1200
    im = Image.new("RGB", (W, H), (226, 196, 140))
    n = Image.effect_noise((W // 6, H // 6), 40).resize((W, H)).filter(ImageFilter.GaussianBlur(3))
    im = Image.blend(im, Image.merge("RGB", (n,) * 3), .08)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((34, 34, W - 34, H - 34), 26, outline=(110, 44, 16), width=12)
    b = Image.new("RGB", (560, 560), (170, 78, 26))
    e = ImageDraw.Draw(b)
    for i, (y, h, c) in enumerate(((0, 70, (120, 44, 18)), (110, 60, (206, 128, 52)), (205, 95, (132, 52, 20)), (350, 50, (214, 140, 60)), (440, 70, (110, 40, 16)))):
        e.polygon([(x, y + 16 * ((x // 70 + i) % 3)) for x in range(0, 631, 70)] + [(x, y + h + 14 * ((x // 70 + 2 * i) % 3)) for x in range(630, -1, -70)], fill=c)
    b = b.filter(ImageFilter.GaussianBlur(5))
    m = Image.new("L", (560, 560), 0)
    ImageDraw.Draw(m).ellipse((4, 4, 556, 556), fill=255)
    im.paste(b, (170, 130), m)
    for x in (360, 540):
        d.ellipse((x - 62, 310, x + 62, 470), fill=(246, 236, 212), outline=(70, 26, 12), width=8)
        d.ellipse((x - 26, 360, x + 34, 440), fill=(30, 16, 12))
        d.ellipse((x - 8, 372, x + 12, 392), fill=(250, 244, 230))
    d.arc((390, 480, 510, 570), 20, 160, fill=(60, 22, 10), width=12)
    f = ImageFont.truetype(FONT, 290, layout_engine=ImageFont.Layout.RAQM)
    d.text((W / 2, 935), "مفقودة", font=f, fill=(150, 40, 14), anchor="mm", direction="rtl")
    im.save("/home/user/film3d/img/s32_lost.png")


poster()
