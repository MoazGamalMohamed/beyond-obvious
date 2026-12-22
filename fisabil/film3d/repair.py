"""python tools_repair.py SCENE.py TIMELINE.json IN.mp4 OUT.mp4 [REDRAWN_DIR]: mend a finished scene whose raw frames are gone.
1) caption changes: for one frame the old caption lay under the new one; those pixels come from the next frame (same caption, no old one)
2) frames drawn again (c_*.png + k_*.json in REDRAWN_DIR) replace the smeared ones, captions included."""
import glob
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

FIN = "/tmp/film/K1/fin.py"
ns = {"__file__": FIN, "__name__": "fin"}
src = open(FIN, encoding="utf-8").read()
exec(src[:src.rindex("\nmain()")], ns)
W, H, FPS = 1920, 1080, 24
scene, tl, inp, out = sys.argv[1:5]
P = ns["phrases"](json.load(open(tl, encoding="utf-8"))["lines"])
over = {}
for a, b in zip(P, P[1:]):
    old = min(b[0]["t0"], a[-1]["t1"] + .45)                       # the end time before the fix
    for f in range(int(b[0]["t0"] * FPS) - 2, int(b[0]["t0"] * FPS) + 2):
        if b[0]["t0"] - .04 <= f / FPS < old:
            over[f] = a
new = {}
if len(sys.argv) > 5:
    fs = [int(os.path.basename(p)[2:7]) for p in glob.glob(sys.argv[5] + "/c_*.png")]
    code = src.replace("quality=90", "quality=98, subsampling=0")
    open("/tmp/fin98.py", "w", encoding="utf-8").write(code)
    os.makedirs("/tmp/rp", exist_ok=True)
    o = "/tmp/rp/" + os.path.basename(os.path.dirname(inp)) + ".mp4"
    subprocess.run([sys.executable, "/tmp/fin98.py", scene, tl, sys.argv[5], "x", o, "--at", ",".join(str((f + .5) / FPS) for f in fs)], check=True)
    new = {f: o[:-4] + f"_{f:05d}.jpg" for f in fs}
rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", inp, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", inp,
                       "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy",
                       "-movflags", "+faststart", out], stdin=subprocess.PIPE)
get = lambda: (lambda b: np.frombuffer(b, np.uint8).reshape(H, W, 3) if len(b) == W * H * 3 else None)(rd.stdout.read(W * H * 3))
cur, f, hard = get(), 0, []
while cur is not None:
    nxt = get()
    x = cur
    if f in new:
        x = np.asarray(Image.open(new[f]).convert("RGB"))
    elif f in over and nxt is not None:
        if np.abs(cur[:700:8, ::8].astype(int) - nxt[:700:8, ::8]).mean() > 40:
            hard.append(f)                                          # a burst: the whole next frame, one frame early
            wr.stdin.write(nxt.tobytes())
            cur, f = nxt, f + 1
            continue
        al = ns["caption"](over[f], 0).getchannel("A").filter(ImageFilter.MaxFilter(7))
        m = np.zeros((H, W), bool)
        m[H - 250:H - 80] = np.asarray(al) > 0
        x = np.where(m[..., None], nxt, cur)
    wr.stdin.write(x.astype(np.uint8).tobytes())
    cur, f = nxt, f + 1
wr.stdin.close()
wr.wait()
print(os.path.basename(scene), "frames", f, "caption overlaps mended", len(over), "redrawn", len(new), "bursts", hard)
