"""Beyond Obvious equation QA for new-bar episodes (bo_nb.py + bo_ep_0NN.py).

  python3 bo_eqqa.py bo_ep_069 [sheet.png]

Adapted from samples_newbar/bo_equations/patch/eqqa.py (written for the old studio/src episodes) to the bo_nb
engine, where an equation is either an EQS entry (TeX typeset by eq_png and drawn by blit / eq_card) or maths
inside a caption, label or pop ($...$ or typed Unicode, typeset by bo_draw). Renders the picture every 0.25 s
and fails (exit 1) when
  * a string cannot be typeset or holds a character the brand font cannot draw (bo_draw.segments raises),
  * an equation runs outside the frame's safe area,
  * two equations sit on top of each other in the same frame,
  * an equation is never fully visible for at least 1 s.
Writes a contact sheet: one crop per distinct equation, from the frame where it is clearest. Look at it before
the episode is called done. An episode with no maths passes with "0 equations".
"""
import importlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.environ.get("BO_EPS", os.path.join(HERE, "..", "episodes")))
import cairo
import bo_nb as B
import bo_draw as D
import core

STEP, SAFE_X, MIN_SHOW = 0.25, 24, 1.0
_LOG = []
_blit = B.blit


def _logged_blit(ctx, path, cx, cy, scale, alpha=1.0):
    """blit as before, and record where an equation png lands on the frame (device pixels)."""
    _blit(ctx, path, cx, cy, scale, alpha)
    tex = _PNG2TEX.get(path)
    if tex is None or _LOG is None:
        return
    img = cairo.ImageSurface.create_from_png(path); w, h = img.get_width() * scale, img.get_height() * scale
    ux, uy = ctx.user_to_device(cx - w / 2, cy - h / 2); vx, vy = ctx.user_to_device(cx + w / 2, cy + h / 2)
    _LOG.append((tex, min(ux, vx), min(uy, vy), abs(vx - ux), abs(vy - uy), alpha))


B.blit = _logged_blit
_PNG2TEX = {}


def _frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, core.W, core.H); ctx = cairo.Context(surf)
    B.draw(ctx, t, B._TL); B.bo_hud(ctx, t, B._TL, B._META); surf.flush()
    return surf


def run(name, sheet=None):
    global _LOG
    EP = importlib.import_module(name)
    B.EP = EP; B._CFG = B.PRESETS["after"]; core.FPS = B._CFG["fps"]; B._setup()
    for k, p in B.EQ.items():
        _PNG2TEX[p] = EP.EQS[k]
    TL = B._TL
    seen, bad = {}, []
    t = 0.0
    while t < TL.duration:
        D.MATH_LOG = []; _LOG = []
        try:
            _frame(t)
        except ValueError as e:
            bad.append(f"t={t:.2f}: {e}"); break
        log = [m for m in D.MATH_LOG + _LOG if m[5] > 0.02]
        for tex, x, y, w, h, a in log:
            d = seen.setdefault(tex, dict(best=(0, 0, None), full=0.0, out=0.0))
            if a > d["best"][0]:
                d["best"] = (a, t, (x, y, w, h))
            if a >= 0.99:
                d["full"] += STEP
                if x < SAFE_X or x + w > core.W - SAFE_X or y < 0 or y + h > core.H:
                    d["out"] += STEP
        vis = [m for m in log if m[5] >= 0.6 and not m[0].startswith("line: ")]
        for i in range(len(vis)):
            for j in range(i + 1, len(vis)):
                A, C = vis[i], vis[j]
                if A[0] == C[0]:
                    continue
                ox = min(A[1] + A[3], C[1] + C[3]) - max(A[1], C[1]); oy = min(A[2] + A[4], C[2] + C[4]) - max(A[2], C[2])
                if ox > 6 and oy > 6:
                    bad.append(f"t={t:.2f}: «{A[0]}» and «{C[0]}» overlap")
        t += STEP
    for tex, d in seen.items():
        if d["out"] > 0.25 * max(d["full"], STEP):
            bad.append(f"«{tex}» runs outside the frame for {d['out']:.2f} of its {d['full']:.2f} s")
        if d["full"] < MIN_SHOW and not tex.startswith("line: "):
            bad.append(f"«{tex}» is fully visible for only {d['full']:.2f} s")
    bad = list(dict.fromkeys(b.split(": ", 1)[-1] if b.startswith("t=") and "overlap" in b else b for b in bad))
    seen = {k: v for k, v in seen.items() if not k.startswith("line: ")}
    if sheet and seen:
        D.MATH_LOG = None; _LOG = None
        cw, ch = 760, 300
        n = len(seen); cols = 2 if n > 1 else 1; rows = (n + cols - 1) // cols
        out = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * cw, rows * (ch + 56)); oc = cairo.Context(out)
        oc.set_source_rgb(0.08, 0.09, 0.12); oc.paint()
        for k, (tex, d) in enumerate(seen.items()):
            a, tt, (x, y, w, h) = d["best"]
            surf = _frame(tt)
            cx, cy = x + w / 2, y + h / 2
            s = min(cw / max(w + 260, 420), ch / max(h + 150, 200))
            ox, oy = (k % cols) * cw, (k // cols) * (ch + 56)
            oc.save(); oc.rectangle(ox + 4, oy + 4, cw - 8, ch - 8); oc.clip()
            oc.translate(ox + cw / 2, oy + ch / 2); oc.scale(s, s); oc.translate(-cx, -cy)
            oc.set_source_surface(surf, 0, 0); oc.paint(); oc.restore()
            oc.select_font_face("DejaVu Sans Mono"); oc.set_font_size(20); oc.set_source_rgb(0.85, 0.9, 1)
            oc.move_to(ox + 12, oy + ch + 34); oc.show_text(f"t={tt:.2f}s   {tex}"[:60])
        out.write_to_png(sheet)
    return seen, bad


if __name__ == "__main__":
    name = os.path.splitext(os.path.basename(sys.argv[1]))[0]
    seen, bad = run(name, sys.argv[2] if len(sys.argv) > 2 else None)
    print(f"{name}: {len(seen)} equations")
    for tex, d in seen.items():
        print(f"   t={d['best'][1]:.2f}s  fully visible {d['full']:.2f} s   {tex}")
    for b in bad:
        print("   FAIL", b)
    print("equation QA:", "FAIL" if bad else "OK")
    sys.exit(1 if bad else 0)
