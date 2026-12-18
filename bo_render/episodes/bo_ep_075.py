"""BO-075 (Sun Feb 7 2027): every boat makes the same V-shaped wake -- half-angle ~19.5 deg (Kelvin wake).

Claim: every boat drags a V-shaped wake, and that V always opens by the same angle no matter how fast the
boat goes. A canoe and a supertanker spread the same wedge. The wake edge sits about 19.5 degrees off the
boat's path. The reason is that deep-water gravity waves are dispersive -- longer waves travel faster than
shorter ones -- so when you superpose the waves shed all along the track, they reinforce only inside one
fixed wedge. A stationary-phase calculation gives the half-angle alpha with sin(alpha) = 1/3, i.e.
alpha = arcsin(1/3) ~ 19.47 deg (full wake ~39 deg), independent of speed. Lord Kelvin proved it in 1887.
Sources: W. Thomson (Lord Kelvin), "On ship waves" (1887); the Kelvin wake pattern, standard result in
water-wave theory (deep water, dispersion relation c = sqrt(g/k)).
Cover style: NOODLE in a little boat, a crisp V-wake spreading behind, protractor on the 19.5 deg edge (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-075", hook="SAME V-WAKE\nAT *ANY* SPEED?", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Ever noticed boats make the same V? 👇", cap_y=1330, cta_y=1200,
            next_tease="Cut an apple and it browns in minutes. A squeeze of lemon stops it. Why?")

SCRIPT = [
    ("noodle", "Every boat drags a V-shaped wake behind it.", {"id": "claim"}),
    ("pip", "That V always opens by the same angle, whatever the speed.", {"id": "fact"}),
    ("noodle", "A canoe and a supertanker, the same V? Come on.", {"id": "shock"}),
    ("pip", "The wake edge sits about 19.5 degrees off the boat's path. Always.", {"id": "test", "caption": "Edge ≈ 19.5° off the path."}),
    ("pip", "Water waves are dispersive. Longer waves travel faster than shorter ones.", {"id": "build"}),
    ("noodle", "What does wave speed have to do with the angle?", {"id": "ask"}),
    ("pip", "Add up every wavelet and only one wedge survives. One fixed angle.", {"id": "slam", "caption": "One wedge survives."}),
    ("noodle", "Fixed? No matter how fast the boat goes?", {"id": "wow"}),
    ("pip", "Fixed. Its half-angle obeys sine alpha equals one third. Kelvin proved it in 1887.", {"id": "why"}),
    ("noodle", "So a jet ski and a tanker carve the exact same V?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

EQS = {"wake": r"$\sin\alpha = \dfrac{1}{3}\quad(\alpha \approx 19.5^\circ)$"}

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
ALPHA = math.radians(19.5)                      # Kelvin half-angle, arcsin(1/3) ~ 19.47 deg


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "degrees"), s("test") + 1.4), _wt(("build", "faster"), s("build") + 2.0),
            _wt(("slam", "wedge"), s("slam") + 0.8), _wt(("why", "third"), s("why") + 1.6)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.26, 540, 600),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 600),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.20, 540, 620),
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
        B.red_arrow(ctx, 710, 560, -2.3, t, L=95)


# ---- the top-down wake card ------------------------------------------------------------------------
def wake_card(ctx, t, tl, a):
    """A boat seen from above; its V-wake edge is pinned at 19.5 deg while a speed readout climbs."""
    if a < 0.03:
        return
    s = tl.s
    ca, sa = math.cos(ALPHA), math.sin(ALPHA)
    ax, ay, L = 310.0, 0.0, 660.0                                              # boat apex, wedge length
    ux, uy = ax - L * ca, ay - L * sa                                          # upper edge end
    lx, ly = ax - L * ca, ay + L * sa                                          # lower edge end
    kspd = ease(clamp(prog(t, s("test") + 0.2, s("why")), 0, 1))              # speed readout climbs test->why
    knots = lerp(8.0, 24.0, kspd)
    bob = 7.0 * math.sin(t * 6.0) * (0.3 + 0.7 * kspd)                        # faster boat = livelier wake
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    D.vgrad(ctx, (0.16, 0.34, 0.52), (0.10, 0.24, 0.40), -360, 360)            # water, top-down
    # boat track
    ctx.save(); ctx.set_dash([14, 12]); ctx.move_to(-440, ay); ctx.line_to(ax + 60, ay)
    ctx.set_source_rgba(1, 1, 1, 0.30); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    # the wedge: faint foam fill
    ctx.move_to(ax, ay); ctx.line_to(ux, uy + bob * 0.3); ctx.line_to(lx, ly - bob * 0.3); ctx.close_path()
    ctx.set_source_rgba(0.80, 0.90, 0.98, 0.14); ctx.fill()
    # nested wake chevrons (the transverse waves), tips trailing the boat
    for k in range(1, 8):
        tx = ax - k * 78
        if tx < ux + 20:
            break
        half = (ax - tx) * (sa / ca)
        ctx.move_to(tx, ay - half + bob * 0.2); ctx.line_to(tx + 44, ay + bob * 0.4); ctx.line_to(tx, ay + half - bob * 0.2)
        ctx.set_source_rgba(0.90, 0.96, 1.0, 0.33); ctx.set_line_width(4); ctx.stroke()
    # the two bright wedge edges
    for ex, ey in ((ux, uy), (lx, ly)):
        ctx.move_to(ax, ay); ctx.line_to(ex, ey + (bob * 0.3 if ey < 0 else -bob * 0.3))
        ctx.set_source_rgb(0.96, 0.99, 1.0); ctx.set_line_width(7); ctx.stroke()
    # protractor on the upper edge
    pr = 150.0
    ctx.new_path(); ctx.arc(ax, ay, pr, math.pi, math.pi + ALPHA); ctx.set_source_rgba(*GOLD, 0.95); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(ax - pr - 8, ay); ctx.line_to(ax - pr + 8, ay); ctx.stroke()
    # boat (pointing along +x, direction of travel)
    ctx.save(); ctx.translate(ax, ay + bob)
    ctx.move_to(52, 0); ctx.curve_to(40, -26, -34, -24, -40, -16); ctx.line_to(-40, 16); ctx.curve_to(-34, 24, 40, 26, 52, 0); ctx.close_path()
    ctx.set_source_rgb(0.95, 0.86, 0.35); ctx.fill_preserve(); ctx.set_source_rgb(0.20, 0.16, 0.10); ctx.set_line_width(4); ctx.stroke()
    D.rrect(ctx, -22, -13, 30, 26, 8); ctx.set_source_rgb(0.30, 0.52, 0.72); ctx.fill(); ctx.restore()
    ctx.restore()
    # frame + readouts
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    D.label(ctx, f"SPEED: {knots:.0f} kn", -250, -300, size=34, fg=INK, bg=TEAL, alpha=min(1, a))
    ke = min(1, prog(t, _wt(("test", "degrees"), s("test") + 1.2), _wt(("test", "degrees"), s("test") + 1.2) + 0.35))
    if ke > 0.03 and t > s("test"):
        D.label(ctx, "α = 19.5°  (LOCKED)", 250, -300, size=34, fg=INK, bg=GOLD, alpha=ke)
    kb = min(1, prog(t, s("build") + 1.6, s("build") + 2.0))
    if s("build") + 1.4 < t < s("ask") and kb > 0.03:
        D.label(ctx, "DISPERSIVE WAVES", 0, 322, size=40, fg=INK, bg=CORAL, alpha=kb)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    wake_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("why") + 0.15, s("why") + 0.5))))
    B.eq_card(ctx, t, s("why") + 0.3, s("loop") - 0.1, B.EQ["wake"], cy=600, maxw=470, sub="Kelvin wake half-angle, any speed")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
