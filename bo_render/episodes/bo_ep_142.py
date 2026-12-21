"""BO-142 (Thu Apr 15 2027): mint feels cold although it is not.

Claim: menthol switches on TRPM8, the same nerve channel that cold switches on, so the brain gets a "cold" message with no change in
temperature. Menthol also makes the channel respond at warmer temperatures, so a cool breath feels icy. Capsaicin in chili does the
same trick with the heat/pain channel TRPV1.
Sources: McKemy, Neuhausser & Julius, "Identification of a cold receptor reveals a general role for TRP channels in thermosensation",
Nature 416, 52 (2002); Peier et al., Cell 108, 705 (2002); Caterina et al., Nature 389, 816 (1997); Nobel Prize in Medicine 2021.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-142", hook="MINT ISN'T COLD.\nIT *LIES* TO YOU", hook_out=2.2, hook_y=250, bpm=120, peak="mint", clean_audio=True,
            next_tease="Bees don't draw hexagons. So who does?")
SCRIPT = [
    ("noodle", "Haaa! My mouth is an ice cave!", {"id": "claim"}),
    ("pip", "It's gum. It's as warm as you are.", {"id": "fact"}),
    ("noodle", "Then who said cold?!", {"id": "who"}),
    ("pip", "Your nerves have cold alarms. Normally, real cold pulls the handle.", {"id": "alarm"}),
    ("pip", "But menthol, from mint, pulls the very same handle.", {"id": "mint"}),
    ("pip", "So your brain gets the call. Cold!", {"id": "brain"}),
    ("noodle", "And why is water worse?", {"id": "water"}),
    ("pip", "Menthol leaves the alarm on edge. Now even cool water sets it screaming.", {"id": "edge"}),
    ("pip", "Chili pulls the heat alarm. Same prank.", {"id": "chili"}),
    ("noodle", "What if I chew both?", {"id": "both"}),
    ("noodle", "Haaa! Ice cave! On fire!", {"id": "loop", "gap": 0.5}),
]
SFX = [("claim", "whoosh", 0.0), ("fact", "pop"), ("who", "pop"), ("alarm", "whoosh", -0.1), ("mint", "ding_hi", 0.9), ("brain", "ding", 0.2), ("water", "pop"), ("edge", "whoosh", -0.1), ("chili", "whoosh", -0.1), ("both", "pop"), ("loop", "ding_hi", 0.0)]
MINT = (0.38, 0.86, 0.62)


def bath(c, blur=8):
    Z.bathroom(c, blur=blur, floor=1470, tint=(0.66, 0.92, 0.80), tag="mintbath")

def frost(ctx, x, y, t, d=1, k=1.0):
    """Icy breath: snowflakes and mist streaming from a mouth."""
    r = S.rng(17)
    for i in range(26):
        q = (t * 0.7 + r.random()) % 1; a = r.uniform(-0.45, 0.35); L = 70 + 640 * q * k; xx, yy = x + d * L * math.cos(a), y + L * math.sin(a); P.oval(ctx, xx, yy, 24 + 90 * q, 20 + 66 * q, (0.90, 0.98, 1.0, 0.55 * (1 - q) * k), 0)
        if i % 2:
            for b in range(3):
                g = b * math.pi / 3 + t + i; s = 16 + 22 * q; P.line(ctx, [(xx - s * math.cos(g), yy - s * math.sin(g)), (xx + s * math.cos(g), yy + s * math.sin(g))], 9, (0.20, 0.58, 0.98, min(1, 1.6 - 1.6 * q)))
def fire(ctx, x, y, t, d=1):
    r = S.rng(23)
    for i in range(18):
        q = (t * 1.1 + r.random()) % 1; a = r.uniform(-0.4, 0.3); L = 90 + 560 * q; P.oval(ctx, x + d * L * math.cos(a), y + L * math.sin(a) - 80 * q, (20 + 60 * math.sin(math.pi * min(1, q + 0.15))), (20 + 60 * math.sin(math.pi * min(1, q + 0.15))), (1.0, lerp(0.85, 0.25, q), 0.10, 0.85 * (1 - q)), 0)

N1 = Actor("noodle", [(None, dict(x=400, y=1500, s=1.7, mood="shocked", pose="up", look=(0.6, -0.3)))])
def s_claim(c, t):
    bath(c)
    with c.plane() as ctx:
        N1.draw(c, t); frost(ctx, 410, 1300, t, 1, 1)
P2 = Actor("pip", [(None, dict(x=300, y=1500, s=1.5, mood="deadpan", pose="point_r", look=(0.7, -0.3)))])
def gum(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); D.rrect(ctx, -230, -62, 460, 124, 16); D.fill_stroke(ctx, (0.85, 0.96, 0.90), lw=11); D.rrect(ctx, -150, -74, 390, 148, 14); D.fill_stroke(ctx, (0.10, 0.60, 0.42), lw=11); D.text(ctx, "MINT GUM", 45, 0, 60, WHITE); ctx.restore()
def s_fact(c, t):
    bath(c); k = ease(prog(t, c.w("fact", "warm") - 0.4, c.w("fact", "warm") + 0.2))
    with c.plane() as ctx:
        P2.draw(c, t); gum(ctx, 720, 1080, 1.0, -0.12 + 0.03 * math.sin(t * 4)); D.rrect(ctx, 690, 520, 84, 440, 42); D.fill_stroke(ctx, WHITE, lw=11); h = 300 * k + 40; D.rrect(ctx, 710, 940 - h, 44, h, 22); ctx.set_source_rgb(0.95, 0.35, 0.28); ctx.fill(); P.say(ctx, "body warm", 732, 440, c.on("fact", "warm"), 72, YELLOW)
N3 = Actor("noodle", [(None, dict(x=540, y=1500, s=1.8, mood="angry", pose="shrug", look=(0.7, 0))), (("who", "said"), dict(look=(-0.7, 0)))])
def s_who(c, t):
    Z.solid(c, (0.16, 0.66, 0.56), (0.05, 0.32, 0.36), WHITE)
    with c.plane():
        N3.draw(c, t)

# ---- the alarm room: one wall box with a bell and a handle
def station(c, tag="COLD", col=(0.24, 0.56, 0.95), dark=False):
    a, b = ((0.98, 0.72, 0.70), (0.88, 0.42, 0.50)); ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, a), (1, b))); ctx.fill()
    with c.plane() as ctx:
        for i in range(7):                                      # nerve wiring
            y = 160 + i * 250; P.path(ctx, f"M -300 {y} C 100 {y + 90} 300 {y - 110} 620 {y + 30} C 900 {y + 120} 1100 {y - 60} 1500 {y + 20}"); ctx.set_source_rgba(0.75, 0.22, 0.34, 0.28); ctx.set_line_width(22); ctx.stroke()
        ctx.rectangle(-400, 1430, 1900, 900); ctx.set_source(lin(0, 1430, 0, 1900, (0, (0.80, 0.34, 0.44)), (1, (0.42, 0.10, 0.22)))); ctx.fill(); P.line(ctx, [(-400, 1430), (1500, 1430)], 10)
def box(ctx, x, y, s, pull, t, name="COLD", col=(0.24, 0.56, 0.95)):
    """Alarm box: bell on top, handle on the right, pull 0..1; it rings when pulled."""
    j = 7 * math.sin(t * 60) * (pull > 0.85); ctx.save(); ctx.translate(x + j, y); ctx.scale(s, s)
    if pull > 0.85:
        for i in range(3):
            q = (t * 2.4 + i / 3) % 1
            for a0 in (math.pi, 0):
                ctx.new_path(); ctx.arc(0, -330, 190 + 190 * q, a0 - 0.55, a0 + 0.55); ctx.set_line_cap(1); ctx.set_source_rgba(1, 0.95, 0.5, 1 - q); ctx.set_line_width(18); ctx.stroke()
    P.path(ctx, "M -150 -230 C -140 -470 140 -470 150 -230 Z"); P.ink(ctx, lin(-150, 0, 150, 0, (0, (0.90, 0.62, 0.12)), (0.35, (1, 0.92, 0.50)), (1, (0.80, 0.48, 0.08))), 12); D.rrect(ctx, -176, -240, 352, 36, 16); D.fill_stroke(ctx, (0.95, 0.70, 0.18), lw=10)
    D.rrect(ctx, -240, -204, 480, 440, 34); D.fill_stroke(ctx, col, lw=13); D.rrect(ctx, -190, -150, 380, 150, 20); D.fill_stroke(ctx, WHITE, lw=9); D.text(ctx, name, 0, -76, 116, col); D.text(ctx, "ALARM", 0, 100, 96, WHITE)
    ay = lerp(-150, 170, pull); P.line(ctx, [(240, 20), (350, ay)], 34, (0.80, 0.83, 0.90), 9); P.oval(ctx, 358, ay, 46, 46, (0.95, 0.22, 0.25), 10); ctx.restore()
def face(ctx, x, y, s, m=0):
    for sd in (-1, 1):
        P.oval(ctx, x + sd * 34 * s, y, 21 * s, 27 * s, WHITE, 6 * s); P.oval(ctx, x + sd * 34 * s - 6 * s, y + 3 * s, 10 * s, 12 * s, INK, 0)
    ctx.new_path(); ctx.arc(x, y + 34 * s, 22 * s, 0.2, math.pi - 0.2); ctx.set_source_rgb(*INK); ctx.set_line_width(7 * s); ctx.stroke()
def ice(ctx, x, y, s, reach=(120, -40)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); P.line(ctx, [(-110, -100), (-110 - reach[0], -100 + reach[1])], 24, (0.55, 0.85, 1.0), 8); P.line(ctx, [(110, -100), (180, -40)], 24, (0.55, 0.85, 1.0), 8); D.rrect(ctx, -125, -240, 250, 236, 38); D.fill_stroke(ctx, (0.66, 0.90, 1.0), lw=11); P.line(ctx, [(-88, -110), (-88, -196), (-20, -196)], 13, (1, 1, 1, 0.9)); face(ctx, 0, -140, 1.0); ctx.restore()
def leaf(ctx, x, y, s, reach=(120, -40), t=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); P.line(ctx, [(-90, -120), (-110 - reach[0], -100 + reach[1])], 22, MINT, 8); P.line(ctx, [(90, -120), (170, -60)], 22, MINT, 8)
    d = "M 0 0 C -120 -20 -170 -130 -120 -220 C -90 -270 -40 -300 0 -330 C 40 -300 90 -270 120 -220 C 170 -130 120 -20 0 0 Z"; P.path(ctx, d); P.ink(ctx, lin(-140, 0, 140, 0, (0, (0.20, 0.70, 0.45)), (0.5, (0.50, 0.94, 0.68)), (1, (0.16, 0.62, 0.40))), 11); P.line(ctx, [(0, -20), (0, -70)], 7, (0.10, 0.45, 0.30)); face(ctx, 0, -170, 1.0); ctx.restore()
def chili(ctx, x, y, s, reach=(120, -40)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); P.line(ctx, [(-80, -140), (-110 - reach[0], -100 + reach[1])], 22, (0.90, 0.20, 0.15), 8); P.line(ctx, [(90, -140), (170, -70)], 22, (0.90, 0.20, 0.15), 8)
    P.path(ctx, "M -90 -290 C -150 -160 -80 -10 120 20 C 60 -40 110 -160 80 -290 C 40 -330 -50 -330 -90 -290 Z"); P.ink(ctx, lin(-120, 0, 110, 0, (0, (0.78, 0.08, 0.08)), (0.45, (1.0, 0.36, 0.24)), (1, (0.72, 0.06, 0.08))), 11); P.path(ctx, "M -80 -296 C -40 -350 30 -350 70 -296 C 40 -270 -50 -270 -80 -296 Z"); P.ink(ctx, (0.30, 0.70, 0.30), 9); P.line(ctx, [(0, -330), (24, -390)], 16, (0.30, 0.70, 0.30), 7); face(ctx, -6, -190, 1.0); ctx.restore()
def s_alarm(c, t):
    station(c); h = c.w("alarm", "pulls"); k = ease(prog(t, h, h + 0.25)); x = lerp(1300, 880, ease_out(prog(t, c.w("alarm", "real") - 0.3, h - 0.1)))
    with c.plane() as ctx:
        box(ctx, 380, 860, 1.0, k, t); ice(ctx, x, 1470, 1.15, (lerp(10, 20, k), lerp(-390, -270, k)))
        P.say(ctx, "real cold", 820, 560, c.on("alarm", "real"), 72, (0.75, 0.93, 1))
def s_mint(c, t):
    station(c); h = c.w("mint", "pulls"); k = ease(prog(t, h, h + 0.22)); x = lerp(1300, 880, ease_out(prog(t, c.t0, c.w("mint", "menthol") + 0.3)))
    with c.plane() as ctx:
        box(ctx, 380, 860, 1.0, k, t); leaf(ctx, x, 1470, 1.1, (lerp(10, 20, k), lerp(-420, -290, k)))
        P.say(ctx, "menthol", 830, 560, c.on("mint", "menthol"), 76, YELLOW)
def s_brain(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.22, 0.14, 0.46)), (1, (0.08, 0.05, 0.22)))); ctx.fill(); j = 9 * math.sin(t * 55)
    with c.plane() as ctx:
        P.brain(ctx, 540 + j * 0.4, 800, t, 0.6, 1.25)
        for sd in (-1, 1):
            P.eye(ctx, 540 + sd * 120, 820, 70, (0, 0.2), (0.45, 0.30, 0.18), 0.35)
        P.oval(ctx, 540, 985, 46, 58, (0.35, 0.05, 0.14), 11); P.shout(ctx, "COLD!", 540, 350, c.on("brain", "cold") * (1 + 0.03 * math.sin(t * 30)), 220, (0.65, 0.92, 1.0), -0.03); D.rrect(ctx, 800, 900, 90, 260, 40); D.fill_stroke(ctx, (0.95, 0.30, 0.30), lw=11); P.line(ctx, [(850, 1160), (840, 1300), (700, 1420), (760, 1560), (740, 1800)], 14)
N7 = Actor("noodle", [(None, dict(x=360, y=1500, s=1.5, mood="worried", pose="point_r", look=(0.8, -0.1)))])
def glass(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); P.path(ctx, "M -120 -330 L -96 0 L 96 0 L 120 -330 Z"); ctx.set_source_rgba(0.85, 0.96, 1, 0.55); ctx.fill(); P.path(ctx, f"M -114 -250 C -40 {-262 + 8 * math.sin(t * 3)} 40 {-238 - 8 * math.sin(t * 3)} 114 -250 L 96 0 L -96 0 Z"); ctx.set_source(lin(0, -250, 0, 0, (0, (0.50, 0.84, 1.0)), (1, (0.20, 0.60, 0.92)))); ctx.fill(); P.path(ctx, "M -120 -330 L -96 0 L 96 0 L 120 -330"); ctx.set_source_rgb(*INK); ctx.set_line_width(11); ctx.stroke(); ctx.restore()
def s_water(c, t):
    bath(c)
    with c.plane() as ctx:
        N7.draw(c, t); glass(ctx, 790, 1490, 1.3, t)
def s_edge(c, t):
    """The trigger line slides up towards warm: water that was fine now trips it."""
    station(c); a = c.w("edge", "edge"); k = ease(prog(t, c.w("edge", "leaves"), a + 0.25)); w = c.w("edge", "cool"); fire_ = prog(t, w + 0.15, w + 0.35)
    with c.plane() as ctx:
        box(ctx, 300, 760, 0.82, ease(fire_), t); x = 830; D.rrect(ctx, x - 62, 330, 124, 940, 62); D.fill_stroke(ctx, WHITE, lw=12); D.rrect(ctx, x - 40, 352, 80, 896, 40); ctx.set_source(lin(0, 352, 0, 1248, (0, (0.98, 0.45, 0.25)), (0.5, (0.98, 0.88, 0.62)), (1, (0.20, 0.55, 0.98)))); ctx.fill()
        D.text(ctx, "warm", x, 280, 60, WHITE, INK, sw=14); D.text(ctx, "cold", x, 1330, 60, WHITE, INK, sw=14); y = lerp(1060, 700, k); P.line(ctx, [(x - 120, y), (x + 120, y)], 18, (0.95, 0.20, 0.25), 6); P.say(ctx, "alarm line", x - 60, y - 70, 1, 54, YELLOW); q = c.on("edge", "cool"); S.tag(ctx, "cool water", 560, 1010, x, 900, q, size=62, bg=(0.75, 0.93, 1))
def s_chili(c, t):
    station(c); h = c.w("chili", "pulls"); k = ease(prog(t, h, h + 0.22)); x = lerp(1300, 880, ease_out(prog(t, c.t0, h - 0.02)))
    with c.plane() as ctx:
        box(ctx, 380, 860, 1.0, k, t, "HEAT", (0.92, 0.36, 0.14)); chili(ctx, x, 1470, 1.1, (lerp(10, 20, k), lerp(-420, -290, k))); P.say(ctx, "same prank", 800, 560, c.on("chili", "same"), 72, YELLOW)
N10 = Actor("noodle", [(None, dict(x=540, y=1500, s=1.55, mood="smug", pose=((-90, -70), (90, -70)), look=(0, -0.2)))])
def s_both(c, t):
    bath(c)
    with c.plane() as ctx:
        N10.draw(c, t); leaf(ctx, 230, 1250, 0.8); chili(ctx, 850, 1250, 0.8)
def s_loop(c, t):
    bath(c); k = c.w("loop", "on")
    with c.plane() as ctx:
        N1.draw(c, t); frost(ctx, 410, 1300, t, 1, 1)
        if t > k:
            fire(ctx, 410, 1330, t, 1)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1080), (1.1, 540, 1130))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1000), (1.06, 570, 1000)), "left"),
    Shot(("who", -0.06), s_who, ((1.0, 540, 1080), (1.1, 540, 1130))),
    Shot(("alarm", -0.08), s_alarm, ((1.0, 540, 980), (1.03, 540, 980)), "zoom"),
    Shot(("mint", -0.06), s_mint, ((1.03, 540, 980), (1.1, 540, 1000)), "left"),
    Shot(("brain", -0.08), s_brain, ((1.0, 540, 940), (1.1, 540, 920)), "up"),
    Shot(("water", -0.08), s_water, ((1.0, 540, 1080), (1.06, 580, 1110)), "down"),
    Shot(("edge", -0.08), s_edge, ((1.0, 540, 940), (1.0, 540, 940)), "zoom"),
    Shot(("chili", -0.06), s_chili, ((1.0, 540, 980), (1.08, 540, 1000)), "left"),
    Shot(("both", -0.06), s_both, ((1.0, 540, 1080), (1.06, 540, 1110)), "iris"),
    Shot(("loop", -0.1), s_loop, ((1.1, 540, 1130), (1.0, 540, 1080))),
], cap_y=1650, shakes=[(("alarm", "pulls", 0.2), 0.3, 10), (("mint", "pulls", 0.2), 0.3, 12), ("loop", 0.4, 14)],
   beats=[("claim", "ice"), ("fact", "warm"), ("who", "said"), ("alarm", "cold"), ("alarm", "real"), ("alarm", "pulls"), ("mint", "menthol"), ("mint", "pulls"), ("brain", "cold"), ("edge", "leaves"), ("edge", "cool"), ("edge", "screaming"), ("chili", "pulls"), ("chili", "same"), ("both", "both"), ("loop", "on")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
