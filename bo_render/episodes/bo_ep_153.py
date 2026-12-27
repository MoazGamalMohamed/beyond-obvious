"""BO-153 (Mon Apr 26 2027): why ice cracks in a drink (thermal shock).

Claim: a cube straight from the freezer (about 0 F, -18 C) is far below the melting point. In a drink its outside warms to 32 F within
moments and expands, about 0.1 percent; the inside is still cold and does not. The stretched skin pulls on the middle and brittle ice snaps.
Wet, melting ice is already at 32 F all through, so there is no difference left and no crack.
Numbers: linear expansion of ice 5e-5 per C x 18 C = 0.09 percent (computed). Sources: V. F. Petrenko and R. W. Whitworth, Physics of
Ice (1999); standard thermal-shock physics; hot glass and cold water: Corning/Pyrex care guides.
"""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

GROW = 5.0e-5 * 18 * 100; assert 0.08 < GROW < 0.1
META = dict(id="BO-153", hook="WHY IS MY ICE\n*SCREAMING?*", hook_out=2.4, hook_y=250, bpm=126, peak="crack", clean_audio=True,
            next_tease="You're not sick. So why is your nose running?")
SCRIPT = [
    ("noodle", "Help! My ice is screaming!", {"id": "claim", "gap": 0.55}),
    ("pip", "It's cracking. You gave it a shock.", {"id": "fact"}),
    ("pip", "Fresh from the freezer, the cube is deep frozen, right to the middle.", {"id": "cold"}),
    ("pip", "Drop it in a drink, and the outside warms up first. Warmer ice takes up more room.", {"id": "swell"}),
    ("pip", "But the inside is still cold. It refuses to grow.", {"id": "inside"}),
    ("pip", "The skin pulls out. The middle holds on. Until", {"id": "give"}),
    ("noodle", "Aah!", {"id": "crack", "gap": 0.55}),
    ("noodle", "How do I make it stop?", {"id": "ask"}),
    ("pip", "Let the ice sit until it's shiny and wet. Then it's the same temperature all through. Nothing to fight about.", {"id": "wet"}),
    ("pip", "Glass does this too. So never put a hot dish under cold water.", {"id": "glass"}),
    ("noodle", "Shh. Easy, little guy.", {"id": "loop"}),
]
SFX = [("claim", "pop"), ("fact", "pop"), ("cold", "whoosh", -0.1), ("swell", "whoosh", -0.1), ("inside", "pop"), ("give", "riser", 0.3), ("ask", "pop"), ("wet", "ding", 0.2), ("glass", "whoosh", -0.1), ("loop", "pop")]


def snap(sr, seed, f=2600, n=5):
    """An ice crack: a few sharp clicks, each ringing briefly."""
    r = np.random.default_rng(seed); x = np.zeros(int(0.45 * sr)); t = np.arange(int(0.10 * sr)) / sr; at = 0.0
    for i in range(n):
        g = 1.0 if i == 0 else r.uniform(0.2, 0.6); k = int(at * sr); q = np.zeros_like(t)
        for ff, a, d in ((f, 1.0, 0.012), (f * 1.73, 0.6, 0.008), (f * 0.52, 0.7, 0.020)):
            q += a * np.sin(TAU * ff * r.uniform(0.95, 1.05) * t + r.uniform(0, 6)) * np.exp(-t / d)
        x[k:k + len(q)] += g * q[:len(x) - k]; at += r.uniform(0.018, 0.07)
    return x / np.abs(x).max()
def cracks(tl):
    return [0.12, tl.s("crack") - 0.42, tl.e("loop") + 0.25]
def sounds(tl, sr):
    a = cracks(tl); return [(a[0], snap(sr, 3), 2.2), (a[1], snap(sr, 8, 2100, 8), 2.6), (a[2], snap(sr, 5, 3000, 3), 1.6)]

ICE0, ICE1 = (0.88, 0.97, 1.0), (0.42, 0.74, 0.96)
def bar(c, blur=9):
    Z.kitchen(c, blur=blur, floor=1400, wall=((0.98, 0.52, 0.42), (0.80, 0.26, 0.36)), tile=(1.0, 0.72, 0.58), top=((0.99, 0.90, 0.72), (0.84, 0.60, 0.40)), window=False, tag="coral")
def face(ctx, x, y, s, t, mood="scream", look=(0, 0)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1):
        P.oval(ctx, sd * 42, -20, 27, 33, WHITE, 7); P.oval(ctx, sd * 42 + 10 * look[0], -20 + 12 * look[1], 10, 12, INK, 0)
    if mood == "scream":
        P.oval(ctx, 0, 46, 28, 34 + 6 * math.sin(t * 40), (0.25, 0.05, 0.14), 7); P.line(ctx, [(-70, -72), (-26, -60)], 9); P.line(ctx, [(70, -72), (26, -60)], 9)
    elif mood == "calm":
        P.path(ctx, "M -26 36 C -10 56 10 56 26 36"); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()
    else:
        P.line(ctx, [(-24, 44), (24, 44)], 8)
    ctx.restore()
def cube(ctx, x, y, a, rot=0.0, wet=0.0):
    """Solid ice cube, side a."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); h = a / 2; D.rrect(ctx, -h, -h, a, a, a * .14); ctx.set_source(lin(-h, -h, h, h, (0, ICE0, 0.96), (1, ICE1, 0.92))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(max(6, a * .035)); ctx.stroke()
    P.line(ctx, [(-h * .72, -h * .30), (-h * .72, -h * .72), (-h * .25, -h * .72)], a * .05, (1, 1, 1, 0.9)); ctx.restore()
def bolt(ctx, x, y, a, k, seed=2, w=9):
    """A crack that runs out from the middle, k = how far."""
    r = S.rng(seed)
    for i in range(5):
        an = i * TAU / 5 + 0.5; px, py = 0, 0; pts = [(x, y)]
        for j in range(5):
            an2 = an + r.uniform(-0.7, 0.7); st = a * 0.13; px += st * math.cos(an2); py += st * math.sin(an2); lim = a * .46; pts.append((x + clamp(px, -lim, lim), y + clamp(py, -lim, lim)))
        n = max(1, int(1 + 5 * k)); P.line(ctx, pts[:n + 1] if k > 0.02 else pts[:1] * 2, w, WHITE, w * 0.55)
def glass(ctx, x, y, s, t, mood, jolt=0.0, drink=(0.98, 0.70, 0.22)):
    """Tall glass of iced tea; the front cube has the face."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); S.shadow(ctx, 0, 6, 220, 26, 0.45); P.path(ctx, "M -205 -560 L -170 0 L 170 0 L 205 -560 Z"); ctx.set_source_rgba(0.88, 0.97, 1, 0.45); ctx.fill()
    P.path(ctx, "M -194 -430 L -168 -8 L 168 -8 L 194 -430 Z"); ctx.set_source(lin(0, -430, 0, 0, (0, drink, 0.92), (1, tuple(k * .72 for k in drink), 0.96))); ctx.fill(); b = 7 * math.sin(t * 2.4)
    cube(ctx, 84, -400 + b, 150, 0.35); cube(ctx, -92, -180 - b, 140, -0.25); j = jolt * 9 * math.sin(t * 70); cube(ctx, -30 + j, -350 - b, 220, 0.10 + 0.03 * math.sin(t * 3)); face(ctx, -30 + j, -350 - b, 1.0, t, mood)
    P.path(ctx, "M -205 -560 L -170 0 L 170 0 L 205 -560"); ctx.set_source_rgb(*INK); ctx.set_line_width(13); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke(); P.oval(ctx, 0, -560, 205, 26, None); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke(); P.line(ctx, [(-160, -480), (-140, -120)], 14, (1, 1, 1, 0.75)); ctx.restore()
def bang(ctx, x, y, r, k):
    if 0 < k < 1:
        for i in range(12):
            a = i * TAU / 12 + 0.1; P.line(ctx, [(x + r * (0.7 + 0.5 * k) * math.cos(a), y + r * (0.7 + 0.5 * k) * math.sin(a)), (x + r * (0.95 + 0.7 * k) * math.cos(a), y + r * (0.95 + 0.7 * k) * math.sin(a))], 18 * (1 - k) + 2, WHITE, 6)

N1 = Actor("noodle", [(None, dict(x=250, y=1540, s=1.35, mood="shocked", pose="up", look=(0.9, -0.2)))])
def s_claim(c, t):
    bar(c); q = max(0, 1 - max(0, t - 0.12) * 1.2)
    with c.plane() as ctx:
        N1.draw(c, t); glass(ctx, 765, 1550, 1.25, t, "scream", 0.3 + q); bang(ctx, 725, 1105, 210, prog(t, 0.12, 0.5))
P2 = Actor("pip", [(None, dict(x=260, y=1540, s=1.45, mood="deadpan", pose="point_r", look=(0.7, -0.2)))])
def s_fact(c, t):
    bar(c)
    with c.plane() as ctx:
        P2.draw(c, t); glass(ctx, 765, 1550, 1.25, t, "scream", 0.5); P.say(ctx, "shocked", 720, 640, c.on("fact", "shock"), 90, YELLOW)

def cut(c, t, warm=0.0, grow=0.0, kr=0.0, bg=0.0, txt=True, jig=0.0):
    """Cross-section of the cube. warm = skin at 32 F, grow = drawn swelling, kr = crack."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); A, Bc = ((0.10, 0.20, 0.46), (0.03, 0.08, 0.24)), ((0.98, 0.72, 0.30), (0.78, 0.38, 0.12)); m = lambda i: tuple(lerp(A[i][k], Bc[i][k], bg) for k in range(3)); ctx.set_source(lin(0, 0, 0, H, (0, m(0)), (1, m(1)))); ctx.fill()
    with c.plane() as ctx:
        r = S.rng(6)
        for i in range(34):
            x, y = r.uniform(0, W), (r.uniform(0, H) - t * 60 * (1 if bg > 0.5 else -0.4)) % H
            P.oval(ctx, x, y, 9, 9, (1, 1, 1, 0.35 if bg > 0.5 else 0.7), 0)
        x, y = 540 + jig * 8 * math.sin(t * 60), 860; a = 640 + 70 * grow; h = a / 2; D.rrect(ctx, x - h, y - h, a, a, 90); sk = tuple(lerp(ICE1[k], (1.0, 0.62, 0.42)[k], warm) for k in range(3)); ctx.set_source_rgb(*sk); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
        b = 430; D.rrect(ctx, x - b / 2, y - b / 2, b, b, 60); ctx.set_source(lin(x - b / 2, y - b / 2, x + b / 2, y + b / 2, (0, ICE0), (1, ICE1))); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.55); ctx.set_line_width(7); ctx.set_dash([20, 16]); ctx.stroke(); ctx.set_dash([])
        if grow > 0.02:                                       # the skin pulls out, the middle holds
            for i in range(4):
                an = i * math.pi / 2; ux, uy = math.cos(an), math.sin(an); S.arrow(ctx, x + ux * (h + 18), y + uy * (h + 18), x + ux * (h + 40 + 90 * grow), y + uy * (h + 40 + 90 * grow), 1, 34, YELLOW)
        bolt(ctx, x, y, 620, kr, 9, 17) if kr > 0 else None
        return x, y
def s_cold(c, t):
    x, y = cut(c, t)
    with c.plane() as ctx:
        face(ctx, x, y - 10, 1.7, t, "flat"); k = c.on("cold", "deep"); P.shout(ctx, "0°F", 540, 380, k, 170, (0.65, 0.90, 1)); S.tag(ctx, "0°F here too", 700, 1360, x + 60, y + 170, c.on("cold", "middle"), size=74, bg=(0.75, 0.93, 1))
def s_swell(c, t):
    a = c.w("swell", "warms"); w = ease(prog(t, a - 0.1, a + 0.6)); g = ease(prog(t, c.w("swell", "takes"), c.w("swell", "room"))); x, y = cut(c, t, w, g, 0, ease(prog(t, c.t0, c.t0 + 0.35)))
    with c.plane() as ctx:
        face(ctx, x, y - 10, 1.7, t, "flat"); P.say(ctx, "outside: 32°F", 540, 285, c.on("swell", "first"), 84, (1, 0.74, 0.58)); P.say(ctx, "0.1% bigger", 540, 1450, c.on("swell", "room"), 84, YELLOW)
def s_inside(c, t):
    x, y = cut(c, t, 1, 1, 0, 1, jig=0.3)
    with c.plane() as ctx:
        face(ctx, x, y - 10, 1.7, t, "scream", (0, 0)); P.say(ctx, "inside: still 0°F", 540, 285, c.on("inside", "still"), 84, (0.75, 0.93, 1)); P.say(ctx, "not growing", 540, 1450, c.on("inside", "refuses"), 84, WHITE)
def s_give(c, t):
    q = prog(t, c.t0, c.t1); x, y = cut(c, t, 1, 1 + 0.25 * q, 0, 1, jig=0.3 + 2.0 * q)
    with c.plane() as ctx:
        face(ctx, x, y - 10, 1.7, t, "scream", (0, 0)); P.say(ctx, "skin pulls out", 540, 285, c.on("give", "pulls"), 80, (1, 0.74, 0.58)); P.say(ctx, "middle holds on", 540, 1450, c.on("give", "holds"), 80, (0.75, 0.93, 1))
def s_crack(c, t):
    a = cracks(c.tl)[1]; k = prog(t, a, a + 0.12); x, y = cut(c, t, 1, 1, max(0.03, k), 1, jig=1.5 * max(0, 1 - (t - a) * 2))
    with c.plane() as ctx:
        bang(ctx, x, y, 400, prog(t, a, a + 0.45)); P.shout(ctx, "CRACK!", 540, 300, ease_out_back(prog(t, a, a + 0.25)), 210, YELLOW, -0.05)
N8 = Actor("noodle", [(None, dict(x=540, y=1560, s=1.9, mood="worried", pose="up", look=(0, 0)))])
def s_ask(c, t):
    Z.solid(c, (0.16, 0.56, 0.72), (0.05, 0.22, 0.42), WHITE)
    with c.plane():
        N8.draw(c, t)
def s_wet(c, t):
    bar(c); q = ease(prog(t, c.t0, c.w("wet", "wet") + 0.2))
    with c.plane() as ctx:
        S.shadow(ctx, 540, 1470, 300, 30, 0.4); P.oval(ctx, 540, 1462, 300 * q + 1, 40 * q + 1, (0.70, 0.90, 1.0, 0.9), 7); cube(ctx, 540, 1190, 500, 0); face(ctx, 540, 1190, 1.9, t, "calm" if q > 0.7 else "flat")
        for i in range(7):                                    # melt water running down
            k = (t * 0.5 + i * 0.29) % 1; S.droplet(ctx, 330 + i * 70, 960 + 470 * k, 18, 1.4, q * math.sin(k * math.pi))
        for i, (x, y) in enumerate(((770, 980), (330, 1010), (720, 1330))):
            P.sparkle(ctx, x, y, 44 * q * (0.6 + 0.4 * math.sin(t * 6 + i * 2)) + 1, q)
        P.say(ctx, "32°F outside", 300, 640, c.on("wet", "same"), 72, (1, 0.74, 0.58)); P.say(ctx, "32°F inside", 780, 640, c.on("wet", "all"), 72, (1, 0.74, 0.58)); P.say(ctx, "no crack", 540, 790, c.on("wet", "nothing"), 84, (0.62, 0.95, 0.70))
def s_glass(c, t):
    Z.bathroom(c, floor=1440, tint=(0.70, 0.84, 0.70), tag="sinkg"); a = c.w("glass", "cold"); k = prog(t, a, a + 0.3)
    with c.plane() as ctx:
        D.rrect(ctx, 450, -40, 90, 480, 30); D.fill_stroke(ctx, (0.80, 0.84, 0.90), lw=12); D.rrect(ctx, 420, 400, 150, 70, 20); D.fill_stroke(ctx, (0.68, 0.73, 0.82), lw=12)
        S.shadow(ctx, 540, 1330, 420, 34, 0.35); P.path(ctx, "M 130 1010 L 190 1300 C 200 1330 880 1330 890 1300 L 950 1010 Z"); P.ink(ctx, lin(0, 1010, 0, 1320, (0, (1, 0.72, 0.42), 0.75), (1, (1, 0.42, 0.24), 0.8)), 14); D.rrect(ctx, 90, 970, 900, 56, 28); ctx.set_source_rgba(1, 0.88, 0.74, 0.95); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        for i in range(5):
            x = 250 + i * 145; P.line(ctx, [(x + 14 * math.sin(j * .8 + t * 5 + i), 930 - j * 22) for j in range(7)], 13, (1, 1, 1, 0.55 * (1 - k * .5)))
        if k > 0:
            ctx.rectangle(464, 470, 62, lerp(0, 520, k)); ctx.set_source_rgba(0.45, 0.80, 1, 0.9); ctx.fill()
        if k >= 1:
            bolt(ctx, 495, 1150, 560, prog(t, a + 0.3, a + 0.45), 12, 13); P.shout(ctx, "NO!", 800, 560, ease_out_back(prog(t, a + 0.35, a + 0.6)), 200, (1, 0.36, 0.30), 0.06)
        P.say(ctx, "hot glass", 540, 1170, c.on("glass", "hot") * (k < 1), 70, (1, 0.74, 0.58)); P.say(ctx, "cold water", 780, 330, c.on("glass", "cold"), 70, (0.75, 0.93, 1))
N11 = Actor("noodle", [(None, dict(x=250, y=1540, s=1.35, mood="happy", pose="point_r", look=(0.9, -0.2))), (("loop", "guy", 0.35), dict(mood="shocked", pose="up"))])
def s_loop(c, t):
    bar(c); a = cracks(c.tl)[2]
    with c.plane() as ctx:
        N11.draw(c, t); glass(ctx, 765, 1550, 1.25, t, "scream" if t > a else "calm", 0.8 * (t > a)); bang(ctx, 725, 1105, 210, prog(t, a, a + 0.4))

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1000), (1.10, 580, 1060))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1000), (1.06, 580, 1040)), "cut"),
    Shot(("cold", -0.08), s_cold, ((1.0, 540, 900), (1.04, 540, 900)), "zoom"),
    Shot(("swell", -0.05), s_swell, ((1.0, 540, 900), (1.0, 540, 900))),
    Shot(("inside", -0.05), s_inside, ((1.0, 540, 900), (1.03, 540, 900))),
    Shot(("give", -0.05), s_give, ((1.03, 540, 900), (1.08, 540, 900))),
    Shot(("crack", -0.44), s_crack, ((1.0, 540, 880), (1.0, 540, 880))),
    Shot(("ask", -0.08), s_ask, ((1.0, 540, 1050), (1.07, 540, 1100)), "left"),
    Shot(("wet", -0.08), s_wet, ((1.0, 540, 1000), (1.05, 540, 1040)), "up"),
    Shot(("glass", -0.08), s_glass, ((1.0, 540, 940), (1.04, 540, 960)), "right"),
    Shot(("loop", -0.08), s_loop, ((1.10, 580, 1060), (1.0, 540, 1000)), "iris"),
], cap_y=1700, shakes=[(("crack", -0.42), 0.5, 26)], beats=[("claim", "screaming"), ("fact", "shock"), ("cold", "deep"), ("cold", "middle"), ("swell", "drop"), ("swell", "warms"), ("swell", "first"), ("swell", "takes"), ("swell", "room"), ("inside", "still"), ("inside", "refuses"), ("give", "pulls"), ("give", "holds"), ("crack", -0.42), ("wet", "wet"), ("wet", "same"), ("wet", "all"), ("wet", "nothing"), ("glass", "hot"), ("glass", "cold"), ("loop", "easy")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
