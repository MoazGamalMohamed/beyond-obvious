"""BO-132 (Mon Apr 5 2027): what the crack of a whip really is.

Claim: the crack is a small sonic boom. A loop runs down the tapering whip and speeds up; the boom comes when the LOOP reaches the
speed of sound (~343 m/s, ~767 mph at 20 C), at which moment the tip is moving about twice as fast as the loop.
Sources: A. Goriely & T. McMillen, "Shape of a cracking whip", Phys. Rev. Lett. 88, 244301 (2002); EurekAlert summary (Univ. of
Arizona, 2002); P. Krehl et al., Shock Waves 8, 1 (1998), high-speed film of the shock.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-132", hook="IT HITS NOTHING.\nSO WHY THE *BANG?*", hook_out=2.3, hook_y=290, bpm=122, peak="math", clean_audio=True,
            next_tease="Which paper cuts you the worst?")
SCRIPT = [
    ("noodle", "Whoa! What did my whip just hit?", {"id": "claim"}),
    ("pip", "Nothing. It broke the sound barrier.", {"id": "fact"}),
    ("noodle", "My whip? The one from the costume shop?", {"id": "shock"}),
    ("pip", "That crack is a tiny sonic boom, like a fighter jet makes.", {"id": "boom"}),
    ("noodle", "But my hand barely moved!", {"id": "hand"}),
    ("pip", "It didn't have to. Your flick makes a loop, and the loop runs down the whip.", {"id": "run"}),
    ("pip", "The whip gets thinner, so the same push moves less and less leather.", {"id": "thin"}),
    ("pip", "Faster. Faster. Faster!", {"id": "fast"}),
    ("noodle", "So the tip goes boom!", {"id": "tip"}),
    ("pip", "Everyone thinks so. But two mathematicians showed it's the loop that booms.", {"id": "math"}),
    ("pip", "By then, the tip is already going twice as fast.", {"id": "twice"}),
    ("noodle", "Costume shop. Seven bucks. Watch this!", {"id": "loop"}),
]
SFX = [("claim", "ding_hi", -0.2), ("fact", "pop"), ("shock", "pop"), ("boom", "whoosh", 0.1), ("hand", "pop"), ("run", "whoosh", -0.1), ("thin", "whoosh", -0.1), ("fast", "whoosh", 0.1),
       ("tip", "ding_hi", 0.5), ("math", "pop"), ("twice", "pop"), ("loop", "pop"), ("loop", "ding_hi", 2.1)]
SKY = ((0.28, 0.16, 0.45), (1.0, 0.62, 0.35)); SUN = (1, 0.80, 0.42)


def ranch(c, blur=8):
    Z.field(c, blur=blur, floor=1440, sky=SKY, hills=((0.62, 0.28, 0.36), (0.42, 0.18, 0.30)), ground=((0.86, 0.52, 0.28), (0.45, 0.20, 0.18)), sun=(1080, 940), sun_col=SUN, clouds=False, tag="ranch")


def whip(ctx, x, y, L, s, R=70, w0=26, w1=4, ang=0.0, hot=0.0, sag=0.0):
    """Whip from the hand at (x, y): straight out to the loop at s (0..1 of its length), round it, and back over the top to the tip.
    Constant length L, so the tip really does move twice as fast as the loop. Returns loop and tip positions."""
    s = clamp(s, 0.02, 1.0); R = min(R, max(3, L * (1 - s) * 0.5)); pts = []; half = math.pi * R; sl = s * L; n = 90
    for i in range(n + 1):
        d = i / n * (L + (0 if s < 1 else 0)); a = sl - half * 0.5
        if d <= a or R < 4:
            px, py = d, sag * math.sin(math.pi * d / max(1, a)) if a > 0 else 0
        elif d <= a + half:
            q = (d - a) / R; px, py = a + R * math.sin(q), -R + R * math.cos(q)
        else:
            px, py = a - (d - a - half), -2 * R - 10 * math.sin((d - a - half) / 60)
        pts.append((px, py))
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    for pas in (0, 1):
        for i in range(n):
            w = lerp(w0, w1, (i / n) ** 0.8); ctx.move_to(*pts[i]); ctx.line_to(*pts[i + 1]); ctx.set_line_cap(1)
            ctx.set_source_rgb(*(INK if pas == 0 else (0.62 + 0.10 * (i % 2), 0.32 + 0.06 * (i % 2), 0.16))); ctx.set_line_width(w + (9 if pas == 0 else 0)); ctx.stroke()
    ctx.move_to(-95, 0); ctx.line_to(12, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(46); ctx.stroke_preserve(); ctx.set_source_rgb(0.35, 0.15, 0.12); ctx.set_line_width(32); ctx.stroke()
    lp = (max(0, sl - half * 0.5) + R, -R); tp = pts[-1]
    if hot:
        S.glow(ctx, *lp, 190, (1, 0.75, 0.3), 0.8 * hot)
    a = [ctx.user_to_device(*p) for p in (lp, tp)]; ctx.restore(); return [ctx.device_to_user(*p) for p in a]


def boom(ctx, x, y, t, t0, R=900, cone=0.0):
    """Shock rings and a white flash."""
    for i in range(3):
        k = prog(t, t0 + i * 0.05, t0 + 0.7 + i * 0.05)
        if 0 < k < 1:
            ctx.arc(x, y, R * ease_out(k) * (1 - 0.18 * i) + 1, 0, TAU); ctx.set_source_rgba(1, 1, 1, 0.9 * (1 - k)); ctx.set_line_width(34 * (1 - k) + 2); ctx.stroke()
    k = prog(t, t0, t0 + 0.32)
    if 0 < k < 1:
        S.glow(ctx, x, y, 420, (1, 0.97, 0.8), 1 - k)
        ctx.save(); ctx.translate(x, y); ctx.scale(0.5 + 0.8 * k, 0.5 + 0.8 * k)
        for i in range(24):
            q = i / 24 * TAU; rr = 190 if i % 2 == 0 else 88; ctx.line_to(rr * math.cos(q), rr * math.sin(q))
        ctx.close_path(); D.fill_stroke(ctx, YELLOW, lw=12, alpha=1 - k ** 3); ctx.restore()


def hat(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-85, -12); ctx.curve_to(-95, -150, -50, -150, 0, -118); ctx.curve_to(50, -150, 95, -150, 85, -12); ctx.close_path(); ctx.set_source(lin(0, -140, 0, 0, (0, (0.72, 0.42, 0.24)), (1, (0.46, 0.22, 0.12)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(-190, -34); ctx.curve_to(-120, 26, 120, 26, 190, -34); ctx.curve_to(120, 0, -120, 0, -190, -34); ctx.close_path(); ctx.set_source_rgb(0.62, 0.34, 0.19); ctx.set_line_width(26); ctx.stroke_preserve(); ctx.fill(); ctx.move_to(-190, -40); ctx.curve_to(-120, 38, 120, 38, 190, -40); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.rectangle(-84, -44, 168, 24); ctx.set_source_rgb(*D.CORAL); ctx.fill(); ctx.restore()


def cowboy(c, t, actor):
    """Noodle in a hat that follows the acting."""
    q = actor.draw(c, t); s = q["s"]; r = q["rot"]; y = q["y"] - 262 * s; hat(c.ctx, q["x"] + 262 * s * math.sin(r), y + (262 * s) * (1 - math.cos(r)), s * 0.92, r - 0.06); return q


N1 = Actor("noodle", [(None, dict(x=260, y=1590, s=1.05, mood="shocked", pose=((-60, -60), (95, -40)), look=(0.9, -0.4), rot=-0.06)), (("claim", "hit"), dict(pose=((-80, -30), (95, -40)), mood="neutral"))])
def s_claim(c, t):
    ranch(c); s = 1.0 if t > 0.0 else 0.97
    with c.plane() as ctx:
        cowboy(c, t, N1); lp, tp = whip(ctx, 480, 1424, 540, 1.0, ang=-0.55 + 0.35 * ease(prog(t, 0.25, 0.9)) + 0.03 * math.sin(t * 5), sag=40 * prog(t, 0.3, 1.0))
        boom(ctx, 480 + 540 * math.cos(-0.55), 1424 + 540 * math.sin(-0.55), t + 0.12, 0.0)

P2 = Actor("pip", [(None, dict(x=780, y=1600, s=1.15, mood="deadpan", pose="hips", flip=True, look=(-0.6, 0))), (("fact", "sound"), dict(pose="up", mood="smug"))])
N2 = Actor("noodle", [(None, dict(x=300, y=1600, s=1.0, mood="shocked", pose="rest", look=(0.8, 0)))])
def s_fact(c, t):
    ranch(c)
    with c.plane():
        cowboy(c, t, N2); P2.draw(c, t)

N3 = Actor("noodle", [(None, dict(x=470, y=1650, s=1.5, mood="shocked", pose="point_r", look=(0.6, -0.3))), (("shock", "one"), dict(mood="worried", pose="chin", look=(0.8, -0.2)))])
def s_shock(c, t):
    ranch(c, 14)
    with c.plane() as ctx:
        cowboy(c, t, N3); k = c.on("shock", "one")
        ctx.save(); ctx.translate(890, 1010); ctx.rotate(0.12 * math.sin(t * 5)); ctx.scale(max(0.03, k), max(0.03, k)); D.rrect(ctx, -115, -80, 230, 160, 18); D.fill_stroke(ctx, (1, 0.95, 0.55), lw=9); ctx.arc(-80, 0, 12, 0, TAU); ctx.set_source_rgb(*INK); ctx.fill(); D.text(ctx, "7 bucks", 18, 0, 50, (0.86, 0.16, 0.22)); ctx.restore()

def s_boom(c, t):
    """The jet and its cone; the whip's crack is the same thing, tiny."""
    ranch(c, 14); x = lerp(-200, 760, ease_out(c.u)); y = 800 - 160 * c.u
    with c.plane() as ctx:
        ctx.move_to(x + 250, y); ctx.line_to(x - 1400, y - 900); ctx.line_to(x - 1400, y + 900); ctx.close_path(); ctx.set_source(lin(x + 250, 0, x - 900, 0, (0, WHITE, 0.55), (1, WHITE, 0.0))); ctx.fill()
        for sg in (-1, 1):
            ctx.move_to(x + 250, y); ctx.line_to(x - 1400, y + sg * 900); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(9); ctx.stroke()
        ctx.save(); ctx.translate(x, y); ctx.scale(1.2, 1.2)
        ctx.move_to(210, 0); ctx.curve_to(120, -34, 40, -36, -190, -30); ctx.line_to(-250, -110); ctx.line_to(-290, -110); ctx.line_to(-262, 0); ctx.line_to(-262, 26); ctx.curve_to(-80, 40, 120, 34, 210, 0); ctx.close_path(); ctx.set_source(lin(0, -60, 0, 40, (0, (0.86, 0.90, 0.95)), (1, (0.45, 0.50, 0.60)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
        ctx.move_to(40, 6); ctx.line_to(-150, 110); ctx.line_to(-205, 110); ctx.line_to(-120, 6); ctx.close_path(); D.fill_stroke(ctx, (0.62, 0.67, 0.76), lw=9); ctx.move_to(130, -24); ctx.curve_to(100, -64, 40, -66, 14, -34); ctx.close_path(); D.fill_stroke(ctx, (0.30, 0.62, 0.88), lw=8)
        S.glow(ctx, -290, 0, 90, (1, 0.6, 0.2), 0.9); ctx.restore()
        k = c.on("boom", "boom"); S.tag(ctx, "sonic boom", 330, 1290, 420, 1010 - 60 * c.u, k, size=68)

N5 = Actor("noodle", [(None, dict(x=430, y=1630, s=1.4, mood="worried", pose=((-40, 60), (100, -30)), look=(0.8, -0.1))), (("hand", "barely"), dict(pose=((-40, 60), (100, -70)), glide=0.15)), (("hand", "moved"), dict(pose=((-40, 60), (100, -30)), glide=0.15))])
def s_hand(c, t):
    ranch(c, 12)
    with c.plane():
        cowboy(c, t, N5)

def track(c, t, s, zoomw=1.0, hot=0.0, speed=None, tags=()):
    """Side view of the whip on a dark dusk sky: the loop runs left to right."""
    ranch(c, 18)
    with c.plane() as ctx:
        ctx.rectangle(-400, -200, 1900, 2400); ctx.set_source_rgba(0.08, 0.04, 0.18, 0.45); ctx.fill()
        return whip(ctx, 130, 1010, 850, s, R=100, w0=44, w1=5, hot=hot)

def s_run(c, t):
    k = prog(t, c.w("run", "loop"), c.t1); s = lerp(0.12, 0.55, k)
    lp, tp = track(c, t, s)
    with c.plane() as ctx:
        S.arrow(ctx, 150, 1170, 150, 1085, c.on("run", "flick"), 30, YELLOW); S.arrow(ctx, 250, 1240, 250 + 480 * s, 1240, prog(t, c.w("run", "runs"), c.w("run", "runs") + 0.4), 34, YELLOW)

def loop_pos(c, s, L=850, R=100):
    R = min(R, max(3, L * (1 - s) * 0.5)); return 130 + max(0, s * L - math.pi * R / 2) + R, 1010 - R

def s_thin(c, t):
    s = lerp(0.55, 0.72, c.u); track(c, t, s)
    with c.plane() as ctx:
        S.tag(ctx, "thick", 250, 1290, 235, 1035, c.on("thin", 0.1), size=62); x, y = loop_pos(c, s); S.tag(ctx, "thin", x - 330, 690, x - 130, y - 100, c.on("thin", "thinner"), size=48)
        k = c.on("thin", "less")
        if k > 0.05:
            S.tag(ctx, "same push", x + 60, 620, x, y - 100, k, size=58, bg=YELLOW)

def s_fast(c, t):
    k = (prog(t, c.t0, c.t1) ** 2.2); s = lerp(0.72, 0.985, k); track(c, t, s, hot=0.4 + 0.6 * k); x, y = loop_pos(c, s)
    with c.plane() as ctx:
        for i in range(9):
            yy = 780 + i * 60; u = (t * (2 + 4 * k) + i * 0.37) % 1; ctx.move_to(1300 - 1700 * u, yy); ctx.line_to(1300 - 1700 * u - 260 * (0.4 + k), yy); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()

N9 = Actor("noodle", [(None, dict(x=470, y=1640, s=1.45, mood="happy", pose="up", look=(0.4, -0.4), rot=0.05))])
def s_tip(c, t):
    ranch(c, 12)
    with c.plane() as ctx:
        boom(ctx, 800, 900, t, c.w("tip", "boom"), 700); cowboy(c, t, N9)

def s_math(c, t):
    """Freeze at the boom: the shock is centred on the loop, not on the tip."""
    s = 0.90; t0 = c.w("math", "loop"); track(c, t, s, hot=prog(t, t0, t0 + 0.2)); x, y = loop_pos(c, s); L = 850; R = min(100, L * (1 - s) * 0.5); tx = 130 + max(0, s * L - math.pi * R / 2) - (L - (s * L - math.pi * R / 2) - math.pi * R)
    with c.plane() as ctx:
        tw = c.i == 10
        if not tw:
            for i in range(3):
                boom(ctx, x, y, t, t0 + i * 0.55, 620)
            q = c.on("math", "everyone"); S.tag(ctx, "the tip?", tx - 40, 720, tx, y - R - 4, q * (1 - prog(t, t0 - 0.2, t0)), size=60); S.tag(ctx, "the loop!", x - 90, 700, x, y - 20, c.on("math", "loop"), size=78, bg=YELLOW)
        else:
            S.tag(ctx, "speed of sound", 640, 720, x, y - 20, c.on("twice", 0.05), size=54, bg=(0.75, 0.93, 1)); k = c.on("twice", "twice")
            S.arrow(ctx, 330, 1160, 560, 1160, c.on("twice", 0.05), 30, (0.35, 0.75, 1)); S.arrow(ctx, 330, 1260, 790, 1260, k, 30, D.CORAL)
            D.text(ctx, "loop", 210, 1160, 62, WHITE, INK, sw=16)
            if k > 0.05:
                D.text(ctx, "tip", 210, 1260, 62, WHITE, INK, sw=16); D.text(ctx, "2x", 860, 1260, 96 * min(1, k), YELLOW, INK, sw=22)

N12 = Actor("noodle", [(None, dict(x=260, y=1590, s=1.05, mood="smug", pose="hips", look=(0, 0))), (("loop", "seven"), dict(pose=((-60, -60), (60, -110)), look=(0.4, 0))), (("loop", "watch"), dict(pose=((-60, -60), (30, -130)), look=(0.9, -0.4), rot=-0.12)),
                      (("loop", "this", 0.25), dict(pose=((-60, -60), (95, -40)), rot=-0.06, mood="shocked", glide=0.12))])
def s_loop(c, t):
    ranch(c); t0 = c.w("loop", "this") + 0.36
    with c.plane() as ctx:
        cowboy(c, t, N12); k = prog(t, c.w("loop", "watch"), t0)
        if t > c.w("loop", "watch"):
            whip(ctx, 480 - 60 * (1 - k), 1424 - 60 * (1 - k), 540, lerp(0.45, 1.0, k * k), R=80, ang=-0.55)
        boom(ctx, 480 + 540 * math.cos(-0.55), 1424 + 540 * math.sin(-0.55), t, t0)

STAGE = Stage([
    Shot(None, s_claim, ((1.10, 600, 1150), (1.0, 540, 1090))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1090), (1.10, 570, 1140)), "left"),
    Shot(("shock", -0.06), s_shock, ((1.0, 540, 1110), (1.08, 560, 1140))),
    Shot(("boom", -0.08), s_boom, ((1.0, 540, 960), (1.05, 540, 940)), "right"),
    Shot(("hand", -0.06), s_hand, ((1.0, 500, 1110), (1.12, 540, 1200))),
    Shot(("run", -0.08), s_run, ((1.05, 480, 1030), (0.98, 540, 1000)), "zoom", keys=[(("run", "loop"), (1.2, 470, 1000))]),
    Shot(("thin", -0.05), s_thin, ((0.98, 540, 1000), (1.05, 560, 1000))),
    Shot(("fast", -0.05), s_fast, ((1.05, 560, 1000), (1.45, 700, 960))),
    Shot(("tip", -0.05), s_tip, ((1.05, 540, 1110), (1.0, 540, 1100))),
    Shot(("math", -0.08), s_math, ((1.0, 540, 1000), (1.25, 600, 960)), "iris"),
    Shot(("twice", -0.05), s_math, ((1.0, 540, 1000), (1.04, 540, 1000))),
    Shot(("loop", -0.08), s_loop, ((1.0, 540, 1090), (1.10, 600, 1150)), "left"),
], cap_y=1545, shakes=[(0.0, 0.4, 22), (("tip", "boom"), 0.4, 18), (("math", "loop"), 0.35, 14), (("loop", "this", 0.36), 0.4, 20)],
   beats=[("claim", "hit"), ("fact", "sound"), ("shock", "one"), ("boom", "boom"), ("run", "flick"), ("run", "runs"), ("thin", "thinner"), ("thin", "less"), ("math", "two"), ("math", "loop"), ("twice", "twice"), ("loop", "watch")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
