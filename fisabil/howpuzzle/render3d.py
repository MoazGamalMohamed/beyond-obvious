"""Render an episode's 3D frames (colour + depth + camera) with Blender Workbench.

  blender -b -noaudio -P render3d.py -- EP_MODULE TIMELINE.json OUTDIR [--frames A:B] [--res 1080x1920]
                                         [--step N] [--fps 30]

EP_MODULE is a file like ep_h001.py with shots(T) -> list of dict(t0, build(S), anim(S, u, lt, t), name).
A shot lasts until the next shot's t0. anim may return a dict of per-frame look values for post.py.
Writes OUTDIR/c_NNNNN.png (RGBA), OUTDIR/d_NNNNN.png (16-bit depth), OUTDIR/k_NNNNN.json (camera + look).
"""
import importlib.util, json, math, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy  # noqa: E402
import kit3d as K  # noqa: E402


class Timeline:
    def __init__(self, path, tail=0.6):
        self.d = json.load(open(path, encoding="utf-8"))
        self.dur = self.d["dur"] + tail
        self.lines = self.d["lines"]

    def w(self, line, k=0):
        """start time of word k of line (negative k counts from the end)."""
        return self.lines[line]["words"][k]["t0"]

    def we(self, line, k=-1):
        return self.lines[line]["words"][k]["t1"]

    def l0(self, line):
        return self.lines[line]["t0"]

    def l1(self, line):
        return self.lines[line]["t1"]


class NS(dict):
    __getattr__ = dict.get

    def __setattr__(self, k, v):
        self[k] = v


def load_ep(path):
    spec = importlib.util.spec_from_file_location("ep", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    ep_path, tl_path, out = argv[0], argv[1], argv[2]
    opt = {argv[i]: argv[i + 1] for i in range(3, len(argv) - 1) if argv[i].startswith("--")}
    fps = int(opt.get("--fps", 30))
    res = tuple(int(x) for x in opt.get("--res", "1080x1920").split("x"))
    step = int(opt.get("--step", 1))
    os.makedirs(out, exist_ok=True)
    T = Timeline(tl_path)
    ep = load_ep(ep_path)
    shots = sorted(ep.shots(T), key=lambda s: s["t0"])
    for i, s in enumerate(shots):
        s["t1"] = shots[i + 1]["t0"] if i + 1 < len(shots) else T.dur
    n = int(math.ceil(T.dur * fps))
    a, b = (int(x) for x in opt.get("--frames", f"0:{n}").split(":"))
    only = opt.get("--shots")
    only = {int(x) for x in only.split(",")} if only else None
    frames = list(range(a, min(b, n), step))
    if "--sample" in opt:     # k frames per shot, evenly inside it (contact sheets)
        k = int(opt["--sample"])
        frames = sorted({min(n - 1, int((s["t0"] + (s["t1"] - s["t0"]) * (j + 0.5) / k) * fps)) for s in shots for j in range(k)})
    json.dump({"fps": fps, "res": res, "n": n, "shots": [{"t0": s["t0"], "t1": s["t1"], "name": s.get("name", ""),
               "look": s.get("look", {})} for s in shots]}, open(os.path.join(out, "shots.json"), "w"), indent=1)
    cur, S = None, None
    scn = bpy.context.scene
    t_start = time.time()
    done = 0
    for f in frames:
        t = f / fps
        si = max(i for i, s in enumerate(shots) if s["t0"] <= t + 1e-9) if t >= shots[0]["t0"] else 0
        if only is not None and si not in only:
            continue
        sh = shots[si]
        if si != cur:
            K.reset(res, out_depth=out)
            S = NS(T=T, shot=sh, anchors={})
            sh["build"](S)
            cur = si
        lt = t - sh["t0"]
        u = lt / max(1e-6, sh["t1"] - sh["t0"])
        dyn = sh["anim"](S, u, lt, t) or {}
        scn.frame_current = f
        scn.render.filepath = os.path.join(out, "c_%05d.png" % f)
        bpy.ops.render.render(write_still=True)
        # compositor writes d_####.png with the frame number; normalise the name
        for cand in ("d_%04d.png" % f, "d_%05d.png" % f):
            p = os.path.join(out, cand)
            if os.path.exists(p) and cand != "d_%05d.png" % f:
                os.replace(p, os.path.join(out, "d_%05d.png" % f))
        info = K.cam_info(S.anchors)
        info.update({"f": f, "t": t, "shot": si, "u": u, "lt": lt, "dyn": dyn})
        json.dump(info, open(os.path.join(out, "k_%05d.json" % f), "w"))
        done += 1
        if done % 30 == 0:
            el = time.time() - t_start
            print(f"[render3d] {done} frames, {el / done:.2f} s/frame, at f={f} shot={si}", flush=True)
    print(f"[render3d] done {done} frames in {time.time() - t_start:.0f}s", flush=True)


main()
