"""pack.py N LETTER : when film N is mixed, keep its timelines in jobs/, write its render list and back up its sound."""
import glob
import json
import math
import os
import shutil
import subprocess
import sys

n, L = sys.argv[1:3]
R = "/home/user/beyond-obvious/fisabil/film3d"
out, files, tot = [], [], 0
os.chdir("/tmp/film")
for i in range(1, 16):
    c = f"{L}{i:02d}"
    t = json.load(open(f"{c}/final/timeline.json"))
    f = math.ceil(t["end"] * 24)
    tot += f
    os.makedirs(f"{R}/jobs/{c}", exist_ok=True)
    shutil.copy(f"{c}/final/timeline.json", f"{R}/jobs/{c}/timeline.json")
    sc = os.path.basename(glob.glob(f"/home/user/film3d/f{n}{i:02d}_*.py")[0])
    out.append(dict(code=c, scene=sc, frames=f, shards=math.ceil(f / 60), res="1920x1080", spp=16, step=2, rev=1))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{c}/sound.wav", f"{c}/sound.flac"], check=True)
    files += [f"{c}/sound.flac", f"{c}/shots.json", f"{c}/final/timeline.json"]
json.dump(out, open(f"{R}/jobs/F{n}/render_list.json", "w"), indent=0)
subprocess.run(["tar", "cf", f"/tmp/film_sound_{n}.tar", *files], check=True)
print("frames", tot, "min %.1f" % (tot / 24 / 60), "shards", sum(x["shards"] for x in out))
