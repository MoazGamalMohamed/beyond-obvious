"""BO-140 (Tue Apr 13 2027): why wheels seem to spin backwards on video (the wagon-wheel effect).

Claim: a video is a row of still pictures. If the wheel turns ALMOST one spoke gap between two pictures, each spoke lands just behind
the place where its neighbour was, and we join the dots the short way: backwards. Exactly one gap = it looks stopped.
Sources: Encyclopaedia Britannica / D. Purves et al., "The wagon wheel illusion in movies and reality", PNAS 93, 3693 (1996);
sampling theorem (temporal aliasing), standard signal-processing textbooks.
Everything on screen is computed from the real angles: 5 spokes = 72 degrees apart; 62 degrees per picture reads as -10.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-140", hook="CAR GOES FORWARD.\nWHEELS GO *BACKWARD.*", hook_out=2.4, hook_y=250, bpm=126, peak="stop", clean_audio=True,
            next_tease="Fell in cold water? Don't swim yet.")
SCRIPT = [
    ("noodle", "Look! My wheels are broken!", {"id": "claim"}),
    ("pip", "Your wheels are fine. Your camera is guessing.", {"id": "fact"}),
    ("pip", "A video is just photos, played fast.", {"id": "photos"}),
    ("pip", "Between two photos, this wheel turns almost one full spoke.", {"id": "turn"}),
    ("pip", "So the next spoke lands just behind the old one.", {"id": "land"}),
    ("noodle", "And I see it slide back!", {"id": "back"}),
    ("pip", "Again and again. Your brain joins the dots the short way.", {"id": "brain"}),
    ("noodle", "What if it turns exactly one spoke?", {"id": "ask"}),
    ("pip", "Then it looks frozen.", {"id": "stop", "gap": 0.35}),
    ("pip", "That's how a helicopter can hang there with its blades standing still.", {"id": "heli"}),
    ("noodle", "So what do I tell the mechanic?", {"id": "loop"}),
]
SFX = [("claim", "whoosh", -0.2), ("fact", "pop"), ("photos", "whoosh", -0.1), ("turn", "whoosh", -0.1), ("land", "pop"), ("back", "ding_hi", 0.1), ("brain", "pop"), ("ask", "pop"), ("stop", "ding", 0.1), ("heli", "whoosh", -0.1), ("loop", "pop")]
GAP = TAU / 5
CO = (0.98, 0.36, 0.20)


def night(c, t, v=1.0, blur=8):
    """Night city sliding past, with streaking lamps and lane dashes."""
    Z.street(c, blur=blur, floor=1330, night=True, tag="nite")
    with c.plane() as ctx:
        for i in range(5):
            x = 1500 - ((t * 1500 * v + i * 420) % 2100); S.glow(ctx, x, 560, 170, (1, 0.80, 0.45), 0.8); P.line(ctx, [(x, 560), (x, 1330)], 14, (0.10, 0.11, 0.24)); P.line(ctx, [(x - 46 * v, 556), (x + 46 * v, 556)], 20, (1, 0.92, 0.70))
        for i in range(6):
            x = 1500 - ((t * 2300 * v + i * 370) % 2220); D.rrect(ctx, x, 1560, 210, 20, 10); ctx.set_source_rgba(1, 0.95, 0.75, 0.85); ctx.fill()

def wheel(ctx, x, y, r, a, mark=False, tire=True, ghost=1.0):
    """Five-spoke wheel at angle a (clockwise positive); mark paints spoke 0 red."""
    if tire:
        P.oval(ctx, x, y, r, r, (0.09, 0.10, 0.16), 0); P.oval(ctx, x, y, r * 0.97, r * 0.97); ctx.set_source_rgb(0.26, 0.28, 0.36); ctx.set_line_width(r * 0.05); ctx.stroke()
        P.oval(ctx, x, y, r * 0.74, r * 0.74, lin(0, y - r, 0, y + r, (0, (0.86, 0.89, 0.95)), (1, (0.50, 0.54, 0.64))), r * 0.035); P.oval(ctx, x, y, r * 0.62, r * 0.62, (0.16, 0.17, 0.26), 0)
    for i in range(5):
        q = a + i * GAP - math.pi / 2; col = (1.0, 0.25, 0.22) if mark and i == 0 else (0.90, 0.92, 0.97); P.line(ctx, [(x + r * 0.14 * math.cos(q), y + r * 0.14 * math.sin(q)), (x + r * 0.60 * math.cos(q), y + r * 0.60 * math.sin(q))], r * 0.15, (*col, ghost), r * 0.03 if ghost > 0.9 else 0)
    P.oval(ctx, x, y, r * 0.17, r * 0.17, (0.75, 0.78, 0.86), r * 0.03)

def car(ctx, x, y, s, a, t, who=True, tl=None):
    """Noodle's orange convertible, driving right; wheel angle a."""
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 21)); ctx.scale(s, s); S.shadow(ctx, 0, 6, 430, 34, 0.55); S.glow(ctx, 520, -150, 330, (1, 0.95, 0.65), 0.6)
    if who:
        ctx.save(); D.noodle(ctx, -60, -150, s=0.92, t=t, mouth=tl.mouth("noodle", t), mood=who, look=(0.2, 0.9), pose=((-90, -60), (70, 20))); ctx.restore()
    P.path(ctx, "M -400 -80 L -404 -210 C -390 -262 -300 -262 -230 -258 L -150 -180 L 90 -180 L 120 -262 L 146 -262 L 150 -196 C 260 -190 400 -180 412 -120 L 408 -70 Z"); P.ink(ctx, lin(0, -270, 0, -60, (0, (1.0, 0.55, 0.30)), (0.5, CO), (1, (0.66, 0.14, 0.14))), 12)
    P.path(ctx, "M 96 -186 L 130 -300 L 150 -300 L 142 -186 Z"); P.ink(ctx, (0.70, 0.90, 1.0), 9); P.oval(ctx, 396, -140, 20, 26, (1, 0.97, 0.75), 8); P.oval(ctx, -398, -180, 12, 24, (1, 0.25, 0.25), 6); P.line(ctx, [(-120, -166), (-120, -88)], 6); P.line(ctx, [(-60, -150), (-20, -150)], 9)
    for q in (-248, 262):
        ctx.arc(q, -78, 108, math.pi, TAU); ctx.close_path(); ctx.set_source_rgb(0.08, 0.08, 0.16); ctx.fill(); wheel(ctx, q, -74, 92, a)
    ctx.restore()

def cam_ui(ctx, t, on=True):
    """Phone-camera frame."""
    for x, y, a, b in ((60, 140, 1, 1), (1020, 140, -1, 1), (60, 1480, 1, -1), (1020, 1480, -1, -1)):
        P.line(ctx, [(x + a * 90, y), (x, y), (x, y + b * 90)], 9, (1, 1, 1, 0.9))
    if (t * 1.4) % 1 < 0.6:
        P.oval(ctx, 110, 190, 17, 17, (1, 0.2, 0.2), 0)
    D.text(ctx, "REC", 180, 190, 44, WHITE)

BK = -math.radians(10) * 9                                    # the backward crawl a viewer sees, rad/s
def s_claim(c, t):
    night(c, t)
    with c.plane() as ctx:
        car(ctx, 520, 1470, 1.12, BK * t, t, "shocked", c.tl)
        if t > 0.9:
            k = c.on("claim", "wheels"); q = -2.2 - 0.9 * math.sin(t * 6); ctx.save(); ctx.translate(520 + 262 * 1.12, 1387); ctx.scale(max(.05, k), max(.05, k)); ctx.new_path(); ctx.arc_negative(0, 0, 150, -0.3, -2.4); ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.stroke_preserve(); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(20); ctx.stroke(); P.path(ctx, "M -152 -62 L -68 -98 L -132 -160 Z"); P.ink(ctx, YELLOW, 8); ctx.restore()
P2 = Actor("pip", [(None, dict(x=300, y=1450, s=1.7, mood="smug", pose="point_r", look=(0.7, -0.2))), (("fact", "camera"), dict(mood="deadpan", pose="shrug"))])
def s_fact(c, t):
    night(c, t, 0.12)
    with c.plane() as ctx:
        P2.draw(c, t); x, y = 780, 1000; ctx.save(); ctx.translate(x, y); ctx.rotate(0.06 * math.sin(t * 3)); D.rrect(ctx, -190, -350, 380, 700, 46); D.fill_stroke(ctx, (0.10, 0.11, 0.20), lw=12); D.rrect(ctx, -166, -310, 332, 620, 24); D.fill_stroke(ctx, (0.25, 0.28, 0.55), lw=4); wheel(ctx, 0, 0, 140, BK * t); ctx.restore()
        P.shout(ctx, "?", 780, 560, c.on("fact", "guessing"), 220, YELLOW, 0.15 * math.sin(t * 6))

STEP = math.radians(62)
def frames(ctx, x0, y, n, step, r, k=lambda i: 1.0, mark=False):
    """Film strip of n pictures of the wheel."""
    D.rrect(ctx, x0 - 30, y - r - 90, n * (2 * r + 60) + 20, 2 * r + 180, 20); D.fill_stroke(ctx, (0.08, 0.08, 0.14), lw=8)
    for i in range(n * 4 + 1):
        for yy in (y - r - 72, y + r + 40):
            D.rrect(ctx, x0 - 8 + i * (2 * r + 60) / 4, yy, 38, 32, 7); ctx.set_source_rgb(0.94, 0.92, 0.85); ctx.fill()
    for i in range(n):
        x = x0 + i * (2 * r + 60); D.rrect(ctx, x, y - r - 24, 2 * r + 34, 2 * r + 48, 10); ctx.set_source(lin(0, y - r, 0, y + r, (0, (0.98, 0.85, 0.60)), (1, (0.95, 0.60, 0.45)))); ctx.fill()
        if k(i) > 0.05:
            wheel(ctx, x + r + 17, y, r * min(1, k(i)), i * step, mark)
def s_photos(c, t):
    ctx = c.ctx; Z.solid(c, (0.35, 0.14, 0.42), (0.12, 0.05, 0.22)); r = 150; sh = (t - c.t0) * 330
    with c.plane() as ctx:
        for j, (y, d) in enumerate(((420, 1), (900, -1), (1380, 1))):
            x0 = -500 + (sh if d < 0 else -sh) % 360 - 360; frames(ctx, x0, y, 6, STEP, r)
def big(c, t, bg=((0.10, 0.36, 0.44), (0.04, 0.14, 0.24))):
    Z.solid(c, *bg)
CX, CY, CR = 540, 870, 430
def s_turn(c, t):
    """One big wheel; the red spoke sweeps 62 of the 72 degrees to the next spoke's old seat."""
    big(c, t); a, b = c.w("turn", "turns"), c.w("turn", "spoke"); k = ease(prog(t, a, b)); q0 = -math.pi / 2
    with c.plane() as ctx:
        wheel(ctx, CX, CY, CR, STEP * k, True)
        if k > 0.02:
            ctx.new_path(); ctx.arc(CX, CY, CR * 1.13, q0, q0 + STEP * k); ctx.set_source_rgb(*INK); ctx.set_line_width(44); ctx.stroke_preserve(); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(26); ctx.stroke()
        P.say(ctx, "photo 1" if t < a else "photo 2" if k >= 0.98 else "turning...", 540, 270, 1, 80, WHITE); q = q0 + GAP; P.line(ctx, [(CX + CR * 0.72 * math.cos(q), CY + CR * 0.72 * math.sin(q)), (CX + CR * 1.2 * math.cos(q), CY + CR * 1.2 * math.sin(q))], 9, WHITE, 5, [4, 24])
        P.say(ctx, "one full spoke", 760, 480, c.on("turn", "full"), 58, YELLOW)
def s_land(c, t):
    """All spokes look the same, so paint is off: ghosts = photo 1, solid = photo 2."""
    big(c, t); 
    with c.plane() as ctx:
        wheel(ctx, CX, CY, CR, STEP); 
        for i in range(5):
            q = i * GAP - math.pi / 2; ctx.save(); P.line(ctx, [(CX + CR * 0.16 * math.cos(q), CY + CR * 0.16 * math.sin(q)), (CX + CR * 0.60 * math.cos(q), CY + CR * 0.60 * math.sin(q))], 14, (1, 0.85, 0.25, 0.95), 4, [2, 26]); ctx.restore()
        P.say(ctx, "photo 2", 540, 270, 1, 80); k = c.on("land", "behind"); q1 = GAP - math.pi / 2
        S.tag(ctx, "old spot", 880, 560, CX + CR * 0.58 * math.cos(q1), CY + CR * 0.58 * math.sin(q1), c.on("land", "old"), size=58, bg=YELLOW); q2 = STEP - math.pi / 2; S.tag(ctx, "new spoke", 860, 430, CX + CR * 0.50 * math.cos(q2), CY + CR * 0.50 * math.sin(q2), c.on("land", "behind"), size=58)
N5 = Actor("noodle", [(None, dict(x=540, y=1500, s=0.95, mood="shocked", pose="up", look=(0, -0.9)))])
def crawl(c, t, rate, mood_actor, txt, k, col=YELLOW):
    big(c, t)
    with c.plane() as ctx:
        n = int((t - c.t0) * rate); wheel(ctx, CX, 720, 370, n * STEP)
        P.say(ctx, txt, 540, 190, k, 76, col); mood_actor.draw(c, t)
def s_back(c, t):
    crawl(c, t, 9, N5, "62° forward looks like 10° back", c.on("back", "back"))
P6 = Actor("pip", [(None, dict(x=540, y=1500, s=1.2, mood="deadpan", pose="up", look=(0, -0.9)))])
def s_brain(c, t):
    crawl(c, t, 9, P6, "the short way", c.on("brain", "short"))
    with c.plane() as ctx:
        k = c.on("brain", "joins")
        if k > 0.05:
            for i in range(5):
                q = i * GAP - math.pi / 2 - ((t * 0.9) % 0.5) ; ctx.new_path(); ctx.arc_negative(CX, 720, 425, q, q - 0.42 * min(1, k)); ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(36); ctx.stroke_preserve(); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(20); ctx.stroke()
N8 = Actor("noodle", [(None, dict(x=300, y=1480, s=1.25, mood="smug", pose="chin", look=(0.7, -0.6)))])
def s_ask(c, t):
    night(c, t, 0.12)
    with c.plane() as ctx:
        N8.draw(c, t); k = ease(prog(t, c.w("ask", "turns"), c.w("ask", "spoke") + 0.2)); wheel(ctx, 770, 860, 260, GAP * k, True); P.say(ctx, "exactly 1 spoke", 700, 480, c.on("ask", "exactly"), 66, YELLOW)
def s_stop(c, t):
    night(c, t)
    with c.plane() as ctx:
        car(ctx, 520, 1470, 1.12, 0.35, t, "happy", c.tl); k = c.on("stop", "frozen"); P.shout(ctx, "FROZEN?!", 540, 470, k, 170, (0.65, 0.92, 1.0), -0.04)
def s_heli(c, t):
    Z.field(c, blur=7, floor=1500, sky=((0.98, 0.45, 0.40), (1.0, 0.85, 0.55)), hills=((0.45, 0.25, 0.42), (0.30, 0.16, 0.34)), ground=((0.34, 0.20, 0.34), (0.16, 0.08, 0.20)), sun=(1200, 760), tag="dusk")
    with c.plane() as ctx:
        x, y = 540 + 60 * math.sin(t * 0.8), 850 + 26 * math.sin(t * 1.7); ctx.save(); ctx.translate(x, y); ctx.rotate(0.04 * math.sin(t)); g = lin(0, -140, 0, 150, (0, (0.30, 0.80, 0.78)), (1, (0.06, 0.42, 0.48)))
        P.path(ctx, "M -160 -50 L -470 -96 L -500 -190 L -440 -190 L -400 -110 L -100 -120 Z"); P.ink(ctx, g, 11); P.path(ctx, "M -190 30 C -210 -140 0 -160 90 -130 C 220 -100 260 20 200 90 C 120 140 -140 140 -190 30 Z"); P.ink(ctx, g, 12)
        P.path(ctx, "M 60 -112 C 170 -90 220 -20 206 30 L 50 30 Z"); P.ink(ctx, (0.80, 0.95, 1.0), 9); P.line(ctx, [(-120, 118), (-140, 190)], 12); P.line(ctx, [(110, 112), (130, 190)], 12); P.line(ctx, [(-220, 192), (230, 192), (262, 168)], 16); P.line(ctx, [(0, -134), (0, -206)], 24)
        for a, b in ((-430, 0.0), (430, 0.0)):
            P.line(ctx, [(0, -210), (a, -222)], 20, (0.20, 0.22, 0.32), 5)
        P.oval(ctx, 0, -210, 34, 18, (0.85, 0.87, 0.92), 8); ctx.restore()
        S.tag(ctx, "spinning fast!", 700, 380, x + 300, y - 216, c.on("heli", "blades"), size=70, bg=YELLOW)
    cam_ui(c.ctx, t)
N10 = Actor("noodle", [(None, dict(x=540, y=1470, s=1.5, mood="worried", pose="shrug", look=(0, 0)))])
def s_loop(c, t):
    night(c, t)
    with c.plane() as ctx:
        car(ctx, 520, 1470, 1.12, BK * (t - c.tl.duration), t, "worried", c.tl)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1080), (1.12, 580, 1150))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1000), (1.06, 560, 1000)), "left"),
    Shot(("photos", -0.08), s_photos, ((1.0, 540, 960), (1.12, 540, 960)), "zoom"),
    Shot(("turn", -0.08), s_turn, ((1.0, 540, 940), (1.0, 540, 940)), "iris"),
    Shot(("land", -0.05), s_land, ((1.0, 540, 940), (1.12, 600, 860))),
    Shot(("back", -0.06), s_back, ((1.0, 540, 960), (1.0, 540, 960))),
    Shot(("brain", -0.06), s_brain, ((1.0, 540, 960), (1.05, 540, 940)), "up"),
    Shot(("ask", -0.06), s_ask, ((1.0, 540, 1000), (1.05, 560, 1000)), "right"),
    Shot(("stop", -0.12), s_stop, ((1.0, 540, 1080), (1.12, 560, 1130)), "left"),
    Shot(("heli", -0.08), s_heli, ((1.0, 540, 960), (1.08, 540, 900)), "up"),
    Shot(("loop", -0.06), s_loop, ((1.12, 580, 1150), (1.0, 540, 1080)), "down"),
], cap_y=1660, shakes=[], beats=[("claim", "wheels"), ("fact", "camera"), ("fact", "guessing"), ("photos", "photos"), ("turn", "turns"), ("turn", "full"), ("land", "behind"), ("land", "old"), ("back", "back"), ("brain", "joins"), ("brain", "short"), ("ask", "exactly"), ("stop", "frozen"), ("heli", "blades"), ("heli", "hang")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
