"""Pack finished work into a few files so it can be fetched from one shared Drive folder. Runs until stopped.

    nohup python bo/fisabil/film3d/colab_pack.py /content/drive/MyDrive/fs_film_frames &

ROOT/<code>/c_*.png -> ROOT/pack/<code>_<first>.tar (40 frames each, once all are whole); ROOT/voice/*.wav -> ROOT/pack/voice_<n>.tar (30 takes each)."""
import glob
import os
import sys
import tarfile
import time

from colab_render import whole

root = sys.argv[1]
os.makedirs(root + "/pack", exist_ok=True)


def pack(name, files):
    dst = f"{root}/pack/{name}.tar"
    if os.path.exists(dst):
        return
    with tarfile.open(dst + ".part", "w") as t:
        for f in files:
            t.add(f, os.path.basename(f))
    os.replace(dst + ".part", dst)
    print("[p]", name, len(files), flush=True)


while True:
    for d in sorted(glob.glob(root + "/*/")):
        code = os.path.basename(d.rstrip("/"))
        have = {int(os.path.basename(p)[2:7]): p for p in glob.glob(d + "c_*.png")}
        for a in sorted({n // 40 * 40 for n in have}):
            fr = [have.get(i) for i in range(a, a + 40)]
            old = all(p and time.time() - os.path.getmtime(p) > 20 for p in fr)
            if old and all(whole(p) for p in fr) and not os.path.exists(f"{root}/pack/{code}_{a:05d}.tar"):
                pack(f"{code}_{a:05d}", fr + [k for i in range(a, a + 40) if os.path.exists(k := f"{d}k_{i:05d}.json")])
    seen = set()
    for t in glob.glob(root + "/pack/voice_*.tar"):
        with tarfile.open(t) as h:
            seen |= set(h.getnames())
    new = [w for w in sorted(glob.glob(root + "/voice/*.wav"), key=os.path.getmtime) if os.path.basename(w) not in seen]
    while len(new) >= 30:
        pack(f"voice_{int(time.time() * 10)}", new[:30])
        new = new[30:]
    time.sleep(60)
