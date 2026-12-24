"""signs35.py : the painted boards of film 35 (img/s35_*.png)."""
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


def sheet(name, lines, w, h, bg, frame):
    """lines: (text, y 0..1, size, colour)."""
    im = paper(w, h, bg)
    d = ImageDraw.Draw(im)
    d.rectangle((26, 26, w - 26, h - 26), outline=frame, width=10)
    for t, y, q, c in lines:
        words(d, (w / 2, h * y), t, q, c)
    im.save(OUT + f"s35_{name}.png")


if __name__ == "__main__":
    sheet("sale", [("بركان", .33, 250, RUST), ("للبيع", .70, 230, INK)], 900, 640, (222, 178, 108), INK)
    sheet("album", [("ألبوم", .32, 210, RUST), ("باريكو", .70, 210, GREEN)], 900, 640, (232, 212, 164), GOLD)
    sheet("card", [("بطاقة", .30, 200, GREEN), ("باريكو", .68, 220, RUST)], 900, 640, (232, 212, 164), GREEN)
    sheet("name", [("باريكوتين", .48, 250, RUST)], 1200, 400, (232, 212, 164), GREEN)
