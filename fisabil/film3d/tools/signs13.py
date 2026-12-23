"""signs13.py : the painted words of film 13 -> img/ (run in fisabil/film3d)"""
import sys
src = open(sys.path[0] + "/signs11.py").read().split('sign("img')[0]
exec(src)
sign("img/s13_club.png", "نادي المعمرين", (1520, 330), (8, 40, 30), (250, 206, 110), 235)
sign("img/s13_no.png", "إشاعة", (900, 420), (240, 227, 189), (150, 24, 14), 290)
sign("img/s13_seat.png", "محجوز", (900, 420), (240, 227, 189), (90, 20, 16), 290)
# the card with ten birthdays: ten little cakes, each with a date line
im = Image.new("RGB", (1280, 800), (238, 220, 172)); d = ImageDraw.Draw(im)
d.rounded_rectangle((22, 22, 1258, 778), 34, outline=(120, 60, 14), width=9)
f = ImageFont.truetype(F, 104, layout_engine=ImageFont.Layout.RAQM)
d.text((640, 100), "تاريخ الميلاد", font=f, fill=(110, 24, 16), anchor="mm", direction="rtl")
for i in range(10):
    x, y = 960 - 640 * (i // 5), 210 + 112 * (i % 5)
    d.rounded_rectangle((x - 250, y, x + 200, y + 78), 16, fill=(226, 200, 140), outline=(160, 110, 50), width=4)
    d.rounded_rectangle((x + 216, y + 30, x + 272, y + 72), 8, fill=(120, 50, 20)); d.rectangle((x + 240, y + 6, x + 248, y + 30), fill=(250, 246, 230)); d.ellipse((x + 236, y - 10, x + 252, y + 10), fill=(240, 130, 20))
    q = x - 225
    for k in range(9):
        w = 14 + (i * 7 + k * 11) % 24
        d.rounded_rectangle((q, y + 26, q + w, y + 50), 8, fill=(80, 46, 20)); q += w + 16
im.save("img/s13_card.png")
