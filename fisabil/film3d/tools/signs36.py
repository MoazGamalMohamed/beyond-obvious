"""signs36.py : the painted boards of film 36 (img/s36_*.png)."""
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
    im.save(OUT + f"s36_{name}.png")


def ink(name, t, c, w=840, h=400):
    """A rubber stamp print: a crooked frame, a word, worn ink, clear around it."""
    im = Image.new("RGBA", (w, h), (232, 212, 164, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 50, w - 40, h - 50), 46, outline=c, width=16)
    words(d, (w / 2, h * .47), t, 210, c)
    n = Image.effect_noise((w // 3, h // 3), 90).resize((w, h)).filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: 255 if v > 74 else 110)
    a = im.getchannel("A")
    im.putalpha(Image.composite(a, Image.new("L", (w, h), 0), n))
    im.rotate(3, resample=Image.BICUBIC).save(OUT + f"s36_{name}.png")


if __name__ == "__main__":
    ink("comet", "مذنّب؟", GREEN)
    ink("aster", "كويكب", RUST)
    sheet("mumu", [("مومو", .48, 330, RUST)], 900, 550, (232, 212, 164), GREEN)
    im = Image.new("RGB", (1500, 675), (232, 212, 164))
    words(ImageDraw.Draw(im), (750, 330), "أهلا يا مومو!", 300, RUST)
    im.save(OUT + "s36_welcome.png")
