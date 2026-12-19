"""Contact sheet of finished stills: python sheet.py EP TIMELINE FRAMES OUT.jpg [cols]"""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post
ep, tl, fr, out = sys.argv[1:5]
cols = int(sys.argv[5]) if len(sys.argv) > 5 else 6
C = post.make_ctx(ep, tl, fr)
fl = sorted(int(x[2:7]) for x in os.listdir(fr) if x.startswith("k_"))
ims = []
for f in fl:
    im = Image.fromarray(post.render_frame(f, C)).resize((270, 480))
    import json
    k = json.load(open(os.path.join(fr, "k_%05d.json" % f)))
    ImageDraw.Draw(im).text((6, 6), "%d %s %.1fs" % (k["shot"], C.shots[k["shot"]].get("name", ""), k["t"]), fill=(255, 0, 255))
    ims.append(im)
rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (270 * cols, 480 * rows), (0, 0, 0))
for i, im in enumerate(ims):
    S.paste(im, ((i % cols) * 270, (i // cols) * 480))
S.save(out, quality=85)
print(out, len(ims))
