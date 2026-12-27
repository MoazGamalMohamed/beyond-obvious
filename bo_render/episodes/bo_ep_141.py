"""BO-141 (Wed Apr 14 2027): cold water shock, and why to float before you swim. Calm, useful tone; nobody is hurt on screen.

Claim: sudden cold water triggers an uncontrollable gasp and fast breathing; a gasp under water means breathing it in. The effects
pass in less than a minute, so lean back, arms and legs out, float until you control your breathing, then call for help or swim.
Sources: RNLI, "Float to live" and "Cold water shock: the facts" (both read); M. J. Tipton, "The initial responses to cold-water
immersion in man", Clinical Science 77, 581 (1989). Temperatures on screen are an example of a spring day; RNLI counts anything
under 15 C (59 F) as cold water.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-141", hook="FELL IN COLD WATER?\nDON'T *SWIM* YET", hook_out=2.4, hook_y=250, bpm=96, peak="float", clean_audio=True,
            next_tease="Mint isn't cold. So who told your mouth?")
SCRIPT = [
    ("noodle", "Cold! Cold! Swim! Swim!", {"id": "claim"}),
    ("pip", "Stop. Don't swim yet.", {"id": "stop"}),
    ("pip", "Sudden cold makes you gasp. You can't choose not to.", {"id": "gasp"}),
    ("pip", "And if your mouth is under water, you breathe in water.", {"id": "under"}),
    ("pip", "So first, keep your face up. Lean back. Arms out. Float.", {"id": "float"}),
    ("pip", "The shock fades in under a minute, and your breath comes back to you.", {"id": "minute"}),
    ("pip", "Then call for help, or swim to safety.", {"id": "then"}),
    ("noodle", "But it's a sunny day!", {"id": "sunny"}),
    ("pip", "In spring, the air warms up fast. The water doesn't.", {"id": "spring"}),
    ("noodle", "Float first. Then swim. Got it.", {"id": "loop"}),
]
SFX = [("claim", "whoosh", -0.3), ("stop", "pop"), ("gasp", "whoosh", -0.1), ("under", "whoosh", -0.1), ("float", "ding", 0.1), ("minute", "whoosh", -0.1), ("then", "pop"), ("sunny", "pop"), ("spring", "whoosh", -0.1), ("loop", "ding", 0.2)]
WL = 1240                                                     # the water line


def wave(x, t, a=12):
    return a * math.sin(x * 0.011 + t * 2.1) + a * 0.5 * math.sin(x * 0.023 - t * 2.9)

def lake(c, t, front=False, deep=0.0):
    """Clear spring lake. front = the water over the lower half of whoever floats in it."""
    if not front:
        Z.field(c, blur=7, floor=2300, sky=((0.36, 0.72, 0.96), (0.90, 0.97, 1.0)), hills=((0.42, 0.62, 0.72), (0.24, 0.52, 0.44)), ground=((0.2, 0.5, 0.7), (0.1, 0.3, 0.5)), sun=(300, 420), tag="lake")
        with c.plane() as ctx:
            ctx.rectangle(-400, WL - 60, 1900, 1300); ctx.set_source(lin(0, WL - 60, 0, WL + 700, (0, (0.62, 0.86, 0.92)), (0.12, (0.16, 0.56, 0.72)), (1, (0.02, 0.18, 0.34)))); ctx.fill()
            for i in range(14):
                x = (i * 173 + t * 22) % 1500 - 200; y = WL - 48 + (i * 37) % 46; P.line(ctx, [(x, y), (x + 60 + i * 5, y)], 5, (1, 1, 1, 0.65))
        return
    with c.plane() as ctx:
        ctx.new_path(); ctx.move_to(-400, 2400)
        for x in range(-400, 1520, 30):
            ctx.line_to(x, WL + wave(x, t))
        ctx.line_to(1510, 2400); ctx.close_path(); ctx.set_source(lin(0, WL, 0, WL + 620, (0, (0.20, 0.62, 0.80), 0.72), (1, (0.02, 0.16, 0.34), 0.97))); ctx.fill()
        P.line(ctx, [(x, WL + wave(x, t)) for x in range(-400, 1520, 30)], 11, (1, 1, 1, 0.92))

def splash(ctx, x, y, t, n=14, k=1.0, seed=5):
    r = S.rng(seed)
    for i in range(n):
        q = (t * 1.5 + r.random()) % 1; a = r.uniform(-1.2, 1.2); S.droplet(ctx, x + 330 * q * math.sin(a), y - 360 * k * q * math.cos(a) * (1.6 - 1.4 * q), 9 + 15 * r.random(), 1.3, 1 - q * 0.5)

def chill(ctx, x, y, t):
    for i in range(5):
        a = -2.6 + i * 0.5; q = 0.5 + 0.5 * math.sin(t * 16 + i); P.line(ctx, [(x + 300 * math.cos(a), y + 300 * math.sin(a)), (x + (330 + 26 * q) * math.cos(a), y + (330 + 26 * q) * math.sin(a))], 11, (0.75, 0.95, 1.0), 5)

def s_claim(c, t):
    lake(c, t); j = 24 * math.sin(t * 17)
    with c.plane() as ctx:
        D.noodle(ctx, 540, 1460 + j * 0.5, s=1.75, t=t, mouth=c.tl.mouth("noodle", t), mood="shocked", look=(0.5 * math.sin(t * 9), -0.2), pose=((-90, -70 + 60 * math.sin(t * 17)), (90, -70 - 60 * math.sin(t * 17))), rot=0.07 * math.sin(t * 17)); chill(ctx, 540, 1130, t)
    lake(c, t, True)
    with c.plane() as ctx:
        splash(ctx, 150, WL + 10, t); splash(ctx, 930, WL + 10, t + 0.4, seed=8)
def ring(ctx, x, y, s, front, t):
    """Life ring Pip sits in."""
    rx, ry = 215 * s, 62 * s
    for k in range(8):
        a0, a1 = k / 8 * TAU, (k + 1) / 8 * TAU
        if (math.sin((a0 + a1) / 2) > 0) == front:
            pts = [(x + rx * math.cos(lerp(a0, a1, i / 8)), y + ry * math.sin(lerp(a0, a1, i / 8))) for i in range(9)]; P.line(ctx, pts, 66 * s, (0.98, 0.35, 0.22) if k % 2 else WHITE, 9)
P2 = Actor("pip", [(None, dict(x=540, y=1330, s=1.9, mood="neutral", pose=((-60, 10), (100, -110)), look=(0, 0)))])
def pip_ring(c, t, x=540, s=1.9, act=None):
    y = WL + 46 + 8 * math.sin(t * 2)
    with c.plane() as ctx:
        ring(ctx, x, y, s, False, t); act.draw(c, t); ring(ctx, x, y, s, True, t)
def s_stop(c, t):
    lake(c, t); pip_ring(c, t, act=P2); lake(c, t, True)
    with c.plane() as ctx:
        P.shout(ctx, "STOP", 540, 560, c.on("stop", 0.05), 250, WHITE, -0.03)

def breath(tt):
    """Breathing against time: fast, ragged gasps that settle into slow, even breaths."""
    k = prog(tt, 0.0, 1.0); return lerp(math.sin(tt * 150) * (0.65 + 0.35 * math.sin(tt * 57)), 0.55 * math.sin(tt * 46), ease(prog(k, 0.35, 0.75)))
def lungs(ctx, x, y, s, q, col=(0.98, 0.62, 0.66)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 + 0.10 * q), s * (1 + 0.10 * q)); P.line(ctx, [(0, -300), (0, -130)], 50, col, 10)
    for sd in (-1, 1):
        P.line(ctx, [(0, -140), (sd * 70, -70)], 40, col, 10); g = f"M {sd * 40} -90 C {sd * 60} -200 {sd * 150} -210 {sd * 200} -60 C {sd * 250} 90 {sd * 250} 220 {sd * 190} 230 C {sd * 130} 230 {sd * 40} 190 {sd * 40} 120 Z"; P.path(ctx, g); P.ink(ctx, lin(0, -200, 0, 230, (0, (1, 0.76, 0.78)), (1, (0.90, 0.42, 0.50))), 11)
    ctx.restore()
def s_gasp(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.10, 0.44, 0.62)), (1, (0.03, 0.14, 0.32)))); ctx.fill(); q = math.sin(t * 15)
    with c.plane() as ctx:
        for i in range(9):
            xx, yy = (i * 211) % 1000 + 40, 260 + (i * 397) % 1150; r = 26 + (i * 7) % 20
            for a in range(3):
                b = a * math.pi / 3 + t * 0.4 + i; P.line(ctx, [(xx - r * math.cos(b), yy - r * math.sin(b)), (xx + r * math.cos(b), yy + r * math.sin(b))], 7, (0.80, 0.95, 1.0, 0.5))
        lungs(ctx, 540, 820, 1.5, q); k = 0.5 + 0.5 * q; S.arrow(ctx, 380, 250, 520, 430 + 20 * k, 1, 40, (0.65, 0.92, 1.0)); S.arrow(ctx, 700, 250, 560, 430 + 20 * k, 1, 40, (0.65, 0.92, 1.0)); P.shout(ctx, "GASP!", 540, 1320, c.on("gasp", "gasp") * (1 + 0.05 * q), 200, YELLOW)
def s_under(c, t):
    """The reason: same gasp, mouth above or below the line."""
    lake(c, t); h = c.w("under", "under"); k = ease(prog(t, h - 0.2, h + 0.35))
    with c.plane() as ctx:
        for x, dy, mood in ((290, -130, "shocked"), (800, lerp(-130, 190, k), "shocked")):
            D.noodle(ctx, x, 1440 + dy + 8 * math.sin(t * 2.2), s=1.05, t=t, mouth=0.75 + 0.2 * math.sin(t * 14), mood=mood, look=(0, -0.4), pose="up")
    lake(c, t, True)
    with c.plane() as ctx:
        a = c.on("under", "under", 0.35); P.say(ctx, "gasps air", 290, 900, c.on("under", "mouth"), 66, WHITE); P.say(ctx, "gasps water", 780, 1130, a, 66, YELLOW)
def floating(c, t, y=0, mood="happy", talk=True):
    """Noodle on his back: tilted, face up, arms spread."""
    ctx = c.ctx; D.noodle(ctx, 620, 1330 + 10 * math.sin(t * 1.6) + y, s=1.45, t=t, mouth=c.tl.mouth("noodle", t) if talk else 0, mood=mood, look=(0.1, -0.7), pose=((-90, 10), (90, -10)), rot=-0.42 + 0.03 * math.sin(t * 1.6))
def s_float(c, t):
    lake(c, t)
    k = ease(prog(t, c.w("float", "lean") - 0.1, c.w("float", "lean") + 0.7)); ctx = c.ctx
    with c.plane() as ctx:
        D.noodle(ctx, lerp(540, 620, k), lerp(1400, 1330, k) + 10 * math.sin(t * 1.6), s=1.45, t=t, mouth=0, mood="worried" if k < 0.9 else "neutral", look=(0.1, -0.6), pose=((-90, 10), (90, -10)) if t > c.w("float", "arms") else "rest", rot=-0.42 * k + 0.03 * math.sin(t * 1.6))
    lake(c, t, True)
    with c.plane() as ctx:
        for i, (w, s_) in enumerate((("face", "1. face up"), ("lean", "2. lean back"), ("arms", "3. arms out"), ("float", "4. float"))):
            P.say(ctx, s_, 540, 330 + i * 130, c.on("float", w), 82, YELLOW if i == 3 else WHITE)
def s_minute(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.10, 0.44, 0.62)), (1, (0.03, 0.14, 0.32)))); ctx.fill(); k = prog(t, c.t0 + 0.1, c.w("minute", "breath") + 0.6)
    with c.plane() as ctx:
        D.rrect(ctx, 90, 700, 900, 620, 40); D.fill_stroke(ctx, (0.96, 0.99, 1.0), lw=12); P.line(ctx, [(150, 1200), (930, 1200)], 7); P.line(ctx, [(150, 1200), (150, 760)], 7); n = int(420 * k) + 2
        P.line(ctx, [(160 + i * 1.8, 960 - 150 * breath(i / 420)) for i in range(n)], 13, (0.10, 0.50, 0.75)); D.text(ctx, "0 s", 170, 1250, 48, INK); D.text(ctx, "60 s", 900, 1250, 48, INK); D.text(ctx, "breathing", 800, 780, 52, INK)
        P.say(ctx, "ragged", 330, 620, c.on("minute", "shock"), 66, (1, 0.72, 0.55)); P.say(ctx, "calm again", 790, 620, c.on("minute", "breath"), 66, (0.70, 0.96, 0.75)); lungs(ctx, 540, 440, 0.62, breath(k) if k < 1 else 0.55 * math.sin(t * 3))
def s_then(c, t):
    lake(c, t); 
    with c.plane() as ctx:
        P.path(ctx, "M 760 1700 L 700 1230 C 800 1180 1000 1170 1500 1160 L 1500 1700 Z"); P.ink(ctx, lin(0, 1160, 0, 1500, (0, (0.55, 0.80, 0.36)), (0.18, (0.86, 0.72, 0.48)), (1, (0.55, 0.40, 0.25))), 9)
        x = lerp(240, 560, ease(prog(t, c.w("then", "swim") - 0.1, c.t1))); D.noodle(ctx, x, 1330 + 6 * math.sin(t * 3), s=1.15, t=t, mouth=0, mood="neutral", look=(0.8, -0.1), pose=((-60, 30), (100, -100)) if t < c.w("then", "swim") else ((-90, 20 * math.sin(t * 7)), (100, -20 * math.sin(t * 7))), rot=0.0 if t < c.w("then", "swim") else 0.25)
        P.say(ctx, "help!", 330, 850, c.on("then", "call"), 86, YELLOW, -0.05); P.say(ctx, "safe", 900, 1040, c.on("then", "safety"), 70, (0.70, 0.96, 0.75))
    lake(c, t, True)
def s_sunny(c, t):
    lake(c, t)
    with c.plane() as ctx:
        S.glow(ctx, 540, 560, 700, (1, 0.93, 0.6), 0.9); P.oval(ctx, 540, 560, 170, 170, (1, 0.90, 0.40), 12); D.noodle(ctx, 540, 1380, s=1.5, t=t, mouth=c.tl.mouth("noodle", t), mood="worried", look=(0, -0.9), pose="up")
    lake(c, t, True)
def s_spring(c, t):
    lake(c, t); ka, kw = c.on("spring", "air"), c.on("spring", "doesn't")
    lake(c, t, True)
    with c.plane() as ctx:
        for x, y0, val, col, nm, k in ((300, 420, 0.80, (0.98, 0.45, 0.20), "air", ka), (780, 420, 0.36, (0.20, 0.55, 0.95), "water", kw)):
            D.rrect(ctx, x - 58, y0, 116, 760, 58); D.fill_stroke(ctx, WHITE, lw=12); P.oval(ctx, x, y0 + 790, 104, 104, col, 12); h = 690 * lerp(0.36, val, ease(prog(t, c.w("spring", "air"), c.w("spring", "fast")))); D.rrect(ctx, x - 34, y0 + 770 - h, 68, h, 34); ctx.set_source_rgb(*col); ctx.fill(); P.say(ctx, nm, x, 320, 1, 76)
            P.shout(ctx, "75°F" if nm == "air" else "50°F", x, y0 + 960, min(1, k), 110, YELLOW if nm == "air" else (0.70, 0.93, 1))
def s_loop(c, t):
    lake(c, t)
    with c.plane():
        floating(c, t)
    lake(c, t, True)
    with c.plane() as ctx:
        P.say(ctx, "1. float", 330, 700, c.on("loop", "float"), 92, YELLOW); P.say(ctx, "2. swim", 760, 700, c.on("loop", "swim"), 92)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1080), (1.1, 540, 1140))),
    Shot(("stop", -0.1), s_stop, ((1.0, 540, 1000), (1.06, 540, 1030)), "iris"),
    Shot(("gasp", -0.08), s_gasp, ((1.0, 540, 900), (1.1, 540, 880)), "zoom"),
    Shot(("under", -0.08), s_under, ((1.0, 540, 1120), (1.08, 560, 1170)), "up"),
    Shot(("float", -0.08), s_float, ((1.0, 540, 940), (1.0, 540, 940)), "left"),
    Shot(("minute", -0.08), s_minute, ((1.0, 540, 940), (1.04, 540, 940)), "down"),
    Shot(("then", -0.08), s_then, ((1.0, 540, 1090), (1.06, 600, 1110)), "left"),
    Shot(("sunny", -0.06), s_sunny, ((1.0, 540, 1050), (1.05, 540, 1050))),
    Shot(("spring", -0.08), s_spring, ((1.0, 540, 900), (1.0, 540, 900)), "right"),
    Shot(("loop", -0.08), s_loop, ((1.0, 560, 1040), (1.08, 600, 1100)), "iris"),
], cap_y=1640, shakes=[(0.1, 0.8, 14)], beats=[("claim", "swim"), ("gasp", "gasp"), ("gasp", "can't"), ("under", "mouth"), ("under", "under"), ("float", "face"), ("float", "lean"), ("float", "arms"), ("minute", "shock"), ("minute", "minute"), ("minute", "breath"), ("then", "call"), ("then", "swim"), ("spring", "air"), ("spring", "doesn't"), ("loop", "swim")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
