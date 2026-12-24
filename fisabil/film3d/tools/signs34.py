"""signs34.py : the painted boards of film 34 (img/s34_*.png)."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = "/tmp/wt/l6/fisabil/howpuzzle/fonts/Lalezar-Regular.ttf"
OUT = "/home/user/film3d/img/"
INK, RUST, GREEN, GOLD = (28, 40, 30), (168, 62, 18), (18, 84, 56), (226, 150, 30)


def paper(w, h, c=(228, 204, 150)):
    im = Image.new("RGB", (w, h), c)
    n = Image.effect_noise((w // 6, h // 6), 40).resize((w, h)).filter(ImageFilter.GaussianBlur(3))
    return Image.blend(im, Image.merge("RGB", (n,) * 3), .08)


def words(d, xy, t, s, c):
    d.text(xy, t, font=ImageFont.truetype(FONT, s, layout_engine=ImageFont.Layout.RAQM), fill=c, anchor="mm", direction="rtl")


def sheet(name, t, s, c=INK, w=900, h=640, l2=None):
    im = paper(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle((30, 30, w - 30, h - 30), outline=RUST, width=9)
    if l2:
        words(d, (w / 2, h * .32), t, s, c)
        words(d, (w / 2, h * .70), l2, s, c)
    else:
        words(d, (w / 2, h / 2), t, s, c)
    im.save(OUT + name)



def deal():
    """The contract: a title, thin lines, two empty places to sign."""
    im = paper(900, 1180)
    d = ImageDraw.Draw(im)
    d.rectangle((30, 30, 870, 1150), outline=RUST, width=10)
    words(d, (450, 190), "عقد الصلح", 200, GREEN)
    for i in range(7):
        d.line((110, 370 + 70 * i, 790 - (180 if i == 6 else 0), 370 + 70 * i), fill=(120, 96, 62), width=8)
    for x in (120, 520):
        d.line((x, 1020, x + 260, 1020), fill=INK, width=10)
    im.save(OUT + "s34_deal.png")


deal()
sheet("s34_office.png", "مكتب الصلح", 250, RUST, w=1200, h=380)
sheet("s34_file.png", "الملف", 260, GREEN, w=700, h=360)
sheet("s34_who.png", "من فاز؟", 270, RUST, w=1000, h=400)
sheet("s34_thief.png", "سارق البيض", 230, RUST, w=1100, h=380)
