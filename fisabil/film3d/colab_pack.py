"""Pack finished work into a few files so it can be fetched from one shared Drive folder. Runs until stopped.

    nohup python bo/fisabil/film3d/colab_pack.py /content/drive/MyDrive/fs_film_frames &

ROOT/<code>/c_*.png -> ROOT/pack/<code>_<time>.tar (up to 40 new frames each); ROOT/voice/*.wav -> ROOT/pack/voice_<n>.tar (30 takes each)."""
import glob
import os
import sys
import tarfile
import time

from PIL import Image


def whole(p):
    with open(p, "rb") as h:
        h.seek(-8, 2)
        return h.read()[:4] == b"IEND"


root = sys.argv[1]
os.makedirs(root + "/pack", exist_ok=True)


def pack(name, files):
    dst = f"{root}/pack/{name}.tar"
    if os.path.exists(dst):
        return
    with tarfile.open(dst + ".part", "w") as t:
        for f in files:
            if f.endswith(".png") and "MyDrive" not in root:      # no shared Drive: small files, they travel by hand
                j = f[:-4] + ".jpg"
                Image.open(f).convert("RGB").save(j, quality=97, subsampling=0)
                t.add(j, os.path.basename(j))
                os.remove(j)
            else:
                t.add(f, os.path.basename(f))
    os.replace(dst + ".part", dst)
    print("[p]", name, len(files), flush=True)


while True:
    for d in sorted(glob.glob(root + "/*/")):
        code = os.path.basename(d.rstrip("/"))
        if code in ("pack", "voice") or code.startswith("test"):
            continue
        sent = f"{d}sent.txt"
        gone = set(open(sent).read().split()) if os.path.exists(sent) else set()
        new = [p for p in sorted(glob.glob(d + "c_*.png")) if os.path.basename(p) not in gone and time.time() - os.path.getmtime(p) > 20 and os.path.getsize(p) > 1000 and whole(p)]
        if len(new) >= 30 or (new and time.time() - max(map(os.path.getmtime, new)) > 240):
            new = new[:40]
            pack(f"{code}_{int(time.time())}", new + [k for p in new if os.path.exists(k := p.replace("/c_", "/k_").replace(".png", ".json"))])
            with open(sent, "a") as h:
                h.write("".join(os.path.basename(p) + "\n" for p in new))
    seen = set()
    for t in glob.glob(root + "/pack/voice_*.tar"):
        with tarfile.open(t) as h:
            seen |= set(h.getnames())
    new = [w for w in sorted(glob.glob(root + "/voice/*.wav"), key=os.path.getmtime) if os.path.basename(w) not in seen]
    while len(new) >= 30 or (new and time.time() - max(map(os.path.getmtime, new)) > 240):
        pack(f"voice_{int(time.time() * 10)}", new[:30])
        new = new[30:]
    time.sleep(60)
