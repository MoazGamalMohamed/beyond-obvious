"""BO-147 (Tue Apr 20 2027): red eyes in flash photos.

Claim: in the dark the pupils are wide open; the flash goes in, lights up the blood-rich back of the eye, and because the flash sits
right beside the lens the red light comes straight back to the camera. The pre-flash makes the pupils shrink first.
Health line: a white glow that keeps coming back in a child's photos is often harmless, but it can be a sign of eye disease: get it checked.
Sources: American Academy of Ophthalmology, "Diagnosing Children from Photographs"; American Academy of Pediatrics (2025), "White
instead of red reflexes on family smartphone photographs can be worrisome but also normal"; D. Atchison & G. Smith, Optics of the Human Eye.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-147", hook="THIS ISN'T\nTHE *CAMERA'S* FAULT", hook_out=2.3, hook_y=250, bpm=124, peak="fact", clean_audio=True,
            next_tease="You stopped spinning. Why hasn't the room?")
SCRIPT = [
    ("noodle", "I look like a vampire! In every photo!", {"id": "claim", "gap": 0.5}),
    ("pip", "That red is real. It's the inside of your eye.", {"id": "fact"}),
    ("noodle", "The inside?!", {"id": "what"}),
    ("pip", "In a dark room, your pupils open wide, like doors.", {"id": "open"}),
    ("pip", "The flash shoots in, and lights up the back wall. It's full of blood.", {"id": "flash"}),
    ("pip", "And the flash sits right next to the lens. So the red bounces straight back.", {"id": "back"}),
    ("pip", "That's why some cameras blink first. The first flash makes your pupils shrink.", {"id": "shrink"}),
    ("noodle", "So turn on the lights!", {"id": "lights"}),
    ("pip", "Exactly. And if a child's eye keeps glowing white, let a doctor look.", {"id": "white"}),
    ("noodle", "Okay. One more. No red this time. Cheese!", {"id": "loop"}),
]
SFX = [("claim", "ding_hi", -0.35), ("fact", "pop"), ("what", "pop"), ("open", "whoosh", -0.1), ("flash", "whoosh", 0.1), ("back", "whoosh", -0.1), ("shrink", "ding", 0.8), ("lights", "pop"), ("white", "pop"), ("loop", "pop")]
RED = (0.98, 0.12, 0.10)


def party(c, lit=0.0, blur=10):
    Z.room(c, blur=blur, floor=1480, wall=((0.10, 0.08, 0.26), (0.30, 0.12, 0.40)), night=True, tag="party")
    with c.plane(0.7) as ctx:
        for j in range(2):
            pts = [(-200 + i * 60, 300 + j * 150 + 70 * math.sin((i % 8) / 8 * math.pi)) for i in range(26)]; P.line(ctx, pts, 5, (0.05, 0.05, 0.15))
            for i in range(0, 26, 2):
                x, y = pts[i]; col = ((1, 0.80, 0.30), (0.35, 0.85, 0.95), (1, 0.45, 0.60), (0.55, 0.95, 0.55))[(i // 2 + j) % 4]; q = 0.6 + 0.4 * math.sin(c.t * 5 + i); S.glow(ctx, x, y + 18, 80, col, 0.8 * q); P.oval(ctx, x, y + 18, 15, 20, col, 4)
    if lit > 0:
        c.ctx.rectangle(0, 0, W, H); c.ctx.set_source_rgba(1, 0.92, 0.72, 0.40 * lit); c.ctx.fill()
def redeyes(ctx, x, y, s, look=(0, 0), col=RED, k=1.0):
    """Glow on Noodle's pupils (drawn on top of the character)."""
    for sd in (-1, 1):
        px, py = x + (sd * 46 + look[0] * 12) * s, y + (-190 + 5 + look[1] * 12) * s; S.glow(ctx, px, py, 70 * s, col, 0.75 * k); P.oval(ctx, px, py, 20 * s, 20 * s, col, 4); P.oval(ctx, px, py, 11 * s, 11 * s, tuple(min(1, q + 0.25) for q in col), 0)
def frame(ctx, x, y, w, h, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); D.rrect(ctx, -w / 2, -h / 2, w, h + 130, 12); D.fill_stroke(ctx, (0.98, 0.98, 0.96), lw=11); ctx.rectangle(-w / 2 + 40, -h / 2 + 40, w - 80, h - 60); ctx.clip()
def white(c, a):
    if a > 0.01:
        c.ctx.rectangle(0, 0, W, H); c.ctx.set_source_rgba(1, 1, 1, min(1, a)); c.ctx.fill()

def snap(c, t, red=RED, mood="shocked"):
    party(c)
    with c.plane() as ctx:
        frame(ctx, 540, 950, 860, 960, 0.03 * math.sin(t * 1.3)); ctx.rectangle(-500, -600, 1000, 1200); ctx.set_source(lin(0, -480, 0, 480, (0, (0.35, 0.25, 0.55)), (1, (0.75, 0.45, 0.62)))); ctx.fill(); S.glow(ctx, 0, 0, 600, (1, 1, 1), 0.5)
        D.noodle(ctx, 0, 400, s=2.1, t=t, mouth=c.tl.mouth("noodle", t), mood=mood, look=(0, 0), pose="up"); redeyes(ctx, 0, 400 - 6 * c.tl.mouth("noodle", t) * 2.1, 2.1, col=red); ctx.restore()
def s_claim(c, t):
    snap(c, t); white(c, 1 - prog(t, 0.05, 0.40) if t > 0.05 else 0.0)
P2 = Actor("pip", [(None, dict(x=280, y=1530, s=1.35, mood="smug", pose="point_r", look=(0.7, -0.3)))])
def s_fact(c, t):
    party(c, blur=14)
    with c.plane() as ctx:
        P2.draw(c, t); x, y = 650, 830; k = c.on("fact", "red"); P.eye(ctx, x, y, 270, (0, 0), (0.35, 0.62, 0.42), 0.48, 0.0); S.glow(ctx, x, y, 420, RED, 0.7 * min(1, k)); P.oval(ctx, x, y, 143 * max(0.2, min(1, k)), 143 * max(0.2, min(1, k)), RED, 10); P.oval(ctx, x, y, 86 * min(1, k), 86 * min(1, k), (1, 0.42, 0.32), 0)
        S.tag(ctx, "inside of the eye", 560, 460, x, y - 60, c.on("fact", "inside"), size=66, bg=YELLOW)
N3 = Actor("noodle", [(None, dict(x=540, y=1530, s=1.95, mood="shocked", pose=((-40, -60), (40, -60)), look=(0, 0)))])
def s_what(c, t):
    party(c, blur=14)
    with c.plane():
        N3.draw(c, t)
def pupils(ctx, y, r, p):
    for sd in (-1, 1):
        P.eye(ctx, 540 + sd * 255, y, r, (0, 0), (0.35, 0.62, 0.42), p)
def s_open(c, t):
    ctx = c.ctx; k = ease(prog(t, c.w("open", "dark") - 0.1, c.w("open", "wide") + 0.1)); a = lerp(0.95, 0.10, ease(prog(t, c.t0, c.w("open", "dark") + 0.2))); ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, tuple(lerp(p, q, a) for p, q in zip((0.05, 0.04, 0.16), (1.0, 0.90, 0.62)))), (1, tuple(lerp(p, q, a) for p, q in zip((0.16, 0.07, 0.28), (1.0, 0.72, 0.42)))))); ctx.fill()
    with c.plane() as ctx:
        pupils(ctx, 860, 172, lerp(0.20, 0.52, k)); P.say(ctx, "bright" if a > 0.5 else "dark", 540, 430, 1, 92, YELLOW if a > 0.5 else (0.75, 0.80, 1.0)); q = c.on("open", "wide")
        for sd in (-1, 1):
            for dr in (-1, 1):
                x = 540 + sd * 255; S.arrow(ctx, x + dr * 20, 1120, x + dr * 150, 1120, min(1, q), 26, YELLOW)

# ---- one big eye cut in half, the camera on the left
CX, CY, CR = 730, 900, 330
def cut(c, t, pup, extra=None):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.10, 0.08, 0.26)), (1, (0.22, 0.09, 0.32)))); ctx.fill()
    with c.plane() as ctx:
        P.oval(ctx, CX, CY, CR, CR, WHITE, 14); P.oval(ctx, CX, CY, CR - 30, CR - 30, lin(CX - CR, 0, CX + CR, 0, (0, (0.97, 0.90, 0.92)), (0.6, (0.99, 0.80, 0.78)), (1, (0.96, 0.45, 0.42))), 0)
        ctx.new_path(); ctx.arc(CX, CY, CR - 38, -1.15, 1.15); ctx.set_source_rgb(0.80, 0.08, 0.10); ctx.set_line_width(30); ctx.stroke(); r = S.rng(6)
        for i in range(12):
            a = -1.05 + i * 0.19; q = CR - 54; P.line(ctx, [(CX + q * math.cos(a), CY + q * math.sin(a)), (CX + (q - 26) * math.cos(a + 0.06), CY + (q - 26) * math.sin(a + 0.06)), (CX + (q - 40 - 14 * (i % 2)) * math.cos(a - 0.04), CY + (q - 40 - 14 * (i % 2)) * math.sin(a - 0.04))], 6, (0.85, 0.12, 0.14))
        P.path(ctx, f"M {CX - CR + 26} {CY - 170} C {CX - CR - 110} {CY - 90} {CX - CR - 110} {CY + 90} {CX - CR + 26} {CY + 170} Z"); P.ink(ctx, (0.80, 0.94, 1.0, 0.8), 11); h = 165 * pup
        for sd in (-1, 1):
            P.line(ctx, [(CX - CR + 40, CY + sd * 178), (CX - CR + 40, CY + sd * h)], 34, (0.30, 0.62, 0.42), 9)
        P.oval(ctx, CX - CR + 100, CY, 38, 110, (0.86, 0.96, 1.0, 0.85), 8); camera(ctx, 145, CY)
        if extra:
            extra(ctx)
def camera(ctx, x, y):
    D.rrect(ctx, x - 100, y - 150, 170, 330, 28); D.fill_stroke(ctx, (0.20, 0.22, 0.34), lw=11); P.oval(ctx, x + 74, y + 30, 30, 74, (0.45, 0.70, 0.95), 10); D.rrect(ctx, x + 50, y - 128, 44, 74, 10); D.fill_stroke(ctx, (1, 0.96, 0.70), lw=9)
def beam(ctx, p, q, k0, k1, col, w=26):
    """Light pulse on the way from p to q."""
    a, b = (lerp(p[0], q[0], k0), lerp(p[1], q[1], k0)), (lerp(p[0], q[0], k1), lerp(p[1], q[1], k1)); P.line(ctx, [a, b], w + 26, (*col, 0.28)); P.line(ctx, [a, b], w, col)
FL, LN = (225, CY - 92), (250, CY + 30)
def s_flash(c, t):
    a = c.w("flash", "shoots"); b = c.w("flash", "back"); k = ease_out(prog(t, a, b)); hot = prog(t, b, b + 0.3)
    def ex(ctx):
        S.glow(ctx, *FL, 300, (1, 1, 0.8), 1 - prog(t, a + 0.3, a + 1.2) if t > a else 0)
        if k > 0:
            for yy in (-70, 0, 70):
                beam(ctx, FL, (CX + CR - 60, CY + yy), 0, k, (1, 0.93, 0.45), 14)
        S.glow(ctx, CX + CR - 60, CY, 330, RED, 0.9 * hot * (0.85 + 0.15 * math.sin(t * 12))); S.tag(ctx, "pupil", 330, 560, CX - CR + 40, CY - 40, c.on("flash", "in"), size=62); S.tag(ctx, "full of blood", 760, 1370, CX + CR - 50, CY + 100, c.on("flash", "blood"), size=68, bg=YELLOW)
    cut(c, t, 0.66, ex)
def s_back(c, t):
    def ex(ctx):
        S.glow(ctx, CX + CR - 60, CY, 330, RED, 0.9); a = c.w("back", "red"); q = prog(t, a, a + 0.7)
        S.tag(ctx, "flash", 300, 560, FL[0], FL[1] - 30, c.on("back", "flash"), size=62, bg=YELLOW); S.tag(ctx, "lens", 250, 1290, LN[0] - 30, LN[1] + 40, c.on("back", "lens"), size=62)
        for yy in (-60, 0, 60):
            beam(ctx, FL, (CX + CR - 60, CY + yy), 0, 1, (1, 0.93, 0.45), 8)
        if q > 0:
            for yy in (-60, 0, 60):
                beam(ctx, (CX + CR - 60, CY + yy), LN, 0, ease_out(q), RED, 16)
    cut(c, t, 0.66, ex)
def s_shrink(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.06, 0.05, 0.18)), (1, (0.18, 0.08, 0.30)))); ctx.fill(); a = c.w("shrink", "first"); b = c.w("shrink", "shrink"); k = ease(prog(t, b - 0.45, b + 0.35)); f = math.exp(-max(0, t - a) * 4) if t > a else 0
    with c.plane() as ctx:
        pupils(ctx, 880, 172, lerp(0.52, 0.18, k)); D.rrect(ctx, 390, 380, 300, 150, 26); D.fill_stroke(ctx, (0.25, 0.27, 0.40), lw=11); D.rrect(ctx, 420, 405, 240, 100, 16); D.fill_stroke(ctx, tuple(lerp(p, 1, f) for p in (0.60, 0.60, 0.50)), lw=8); S.glow(ctx, 540, 455, 800, (1, 1, 0.85), f); P.say(ctx, "small doors, less red", 540, 1210, c.on("shrink", "shrink"), 76, YELLOW)
    white(c, 0.55 * f)
N8 = Actor("noodle", [(None, dict(x=340, y=1530, s=1.5, mood="happy", pose=((-40, 60), (110, -110)), look=(0.8, -0.8)))])
def s_lights(c, t):
    k = ease(prog(t, c.w("lights", "on"), c.w("lights", "on") + 0.2)); party(c, k)
    with c.plane() as ctx:
        P.line(ctx, [(790, -200), (790, 640)], 12, (0.10, 0.08, 0.20)); S.glow(ctx, 790, 760, 700 * k + 1, (1, 0.90, 0.55), k); P.path(ctx, "M 740 640 L 840 640 L 826 700 C 890 740 880 850 790 856 C 700 850 690 740 754 700 Z"); P.ink(ctx, tuple(lerp(p, q, k) for p, q in zip((0.45, 0.45, 0.55), (1, 0.92, 0.45))), 11); N8.draw(c, t)
P9 = Actor("pip", [(None, dict(x=250, y=1530, s=1.25, mood="neutral", pose="point_r", look=(0.7, -0.4)))])
def s_white(c, t):
    party(c, 0.8)
    with c.plane() as ctx:
        P9.draw(c, t); frame(ctx, 650, 860, 640, 640, 0.03); ctx.rectangle(-400, -400, 800, 900); ctx.set_source(lin(0, -320, 0, 320, (0, (0.55, 0.80, 0.95)), (1, (0.80, 0.92, 0.75)))); ctx.fill(); D.noodle(ctx, 0, 270, s=1.35, t=t, mouth=0, mood="happy", look=(0, 0), color=(0.98, 0.66, 0.50)); k = min(1, c.on("white", "glowing"))
        for sd, col in ((-1, RED), (1, (1, 1, 0.92))):
            if k > 0.05:
                P.oval(ctx, sd * 46 * 1.35, 270 - 187 * 1.35, 38, 38, (0.38, 0.24, 0.16), 5); S.glow(ctx, sd * 46 * 1.35, 270 - 187 * 1.35, 90, col, 0.8 * k); P.oval(ctx, sd * 46 * 1.35, 270 - 187 * 1.35, 25 * k, 25 * k, col, 4)
        ctx.restore(); P.say(ctx, "often harmless, worth a check", 540, 1330, c.on("white", "doctor"), 60, YELLOW)
def s_loop(c, t):
    z = c.w("loop", "cheese") + 0.35
    if t > z:
        snap(c, t, mood="happy"); white(c, 1 - prog(t, z, z + 0.4)); return
    party(c)
    with c.plane() as ctx:
        D.noodle(ctx, 540, 1530, s=1.8, t=t, mouth=c.tl.mouth("noodle", t), mood="happy", look=(0, 0), pose="up")
        for x, y, a, b in ((90, 420, 1, 1), (990, 420, -1, 1), (90, 1560, 1, -1), (990, 1560, -1, -1)):
            P.line(ctx, [(x + a * 100, y), (x, y), (x, y + b * 100)], 10, (1, 1, 1, 0.9))

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1000), (1.08, 540, 960))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1020), (1.12, 600, 940)), "left"),
    Shot(("what", -0.06), s_what, ((1.0, 540, 1080), (1.1, 540, 1120))),
    Shot(("open", -0.08), s_open, ((1.0, 540, 900), (1.08, 540, 880)), "iris"),
    Shot(("flash", -0.08), s_flash, ((1.0, 540, 940), (1.03, 560, 930)), "zoom"),
    Shot(("back", -0.05), s_back, ((1.0, 540, 940), (1.03, 520, 930))),
    Shot(("shrink", -0.08), s_shrink, ((1.0, 540, 880), (1.05, 540, 880)), "up"),
    Shot(("lights", -0.06), s_lights, ((1.0, 540, 1050), (1.05, 560, 1050)), "left"),
    Shot(("white", -0.08), s_white, ((1.0, 540, 1020), (1.06, 580, 1000)), "right"),
    Shot(("loop", -0.08), s_loop, ((1.0, 540, 1050), (1.0, 540, 1000))),
], cap_y=1680, shakes=[], beats=[("claim", "vampire"), ("fact", "red"), ("fact", "inside"), ("open", "dark"), ("open", "wide"), ("flash", "shoots"), ("flash", "back"), ("flash", "blood"), ("back", "lens"), ("back", "red"), ("back", "straight"), ("shrink", "blink"), ("shrink", "first"), ("shrink", "shrink"), ("lights", "on"), ("white", "glowing"), ("white", "doctor"), ("loop", "red"), ("loop", "cheese")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
