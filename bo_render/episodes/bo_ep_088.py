"""BO-088 (Sat Feb 20 2027) — SEQUEL to BO-004 (GPS needs Einstein): your car battery runs on relativity.

A lead-acid cell gives ~2.1 V. Fully relativistic calculations show ~1.7-1.8 V of that comes from relativistic
effects; a non-relativistic lead battery would give only ~0.4 V. Lead is heavy (Z = 82): its inner electrons move
at v/c ~ Z/137 ~ 0.6, relativistic mass increase contracts the s orbitals (6s 'inert pair'), shifting the
energetics of PbO2 / PbSO4 that drive the cell. The same physics underlies why GPS clocks need relativity.
Sources: Ahuja, Blomqvist, Larsson, Pyykkö & Zaleski-Ejgierd, Phys. Rev. Lett. 106, 018301 (2011).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-088", hook="YOUR CAR STARTS\nTHANKS TO *EINSTEIN*", hook_out=2.0, hook_y=250, bpm=116,
            peak="slam", cta_mark="why", comment="Relativity in your car. Did you know? 👇", cap_y=1330, cta_y=1200,
            next_tease="Rub your fingers over a smooth surface and feel a texture that isn't there. How?")

SCRIPT = [
    ("noodle", "My car starts every morning thanks to Einstein's relativity?", {"id": "claim"}),
    ("pip", "Seriously. In a lead car battery, about eighty percent of the voltage comes from relativity.", {"id": "fact"}),
    ("noodle", "Relativity? Inside a car battery?!", {"id": "shock"}),
    ("pip", "Lead atoms are heavy. Their inner electrons race at over half the speed of light.", {"id": "test", "caption": "Inner electrons: over half light speed."}),
    ("pip", "At that speed, relativity shrinks their orbits and changes how lead holds its electrons.", {"id": "build"}),
    ("noodle", "And that changes how hard the battery pushes?", {"id": "ask"}),
    ("pip", "Exactly. A lead cell gives two volts. Without relativity, it would give under half a volt.", {"id": "slam", "caption": "2 volts with relativity. Under half without."}),
    ("noodle", "So without Einstein, my car just wouldn't start?", {"id": "wow"}),
    ("pip", "Right. It's the same physics your GPS needs. Relativity hides in everyday things.", {"id": "why", "caption": "Same physics as your GPS."}),
    ("noodle", "So how does Einstein start my car every morning?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]
EQS = {"v": r"$\dfrac{v}{c}\approx\dfrac{Z}{137}\approx 0.6$"}

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
LEAD = (0.55, 0.60, 0.68)
ELEC = (0.40, 0.85, 1.0)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "mouse"), s("test") + 1.2), _wt(("test", "bear"), s("test") + 3.0), _wt(("build", "flies"), s("build") + 1.0),
            _wt(("slam", "squared"), s("slam") + 1.4), _wt(("why", "skin"), s("why") + 0.8)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.26, 540, 600),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.20, 540, 600),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.24, 540, 600),
            (s("loop"), 1.45, 540, 1040),
            (tl.duration + 1, 1.5, 540, 1040)], tl, events(tl))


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
        B.red_arrow(ctx, 712, 560, -2.3, t, L=95)


def _battery(ctx, cx, cy, w, h, a, rel):
    D.rrect(ctx, cx - w / 2, cy - h / 2, w, h, 26); ctx.set_source_rgba(0.16, 0.18, 0.22, a); ctx.fill_preserve()
    ctx.set_source_rgba(*WHITE, a); ctx.set_line_width(6); ctx.stroke()
    for sx, sg in ((-w * 0.3, "−"), (w * 0.3, "+")):
        ctx.rectangle(cx + sx - 30, cy - h / 2 - 34, 60, 34); ctx.set_source_rgba(*(RED if sg == "+" else LEAD), a); ctx.fill()
        D.text(ctx, sg, cx + sx, cy - h / 2 + 50, 56, WHITE, alpha=a)
    D.text(ctx, "12 V", cx, cy + 10, 70, YELLOW, alpha=a)
    D.text(ctx, "6 lead cells × 2.1 V", cx, cy + 70, 30, WHITE, alpha=a)


def _bar(ctx, x, y, w, frac_rel, a, k):
    """Horizontal 2.1 V bar split into relativity part (yellow) and the rest (grey)."""
    full = w * k
    ctx.rectangle(x, y, full, 60); ctx.set_source_rgba(*LEAD, a); ctx.fill()
    ctx.rectangle(x + full * (1 - frac_rel), y, full * frac_rel, 60); ctx.set_source_rgba(*YELLOW, a); ctx.fill()


def card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(0.10, 0.18, 0.28); ctx.fill()
    p1 = 1 - ease(clamp(prog(t, s("test") - 0.2, s("test") + 0.2), 0, 1))
    if p1 > 0.03:
        _battery(ctx, 0, -60, 520, 300, p1, 0)
        k = ease(clamp(prog(t, s("fact") + 1.5, s("fact") + 2.5), 0, 1))
        _bar(ctx, -330, 170, 660, 0.81, p1, k)
        if k > 0.5:
            D.text(ctx, "one cell: 2.1 V", -330 + 150, 150, 30, WHITE, alpha=p1)
            D.label(ctx, "~80% from relativity", 150, 290, size=34, fg=INK, bg=YELLOW, alpha=p1 * (k - 0.5) * 2)
    p2 = ease(clamp(prog(t, s("test") - 0.2, s("test") + 0.2), 0, 1)) * (1 - ease(clamp(prog(t, s("slam") - 0.2, s("slam") + 0.2), 0, 1)))
    if p2 > 0.03:
        shrink = ease(clamp(prog(t, _wt(("build", "shrinks"), s("build") + 1.6) - 0.3, _wt(("build", "shrinks"), s("build") + 1.6) + 0.8), 0, 1))
        cy = 10
        ctx.arc(0, cy, 80, 0, 2 * math.pi); ctx.set_source_rgba(*LEAD, p2); ctx.fill()
        D.text(ctx, "Pb", 0, cy + 18, 64, INK, alpha=p2)
        D.text(ctx, "lead: 82 protons", 0, cy + 290, 32, WHITE, alpha=p2)
        r0, r1 = 210, 150
        r = lerp(r0, r1, shrink)
        if shrink > 0.03:
            ctx.arc(0, cy, r0, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.35 * p2); ctx.set_line_width(4); ctx.set_dash([14, 12]); ctx.stroke(); ctx.set_dash([])
        ctx.arc(0, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*ELEC, 0.8 * p2); ctx.set_line_width(5); ctx.stroke()
        for j in range(2):
            an = t * 9.0 + j * math.pi
            ex, ey = r * math.cos(an), cy + r * math.sin(an)
            for q in range(6):
                aq = an - q * 0.09
                ctx.arc(r * math.cos(aq), cy + r * math.sin(aq), 16 - 2 * q, 0, 2 * math.pi); ctx.set_source_rgba(*ELEC, p2 * (1 - q / 6)); ctx.fill()
        kv = min(1, prog(t, _wt(("test", "inner"), s("test") + 1.6), _wt(("test", "inner"), s("test") + 1.6) + 0.3))
        D.label(ctx, "inner electrons: v > 0.5 c", 0, -300, size=34, fg=INK, bg=ELEC, alpha=p2 * kv * (1 - shrink))
        if shrink > 0.03:
            D.label(ctx, "relativity shrinks the orbit", 0, -300, size=34, fg=INK, bg=YELLOW, alpha=p2 * shrink)
    p3 = ease(clamp(prog(t, s("slam") - 0.2, s("slam") + 0.2), 0, 1))
    if p3 > 0.03:
        k1 = ease(clamp(prog(t, s("slam") + 0.4, s("slam") + 1.2), 0, 1))
        k2 = ease(clamp(prog(t, _wt(("slam", "without"), s("slam") + 2.4), _wt(("slam", "without"), s("slam") + 2.4) + 0.6), 0, 1))
        D.text(ctx, "one lead cell", 0, -290, 38, WHITE, alpha=p3)
        D.text(ctx, "real (with relativity)", -100, -170, 32, YELLOW, alpha=p3 * k1)
        ctx.rectangle(-380, -140, 700 * k1, 80); ctx.set_source_rgba(*YELLOW, p3); ctx.fill()
        if k1 > 0.9:
            D.text(ctx, "2.1 V", 380, -88, 44, YELLOW, alpha=p3)
        if k2 > 0.03:
            D.text(ctx, "without relativity", -130, 40, 32, LEAD, alpha=p3 * k2)
            ctx.rectangle(-380, 70, 130 * k2, 80); ctx.set_source_rgba(*LEAD, p3); ctx.fill()
            D.text(ctx, "~0.4 V", -150, 122, 44, WHITE, alpha=p3 * k2)
        kg = min(1, prog(t, _wt(("why", "gps"), s("why") + 1.4), _wt(("why", "gps"), s("why") + 1.4) + 0.3))
        if t > s("why") and kg > 0.03:
            B.emoji(ctx, "🛰️", -120, 260, 110, k=kg, alpha=p3)
            B.emoji(ctx, "🔋", 120, 260, 110, k=kg, alpha=p3)
            D.text(ctx, "=", 0, 270, 60, WHITE, alpha=p3 * kg)
            D.label(ctx, "same physics: relativity", 0, 180, size=32, fg=INK, bg=YELLOW, alpha=p3 * kg)
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))
    B.eq_card(ctx, t, s("ask"), s("slam") + 0.2, B.EQ["v"], cy=560, maxw=420, sub="Z = 82 for lead")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
