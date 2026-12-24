"""signs37.py : the painted boards of film 37 (img/s37_*.png)."""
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
    im.save(OUT + f"s37_{name}.png")


def bug(d, x, y, s, c, e):
    """A small cicada of paper cut, seen from above."""
    for q in (-1, 1):
        d.polygon([(x + q * .08 * s, y - .16 * s), (x + q * .30 * s, y + .34 * s), (x + q * .20 * s, y + .62 * s), (x + q * .02 * s, y + .30 * s)], fill=e)
    d.ellipse((x - .13 * s, y - .30 * s, x + .13 * s, y + .10 * s), fill=c)
    d.ellipse((x - .10 * s, y - .05 * s, x + .10 * s, y + .52 * s), fill=c)
    for q in (-1, 1):
        d.ellipse((x + q * .15 * s - .055 * s, y - .33 * s, x + q * .15 * s + .055 * s, y - .22 * s), fill=RUST)


if __name__ == "__main__":
    im = paper(800, 1100, GREEN)
    d = ImageDraw.Draw(im)
    d.rectangle((26, 26, 774, 1074), outline=GOLD, width=10)
    words(d, (400, 170), "الليلة!", 230, GOLD)
    bug(d, 400, 560, 560, INK, CREAM)
    words(d, (400, 955), "زوزو", 210, CREAM)
    im.save(OUT + "s37_poster.png")
    sheet("tonight", [("الليلة!", .47, 330, RUST)], 1100, 520, CREAM, GREEN)
    sheet("tickets", [("التذاكر", .47, 260, CREAM)], 1000, 420, RUST, GOLD)
    sheet("first", [("الصف الأول", .47, 230, INK)], 1100, 460, GOLD, RUST)
    sheet("zuzu", [("زوزو", .47, 300, GOLD)], 800, 460, GREEN, GOLD)
