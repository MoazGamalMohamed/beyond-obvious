# -*- coding: utf-8 -*-
"""One command per What If Lab neon episode:

    python wl_make.py episodes/WL-NNN_slug.py            # voice -> word times -> contact sheet -> film -> audio gate
    python wl_make.py episodes/WL-NNN_slug.py voice      # only the narration + word times (do this first, then write scenes)
    python wl_make.py episodes/WL-NNN_slug.py sheet      # only the contact sheet (look at it before rendering)
    python wl_make.py episodes/WL-NNN_slug.py frame 12.4 # one frame at 12.4 s -> out/WL-NNN_slug.f12.40.png

Output: out/WL-NNN_<slug>.mp4 + .lines.json (for publish_wl.py and the gate) + .sheet.png. Exit code 1 if the audio
gate fails: a failed gate is NOT publishable.
"""
import ast, importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)


def read_spec(path):
    """SPEC is read without running the episode (its scenes need the voice, which may not exist yet)"""
    for node in ast.parse(open(path, encoding="utf-8").read()).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "SPEC":
            return ast.literal_eval(node.value)
    raise SystemExit("no SPEC = {...} in " + path)


def check(spec):
    bad = [k for k in ("id", "slug", "title", "lines", "sources") if not spec.get(k)]
    if bad: raise SystemExit("SPEC is missing: " + ", ".join(bad))
    if not spec["lines"][-1].lower().startswith("follow"): print("NOTE: the last line should be the follow nudge")
    t = spec.get("next_tease")
    if t and len(t) > 60: raise SystemExit("next_tease is too long for the card (60 characters at most)")


if __name__ == "__main__":
    path = os.path.abspath(sys.argv[1]); step = sys.argv[2] if len(sys.argv) > 2 else "all"
    spec = read_spec(path); check(spec)
    import wl_kit as K
    if step in ("all", "voice"): K.voice(spec, path, force=step == "voice")
    if step == "voice": sys.exit(0)
    s = importlib.util.spec_from_file_location("episode", path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
    base = os.path.join(out, "%s_%s" % (spec["id"], spec["slug"]))
    if step == "frame":
        t = float(sys.argv[3]); K.png(K.frame(t), "%s.f%05.2f.png" % (base, t)); sys.exit(0)
    K.sheet(base + ".sheet.png")
    if step == "sheet": sys.exit(0)
    K.render(base + ".mp4")
    ok = K.gate(base + ".mp4")
    print("AUDIO GATE:", "PASS" if ok else "FAIL (not publishable)")
    sys.exit(0 if ok else 1)
