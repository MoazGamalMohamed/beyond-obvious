"""usage: thumbsheet.py out.png N query1 query2 ... -> labeled contact sheet of NASA image thumbs (first N per query)"""
import sys, os, json, urllib.request, urllib.parse, io, concurrent.futures as cf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from nasa_search import search
out, n, qs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
skip = set(open("/tmp/used_imgs_all.txt").read().split()) if os.path.exists("/tmp/used_imgs_all.txt") else set()
items, seen = [], set()
for q in qs:
    try: rs = search(q, 25)
    except Exception as e: print("ERR", q, e); continue
    k = 0
    for r in rs:
        if r["id"] in seen or r["id"] in skip or not r["thumb"]: continue
        seen.add(r["id"]); items.append(r); k += 1
        if k >= n: break
def get(r):
    p = f"/home/user/mot/thumbs_mar/{r['id']}.jpg"
    if not os.path.exists(p):
        urllib.request.urlretrieve(r["thumb"].replace(" ", "%20"), p)
    return r, p
TW, TH = 300, 220
f = ImageFont.load_default()
res = []
with cf.ThreadPoolExecutor(8) as ex:
    for fu in [ex.submit(get, r) for r in items]:
        try: res.append(fu.result())
        except Exception as e: print("ERR", e)
cols = 6; rows = (len(res) + cols - 1) // cols
sheet = Image.new("RGB", (cols * TW, rows * (TH + 28)), "black"); d = ImageDraw.Draw(sheet)
for i, (r, p) in enumerate(res):
    im = Image.open(p).convert("RGB"); im.thumbnail((TW, TH))
    x, y = (i % cols) * TW, (i // cols) * (TH + 28)
    sheet.paste(im, (x + (TW - im.width) // 2, y))
    d.text((x + 4, y + TH + 2), f"{i}:{r['id'][:34]}", fill="white", font=f)
    d.text((x + 4, y + TH + 14), r["title"][:44], fill=(180, 180, 180), font=f)
sheet.save(out)
json.dump([r for r, _ in res], open(out + ".json", "w"), indent=0)
print(len(res), "thumbs")
