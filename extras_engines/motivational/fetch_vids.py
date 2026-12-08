"""Download NASA videos (~large.mp4, else ~medium/~orig) + metadata.json into /home/user/mot/vid.
usage: python3 fetch_vids.py <short_name>=<nasa_id> ...   (short_name is what film.json uses)"""
import json, sys, os, subprocess, urllib.request, urllib.parse, concurrent.futures as cf
D = "/home/user/mot/vid"; M = "/home/user/mot/vmeta"
os.makedirs(D, exist_ok=True); os.makedirs(M, exist_ok=True)
def q(u): return u.replace("http://", "https://").replace(" ", "%20")
def get(pair):
    name, nid = pair.split("=", 1)
    out = os.path.join(D, name + ".mp4")
    files = [i["href"] for i in json.load(urllib.request.urlopen(f"https://images-api.nasa.gov/asset/{urllib.parse.quote(nid)}", timeout=60))["collection"]["items"]]
    meta = [f for f in files if f.endswith("metadata.json")]
    if meta:
        urllib.request.urlretrieve(q(meta[0]), os.path.join(M, name + ".json"))
    if not os.path.exists(out):
        for tag in ("~large.mp4", "~medium.mp4", "~orig.mp4"):
            c = [f for f in files if f.endswith(tag)]
            if c:
                urllib.request.urlretrieve(q(c[0]), out + ".dl"); os.rename(out + ".dl", out); break
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration",
                           "-of", "csv=p=0", out], capture_output=True, text=True).stdout.split()
    mj = json.load(open(os.path.join(M, name + ".json"))) if meta else {}
    flags = [k for k, v in mj.items() if isinstance(v, str) and ("Internal" in v or "Restricted" in v or "copyright" in v.lower())]
    return name, " ".join(info), f"{os.path.getsize(out)/1e6:.0f}MB", flags
with cf.ThreadPoolExecutor(4) as ex:
    for f in [ex.submit(get, p) for p in sys.argv[1:]]:
        try: print(*f.result())
        except Exception as e: print("ERR", e)
