import json, sys, os, urllib.request, urllib.parse, concurrent.futures as cf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__)); from nasa_search import search
def fetch(r, d):
    p = os.path.join(d, r["id"].replace("/", "_") + "_t.jpg")
    if not os.path.exists(p) and r.get("thumb"):
        try: urllib.request.urlretrieve(r["thumb"], p)
        except Exception as e: return None
    return p
def sheet(queries, out, per=6, cols=6, tw=220, th=165):
    rows = []
    for q in queries:
        try: rows += [(q, r) for r in search(q, per)]
        except Exception as e: print("ERR", q, e)
    d = "/home/user/mot/thumbs"; os.makedirs(d, exist_ok=True)
    with cf.ThreadPoolExecutor(8) as ex: paths = list(ex.map(lambda qr: fetch(qr[1], d), rows))
    n = len(rows); R = (n + cols - 1) // cols
    S = Image.new("RGB", (cols * tw, R * (th + 28)), "white"); dr = ImageDraw.Draw(S)
    idx = []
    for i, ((q, r), p) in enumerate(zip(rows, paths)):
        x, y = (i % cols) * tw, (i // cols) * (th + 28)
        if p and os.path.exists(p):
            try:
                im = Image.open(p).convert("RGB"); im.thumbnail((tw - 4, th - 4)); S.paste(im, (x + 2, y + 2))
            except Exception: pass
        dr.text((x + 3, y + th + 2), f"{i}:{r['id'][:26]}", fill="black")
        idx.append(dict(i=i, q=q, **r))
    S.save(out); json.dump(idx, open(out + ".json", "w"), indent=0)
    print(out, n)
if __name__ == "__main__":
    out = sys.argv[1]; qs = sys.argv[2:]
    sheet(qs, out)
