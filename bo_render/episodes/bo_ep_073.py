"""BO-073 (Fri Feb 5 2027): Britain's coastline has no single length (the coastline paradox).

Claim: ask how long Britain's coastline is and there is no one answer. Measure it by stepping a long ruler
around the coast and you cut straight across every bay and inlet, getting a smallish number. Switch to a
shorter ruler and you follow more of the wiggles, and the total jumps up. Keep shrinking the ruler and the
measured length keeps climbing, with no limit, because a coastline is statistically self-similar (fractal):
the closer you look, the more detail appears. Lewis Fry Richardson first noticed it; Benoit Mandelbrot named
it the coastline paradox and used it to launch fractal geometry. So a coastline has no single true length;
every atlas just picks a ruler.
Sources: B. B. Mandelbrot, "How Long Is the Coast of Britain? Statistical Self-Similarity and Fractional
Dimension," Science 156, 636 (1967); L. F. Richardson (posthumous, 1961).
Cover style: NOODLE holding a ruler to a jagged coast, red arrow at a bay the ruler skips (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-073", hook="HOW LONG IS\nBRITAIN'S *COAST*?", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="So how long IS a coastline? 👇", cap_y=1330, cta_y=1200,
            next_tease="A hard-boiled egg spins. A raw one won't. Why?")

SCRIPT = [
    ("noodle", "Britain's coastline is, what, a few thousand miles?", {"id": "claim"}),
    ("pip", "There is no single answer. It depends on your ruler.", {"id": "fact"}),
    ("noodle", "A ruler can't change how long a coast actually is!", {"id": "shock"}),
    ("pip", "Measure with a big ruler and you skip the bays. You get one number.", {"id": "test", "caption": "Big ruler skips the bays."}),
    ("pip", "Use a smaller ruler and you trace every cove and cliff. The total jumps up.", {"id": "build"}),
    ("noodle", "So which number is the right one?", {"id": "ask"}),
    ("pip", "None of them. Shrink the ruler forever and the length climbs with no limit.", {"id": "slam"}),
    ("noodle", "The coast is infinitely long?", {"id": "wow"}),
    ("pip", "A coastline is a fractal. The closer you look, the more wiggles appear. That's the coastline paradox.", {"id": "why"}),
    ("noodle", "Wait. Every map just picks a ruler?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "big"), s("test") + 0.5), _wt(("test", "bays"), s("test") + 1.6),
            _wt(("build", "smaller"), s("build") + 0.6), _wt(("build", "jumps"), s("build") + 2.4),
            _wt(("slam", "shrink"), s("slam") + 0.8), _wt(("slam", "limit"), s("slam") + 2.6),
            _wt(("why", "fractal"), s("why") + 0.6), _wt(("why", "paradox"), s("why") + 3.0)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 560),
            (s("build"), 1.26, 540, 560),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.20, 540, 560),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.24, 540, 560),
            (s("loop"), 1.45, 540, 1040),
            (tl.duration + 1, 1.5, 540, 1040)], tl, events(tl))


# ---- a deterministic fractal coastline (midpoint displacement) -------------------------------------
def _coast():
    pts = [(-360.0, -300.0), (360.0, 300.0)]
    rng = __import__("random").Random(73)
    for _ in range(7):                                                          # subdivide, displacing midpoints
        out = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy)
            disp = rng.uniform(-0.28, 0.28) * L
            out.append((mx - dy / L * disp, my + dx / L * disp))
            out.append(b)
        pts = out
    return pts


COAST = _coast()
_CLEN = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(COAST, COAST[1:]))
DIM_BRITAIN = 1.25                     # Mandelbrot's fractal dimension for Britain's west coast, Science 156, 636 (1967)


def _coast_len_km(ruler_km):
    """Richardson's law for a fractal coast: measured length L = C * ruler^(1-D). With D>1 it climbs without
    limit as the ruler shrinks. C=8850 lands on Richardson's own Britain figures (~2,400 km at a 200 km ruler)."""
    return 8850.0 * ruler_km ** (1.0 - DIM_BRITAIN)


def _walk(step):
    """Step a ruler of chord length `step` around the coast; return the vertices hit and the count."""
    verts = [COAST[0]]
    i, cur = 0, COAST[0]
    while i < len(COAST) - 1:
        acc = 0.0
        while i < len(COAST) - 1:
            nx = COAST[i + 1]
            d = math.hypot(nx[0] - cur[0], nx[1] - cur[1])
            if acc + d >= step:
                t = (step - acc) / d
                cur = (cur[0] + (nx[0] - cur[0]) * t, cur[1] + (nx[1] - cur[1]) * t)
                verts.append(cur)
                break
            acc += d; cur = nx; i += 1
        else:
            break
    return verts


def cast(t, tl):
    s = tl.s
    if t < s("fact"):
        nm, npo = "happy", "point_r"
    elif t < s("shock"):
        nm, npo = "neutral", "chin"
    elif t < s("ask"):
        nm, npo = "shocked", "shrug"
    elif t < s("slam"):
        nm, npo = "neutral", "chin"
    elif t < s("why"):
        nm, npo = ("shocked", "up") if t < s("wow") else ("happy", "shrug")
    elif t < s("loop"):
        nm, npo = "neutral", "chin"
    else:
        nm, npo = "shocked", "point_r"
    pm, ppo = ("smug", "point_l") if s("fact") <= t < s("shock") or s("test") <= t < s("ask") or s("slam") <= t < s("loop") else ("deadpan", "hips")
    return {"n": dict(x=NX, s=NS, mood=nm, pose=npo), "p": dict(x=PX, s=PS, mood=pm, pose=ppo)}


def background(ctx, t, tl):
    D.vgrad(ctx, (0.10, 0.18, 0.26), (0.14, 0.26, 0.34), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.12, 0.22, 0.30); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.09, 0.16, 0.22); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 700, 560, -2.3, t, L=95)


# ---- the coastline card ----------------------------------------------------------------------------
def coast_card(ctx, t, tl, a):
    """The same coast measured with a shrinking ruler; the segment count and total length keep climbing."""
    if a < 0.03:
        return
    s = tl.s
    # ruler length shrinks in three steps: big (test) -> smaller (build) -> tiny (slam)
    kstep = prog(t, s("test") + 0.3, s("slam") + 2.4)
    step = lerp(190.0, 20.0, ease(clamp(kstep, 0, 1)))
    verts = _walk(step)
    ruler_km = step * 1.1
    length_km = _coast_len_km(ruler_km)                                        # Richardson's law: climbs as the ruler shrinks
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    ctx.rectangle(-440, -360, 880, 720); ctx.set_source_rgb(0.86, 0.92, 0.80); ctx.fill()   # land
    ctx.new_path()                                                             # the true coastline (sea side filled)
    ctx.move_to(COAST[0][0], COAST[0][1])
    for p in COAST[1:]:
        ctx.line_to(p[0], p[1])
    ctx.line_to(440, 400); ctx.line_to(440, -400); ctx.close_path()
    ctx.set_source_rgb(0.32, 0.58, 0.82); ctx.fill()                           # sea
    ctx.move_to(COAST[0][0], COAST[0][1])
    for p in COAST[1:]:
        ctx.line_to(p[0], p[1])
    ctx.set_source_rgb(0.10, 0.20, 0.30); ctx.set_line_width(3); ctx.stroke()
    for i in range(len(verts) - 1):                                            # the ruler segments (chords)
        aa, bb = verts[i], verts[i + 1]
        ctx.move_to(*aa); ctx.line_to(*bb)
        ctx.set_source_rgb(*CORAL); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(aa[0], aa[1], 6, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.restore()
    D.rrect(ctx, -440, -360, 880, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    D.label(ctx, f"RULER: {ruler_km:.0f} km", -235, -300, size=34, fg=INK, bg=YELLOW, alpha=min(1, a))
    D.label(ctx, f"LENGTH: {length_km:,.0f} km", 210, -300, size=34, fg=WHITE, bg=CORAL, alpha=min(1, a))
    kp = ease_out_back(prog(t, _wt(("why", "fractal"), s("why") + 0.4), _wt(("why", "fractal"), s("why") + 0.4) + 0.3))
    if kp > 0.03 and t > s("why"):
        D.label(ctx, "FRACTAL COASTLINE", 0, 325, size=46, fg=INK, bg=TEAL, alpha=min(1, kp))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    coast_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
