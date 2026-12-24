"""blender -b --disable-autoexec -noaudio -P render.py -- SCENE.py TIMELINE.json OUTDIR --frames A:B | --at t1,t2 [--res WxH] [--spp N]"""
import importlib.util
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy  # noqa: E402
import kit as K  # noqa: E402
from bpy_extras.object_utils import world_to_camera_view  # noqa: E402
from mathutils import Vector  # noqa: E402

FPS, TAIL = 24, .9


class Timeline:
    def __init__(self, p):
        d = json.load(open(p, encoding="utf-8"))
        self.lines = d["lines"]
        self.k = d.get("knocks", [])                      # groups of knock times
        self.env = d.get("env", {})                       # loudness of each speaker per frame, 0..1 (moves the mouths)
        self.dur = d.get("end") or self.lines[-1]["t1"] + TAIL

    def amp(self, t, who):
        e = self.env.get(who, [])
        i = int(t * FPS + .5)
        return e[i] if 0 <= i < len(e) else 0.

    def w(self, i, k=0):
        return self.lines[i]["words"][k]["t0"]

    def we(self, i, k=-1):
        return self.lines[i]["words"][k]["t1"]


class State:
    def pilot_parent(self, sub):
        for o in bpy.data.objects:
            if (o.type == "ARMATURE" and o.name.startswith("RIG")) or (o.type == "LIGHT" and o.data.type == "POINT" and o.parent is None):
                o.parent = sub


def whole(p):
    """A finished picture (a stopped session can leave half a file)."""
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        return False
    with open(p, "rb") as h:
        h.seek(-8, 2)
        return h.read()[:4] == b"IEND"


def main():
    a = sys.argv[sys.argv.index("--") + 1:]
    opt = {a[i]: a[i + 1] for i in range(3, len(a) - 1, 2)}
    T = Timeline(a[1])
    sp = importlib.util.spec_from_file_location("sc", a[0])
    sc = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(sc)
    os.makedirs(a[2], exist_ok=True)
    res = tuple(int(x) for x in opt.get("--res", "1920x1080").split("x"))
    n = int(math.ceil(T.dur * FPS))
    if "--at" in opt:
        fr = [int(float(x) * FPS) for x in opt["--at"].split(",")]
    else:
        x, y = (int(v) for v in opt.get("--frames", f"0:{n}").split(":"))
        fr = range(x, min(y, n))
    sh = sc.shots(T)
    for i, s in enumerate(sh):
        s["t1"] = sh[i + 1]["t0"] if i + 1 < len(sh) else T.dur
    full = getattr(sc, "FULL", ())                 # shots with fast action: every frame is rendered
    step = int(opt.get("--step", 1))                # 2 = every second frame; tween.py makes the ones between
    at = lambda f: max((k for k, s in enumerate(sh) if s["t0"] <= f / FPS + 1e-6), default=0)
    if step > 1:
        name = lambda k: getattr(sh[k]["f"], "shot", "")
        fr = [f for f in fr if f % step == 0 or name(at(f)) in full or f == n - 1 or at(f) != at(f - 1) or at(f) != at(f + 1)]
    if "--resume" in opt:
        fr = [f for f in fr if not whole(f"{a[2]}/c_{f:05d}.png")]
    print(f"[r] {len(fr)} frames to do", flush=True)
    cur = None
    for f in fr:
        t = f / FPS
        i = at(f)
        s, t0 = sh[i], time.time()
        if i != cur:
            scn = K.new_scene(res, int(opt.get("--spp", 20)))
            anim, cur = s["f"](State(), T), i
        scn.cycles.seed = f
        d = anim(t, t - s["t0"], (t - s["t0"]) / (s["t1"] - s["t0"])) or {}
        bpy.context.view_layer.update()
        for k in ("top", "sur"):
            if k in d:
                q = world_to_camera_view(scn, scn.camera, Vector(d[k]))
                d[k] = [q.x, 1 - q.y]
        json.dump(d, open(f"{a[2]}/k_{f:05d}.json", "w"))
        scn.render.filepath = f"{a[2]}/c_{f:05d}.png"
        bpy.ops.render.render(write_still=True)
        print(f"[r] f={f} shot={i} {time.time() - t0:.1f}s", flush=True)


main()
