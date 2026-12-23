"""signs12.py : the painted words of film 12 -> img/ (run in fisabil/film3d)"""
import runpy, sys
src = open(sys.path[0] + "/signs11.py").read().split('sign("img')[0]
exec(src)
sign("img/s12_shop.png", "دكان المظلات", (1520, 360), (6, 92, 92), (252, 214, 120), 250)
sign("img/s12_free.png", "مجانا", (900, 420), (240, 227, 189), (176, 28, 12), 300)
im = Image.new("RGB", (1200, 700), (231, 199, 128)); d = ImageDraw.Draw(im); f = ImageFont.truetype(F, 190, layout_engine=ImageFont.Layout.RAQM)
for i, t in enumerate(("أريد مظلة واحدة", "مقلوبة")):
    d.text((600, 210 + 270 * i), t, font=f, fill=(92, 40, 12), anchor="mm", direction="rtl")
im.save("img/s12_letter.png")
