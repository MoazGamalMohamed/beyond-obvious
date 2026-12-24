"""python thumb_text.py PICTURE OUT.jpg "text" : one short Arabic title at the bottom, tilted a little."""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "howpuzzle", "fonts", "Lalezar-Regular.ttf"),
                     "/tmp/wt/l6/fisabil/howpuzzle/fonts/Lalezar-Regular.ttf") if os.path.exists(p))
Y = float(sys.argv[4]) if len(sys.argv) > 4 else .85
im = Image.open(sys.argv[1]).convert("RGBA")
W, H = im.size
f = ImageFont.truetype(F, int(H * .25), layout_engine=ImageFont.Layout.RAQM)
o = Image.new("RGBA", (W, H))
d = ImageDraw.Draw(o)
b = d.textbbox((W * .5, H * Y), sys.argv[3], font=f, anchor="mm", stroke_width=int(H * .018), direction="rtl")
d.text((W * .5, H * Y - max(0, b[3] - H * .955)), sys.argv[3], font=f, fill=(255, 220, 30, 255), anchor="mm", stroke_width=int(H * .018), stroke_fill=(10, 8, 24, 255), direction="rtl")
o = o.rotate(3, center=(W / 2, H * Y), resample=Image.BICUBIC)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sh.paste((0, 0, 0, 170), (0, 0), o.getchannel("A"))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(H * .012)), (0, int(H * .008)))
im.alpha_composite(o)
im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(sys.argv[2], quality=93)
