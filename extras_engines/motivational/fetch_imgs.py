import urllib.parse
import json, sys, os, urllib.request, concurrent.futures as cf
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
D = "/home/user/mot/img"; M = "/home/user/mot/meta"
def get(nid):
    out = os.path.join(D, nid + ".jpg")
    if os.path.exists(out): return nid, "cached"
    files = [i["href"] for i in json.load(urllib.request.urlopen(f"https://images-api.nasa.gov/asset/{urllib.parse.quote(nid)}", timeout=60))["collection"]["items"]]
    meta = [f for f in files if f.endswith("metadata.json")]
    pick = [f for f in files if "~orig." in f] or [f for f in files if "~large." in f]
    src = pick[0].replace("http://", "https://").replace(" ", "%20")
    tmp = out + ".dl"
    urllib.request.urlretrieve(src, tmp)
    im = Image.open(tmp).convert("RGB")
    w, h = im.size
    s = min(1.0, 2700 / max(h, w * 0.75)) if True else 1.0
    if s < 1: im = im.resize((int(w * s), int(h * s)), Image.LANCZOS)
    im.save(out, quality=94); os.remove(tmp)
    if meta:
        try: urllib.request.urlretrieve(meta[0].replace("http://", "https://").replace(" ", "%20"), os.path.join(M, nid + ".json"))
        except Exception: pass
    return nid, f"{w}x{h} -> {im.size}"
ids = sys.argv[1:]
with cf.ThreadPoolExecutor(6) as ex:
    for f in [ex.submit(get, i) for i in ids]:
        try: print(*f.result())
        except Exception as e: print("ERR", e)
