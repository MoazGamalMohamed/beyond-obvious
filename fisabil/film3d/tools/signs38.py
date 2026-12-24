"""signs38.py : the painted boards of film 38 (img/s38_*.png)."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = "/tmp/wt/l6/fisabil/howpuzzle/fonts/Lalezar-Regular.ttf"
OUT = "/home/user/film3d/img/"
INK, RUST, GREEN, GOLD, CREAM = (28, 40, 30), (168, 62, 18), (18, 84, 56), (236, 160, 34), (232, 212, 164)


def paper(w, h, c):
    im = Image.new("RGB", (w, h), c)
    n = Image.effect_noise((w // 6, h // 6), 40).resize((w, h)).filter(ImageFilter.GaussianBlur(3))
    return Image.blend(im, Image.merge("RGB", (n,) * 3), .08)


def words(d, xy, t, s, c):
    d.text(xy, t, font=ImageFont.truetype(FONT, s, layout_engine=ImageFont.Layout.RAQM), fill=c, anchor="mm", direction="rtl")


def sheet(name, lines, w, h, bg, frame):
    """lines: (text, y 0..1, size, colour)."""
    im = paper(w, h, bg)
    d = ImageDraw.Draw(im)
    d.rectangle((26, 26, w - 26, h - 26), outline=frame, width=10)
    for t, y, q, c in lines:
        words(d, (w / 2, h * y), t, q, c)
    im.save(OUT + f"s38_{name}.png")


def fist(d, x, y, s, c, e):
    """A round glove that flies out of broken glass."""
    for i in range(9):
        import math
        a = i * .7 + .3
        d.polygon([(x + s * .62 * math.cos(a), y + s * .62 * math.sin(a)), (x + s * 1.02 * math.cos(a + .16), y + s * 1.02 * math.sin(a + .16)), (x + s * .72 * math.cos(a + .42), y + s * .72 * math.sin(a + .42))], fill=e)
    d.ellipse((x - .48 * s, y - .48 * s, x + .48 * s, y + .48 * s), fill=c)
    d.ellipse((x - .28 * s, y - .34 * s, x + .02 * s, y - .10 * s), fill=GOLD)


if __name__ == "__main__":
    im = paper(1100, 1400, CREAM)
    d = ImageDraw.Draw(im)
    d.rectangle((40, 40, 1060, 1360), outline=INK, width=6)
    words(d, (550, 210), "هرب السجين!", 178, RUST)
    d.rectangle((70, 350, 1030, 366), fill=INK)
    d.rectangle((90, 400, 1010, 1000), fill=GREEN)
    fist(d, 550, 700, 270, RUST, CREAM)
    for i in range(6):
        d.rectangle((560 if i % 2 else 90, 1050 + 50 * i, 1010 if i % 2 == 0 else 1010, 1064 + 50 * i), fill=(120, 116, 96))
    im.save(OUT + "s38_news.png")
    sheet("breaker", [("كاسر الأصابع", .47, 230, CREAM)], 1200, 460, RUST, GOLD)
    sheet("exam", [("امتحان", .47, 300, GOLD)], 1100, 460, GREEN, GOLD)
    sheet("failed", [("رسب", .47, 330, RUST)], 800, 460, CREAM, RUST)
    sheet("name", [("فلفل", .45, 320, RUST)], 800, 460, CREAM, GOLD)
