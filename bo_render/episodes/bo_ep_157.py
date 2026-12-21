"""BO-157 (Fri Apr 30 2027): you can taste garlic through your feet.

Claim: crushed garlic makes allicin, a small, smelly, slightly oily molecule that slips through skin. Blood carries it to the mouth and
nose, and about an hour later you taste and smell garlic. Medicine patches use the same route. On-screen warning: raw garlic can burn skin.
Sources: Popular Science (read); American Chemical Society, Reactions, "Can you taste garlic with your feet?"; garlic burns: case reports,
e.g. Muniz Junior et al., "Self-medication with garlic", 2020 (contact burns after hours of raw garlic on skin).
Allicin is C6H10OS2, 162 g/mol; most drugs in patches are under 500 g/mol (the "500 Dalton rule", Bos and Meinardi, 2000).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-157", hook="TASTE GARLIC WITH\nYOUR *FEET?*", hook_out=2.4, hook_y=250, bpm=128, peak="blood", clean_audio=True,
            next_tease="A brand new why. Bring your questions!")
SCRIPT = [
    ("noodle", "Why do I taste garlic?!", {"id": "claim"}),
    ("pip", "Check your socks.", {"id": "fact"}),
    ("pip", "Rub cut garlic on your feet, and in about an hour, you can taste it.", {"id": "rub"}),
    ("noodle", "My feet have tongues?!", {"id": "tongue"}),
    ("pip", "Sadly, no. Crushed garlic makes a smelly little molecule called allicin. It's small enough to slip right through your skin.", {"id": "skin"}),
    ("pip", "Then your blood picks it up, and carries it all the way to your mouth and nose.", {"id": "blood"}),
    ("pip", "Some medicine patches work the same way.", {"id": "patch"}),
    ("pip", "But don't try this one. Raw garlic can burn your skin.", {"id": "warn"}),
    ("noodle", "So who put garlic in my socks?!", {"id": "loop"}),
]
SFX = [("claim", "pop"), ("fact", "pop"), ("rub", "whoosh", -0.1), ("tongue", "pop"), ("skin", "whoosh", -0.1), ("blood", "whoosh", 0.2), ("blood", "ding_hi", 3.4), ("patch", "pop"), ("warn", "ding", 0.1), ("loop", "pop")]
SK, SKD = (0.80, 0.56, 0.42), (0.62, 0.38, 0.30)
GAR = (0.62, 0.92, 0.36)


def room(c, blur=9):
    Z.room(c, blur=blur, floor=1440, wall=((0.98, 0.80, 0.42), (0.96, 0.62, 0.36)), tag="sunny")
def garlic(ctx, x, y, s, rot=0.0, cut=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); P.path(ctx, "M -12 -150 C -14 -100 -40 -90 -90 -40 C -140 20 -90 90 0 90 C 90 90 140 20 90 -40 C 40 -90 14 -100 12 -150 Z"); P.ink(ctx, lin(-100, 0, 100, 0, (0, (0.86, 0.80, 0.86)), (0.4, (1, 0.99, 0.96)), (1, (0.84, 0.76, 0.84))), 10)
    if cut:
        P.oval(ctx, 0, 12, 82, 62, (0.99, 0.96, 0.78), 8); P.oval(ctx, 0, 12, 22, 34, (0.80, 0.92, 0.52), 5)
    else:
        for a in (-1, 1):
            P.path(ctx, f"M {a * 8} -110 C {a * 20} -60 {a * 58} -20 {a * 40} 78"); ctx.set_source_rgb(0.72, 0.60, 0.74); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
def mol(ctx, x, y, s, t, i=0, face=True):
    """An allicin molecule as a small green blob with two yellow sulfurs."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.3 * math.sin(t * 3 + i)); ctx.scale(s, s); P.line(ctx, [(-44, 10), (44, -10)], 22, GAR, 7); P.oval(ctx, -44, 10, 30, 30, GAR, 7); P.oval(ctx, 46, -12, 30, 30, GAR, 7); P.oval(ctx, 0, 0, 34, 34, (1, 0.86, 0.25), 7)
    if face:
        for sd in (-1, 1):
            P.oval(ctx, sd * 12, -6, 6, 8, INK, 0)
        P.path(ctx, "M -10 10 C -4 18 4 18 10 10"); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
def foot(ctx, x, y, s, t, wig=0.0, col=SK):
    """Bare sole of a foot, toes up."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for tx, ty, r in ((-120, -330, 74), (-22, -366, 50), (58, -350, 46), (124, -312, 42), (180, -258, 38)):
        P.oval(ctx, tx, ty + wig * 9 * math.sin(t * 9 + tx), r, r * 1.18, col, 13); P.oval(ctx, tx, ty + 6 + wig * 9 * math.sin(t * 9 + tx), r * .6, r * .62, tuple(min(1, k + .12) for k in col), 0)
    P.path(ctx, "M -196 -190 C -200 -290 180 -310 206 -170 C 226 -40 130 60 134 190 C 138 330 -110 340 -120 200 C -126 80 -190 -40 -196 -190 Z"); P.ink(ctx, lin(-200, 0, 200, 0, (0, col), (0.5, tuple(min(1, k + .10) for k in col)), (1, SKD)), 13); P.oval(ctx, 0, -160, 140, 74, tuple(min(1, k + .13) for k in col), 0); P.oval(ctx, 8, 224, 84, 70, tuple(min(1, k + .13) for k in col), 0); ctx.restore()

def fumes(ctx, x, y, t, n=5, k=1.0):
    for i in range(n):
        q = (t * 0.6 + i / n) % 1; ctx.push_group(); mol(ctx, x + (i - n / 2) * 60 + 40 * math.sin(t * 2 + i), y - 260 * q, 0.55 + 0.4 * q, t, i, False); ctx.pop_group_to_source(); ctx.paint_with_alpha(k * math.sin(q * math.pi))
def sock_noodle(c, t, mood, pose, look=(0, 0), x=540, y=1540, s=1.75, tongue=True):
    ctx = c.ctx; S.shadow(ctx, x, y, 160 * s, 24, 0.35); D.noodle(ctx, x, y, s=s, t=t, mouth=c.tl.mouth("noodle", t), mood=mood, look=look, pose=pose)
    for sd in (-1, 1):                                        # striped socks
        ctx.save(); ctx.translate(x + sd * 56 * s, y + 2); D.rrect(ctx, -46 * s, -34 * s, 92 * s, 44 * s, 20 * s); ctx.set_source_rgb(0.92, 0.28, 0.36); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke(); [P.line(ctx, [(q * s, -28 * s), (q * s, 4 * s)], 9 * s, WHITE) for q in (-24, 0, 24)]; ctx.restore()
def s_claim(c, t):
    room(c)
    with c.plane() as ctx:
        fumes(ctx, 560, 1230, t, 6); sock_noodle(c, t, "shocked", "up")
P2 = Actor("pip", [(None, dict(x=250, y=1540, s=1.4, mood="deadpan", pose="point_r", look=(0.7, 0.6)))])
def s_fact(c, t):
    room(c)
    with c.plane() as ctx:
        P2.draw(c, t); k = ease_out_back(prog(t, c.t0, c.t0 + 0.35)); ctx.save(); ctx.translate(720, 1440); ctx.rotate(0.05 * math.sin(t * 5)); s = 1.0; P.path(ctx, "M -110 -560 L 120 -560 L 120 -190 C 120 -120 330 -110 330 0 C 330 70 280 90 220 90 L -20 90 C -90 90 -120 40 -116 -30 Z"); P.ink(ctx, (0.92, 0.28, 0.36), 14); ctx.save(); P.path(ctx, "M -110 -560 L 120 -560 L 120 -190 C 120 -120 330 -110 330 0 C 330 70 280 90 220 90 L -20 90 C -90 90 -120 40 -116 -30 Z"); ctx.clip(); [P.line(ctx, [(-140, y), (150, y)], 38, WHITE) for y in (-440, -330, -220)]; P.oval(ctx, 320, 20, 90, 110, WHITE, 0); ctx.restore(); ctx.restore(); q = c.on("fact", "socks"); garlic(ctx, 725, 840 - 120 * q, 1.35, 0.15 * math.sin(t * 4)) if q > 0.03 else None; fumes(ctx, 725, 700, t, 4, min(1, q))
def s_rub(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.26, 0.74, 0.78)), (1, (0.08, 0.36, 0.50)))); ctx.fill(); h = ease(prog(t, c.w("rub", "about"), c.w("rub", "hour") + 0.4))
    with c.plane() as ctx:
        foot(ctx, 360, 960, 1.25, t, 0.6); a = t * 5; 
        if h < 0.05:
            garlic(ctx, 370 + 105 * math.cos(a), 840 + 90 * math.sin(a), 1.0, 0.3 * math.sin(a), True)
        for i in range(8):
            q = i * TAU / 8; P.oval(ctx, 370 + 120 * math.cos(q), 830 + 95 * math.sin(q), 16, 12, (*GAR, 0.85), 0)
        k = c.on("rub", "about"); r = 170 * min(1.05, k)
        if r > 5:
            P.oval(ctx, 860, 500, r, r, WHITE, 13); [P.line(ctx, [(860 + r * .78 * math.cos(q * TAU / 12), 500 + r * .78 * math.sin(q * TAU / 12)), (860 + r * .9 * math.cos(q * TAU / 12), 500 + r * .9 * math.sin(q * TAU / 12))], 8) for q in range(12)]; m = -math.pi / 2 + TAU * h; hh = -math.pi / 2 + TAU * (3 + h) / 12
            ctx.new_path(); ctx.move_to(860, 500); ctx.arc(860, 500, r * .72, -math.pi / 2, m); ctx.close_path(); ctx.set_source_rgba(1, 0.82, 0.25, 0.7); ctx.fill(); P.line(ctx, [(860, 500), (860 + r * .68 * math.cos(m), 500 + r * .68 * math.sin(m))], 13); P.line(ctx, [(860, 500), (860 + r * .44 * math.cos(hh), 500 + r * .44 * math.sin(hh))], 17)
        P.say(ctx, "about 1 hour", 830, 725, c.on("rub", "hour"), 70, YELLOW); P.shout(ctx, "GARLIC!", 540, 330, c.on("rub", "taste"), 170, GAR, -0.04)
        P.say(ctx, "don't try this", 540, 1510, 1, 58, (1, 0.62, 0.55))
def s_tongue(c, t):
    Z.solid(c, (0.98, 0.50, 0.55), (0.66, 0.16, 0.40), WHITE)
    with c.plane() as ctx:
        foot(ctx, 540, 960, 1.55, t, 1.0)
        for sd in (-1, 1):
            P.eye(ctx, 540 + sd * 110, 760, 66, (0.3 * math.sin(t * 4), 0.1), (0.35, 0.6, 0.3), 0.42)
        P.path(ctx, "M 400 900 C 440 1010 640 1010 680 900 Z"); P.ink(ctx, (0.35, 0.05, 0.14), 13); l = 150 + 30 * math.sin(t * 8); P.path(ctx, f"M 480 940 C 470 {940 + l} 610 {940 + l} 600 940 Z"); P.ink(ctx, (1, 0.45, 0.52), 11)
def s_skin(c, t):
    """Skin in cross-section: molecules slip between the cells into a blood vessel."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, 640, (0, (0.98, 0.94, 0.80)), (1, (0.96, 0.84, 0.62)))); ctx.fill(); sl = c.w("skin", "slip"); g = c.w("skin", "smelly")
    with c.plane() as ctx:
        ctx.rectangle(-200, 640, W + 400, 1500); ctx.set_source(lin(0, 640, 0, 1500, (0, (0.93, 0.70, 0.54)), (1, (0.84, 0.42, 0.40)))); ctx.fill()
        for r in range(5):
            for i in range(-1, 8):
                x = i * 170 + (r % 2) * 85; y = 690 + r * 78; D.rrect(ctx, x, y - 30, 148, 56, 26); ctx.set_source_rgb(*(tuple(lerp((0.99, 0.84, 0.70)[k], (0.94, 0.62, 0.52)[k], r / 4) for k in range(3)))); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.75); ctx.set_line_width(6); ctx.stroke()
        ctx.rectangle(-200, 1230, W + 400, 210); ctx.set_source(lin(0, 1230, 0, 1440, (0, (0.80, 0.10, 0.20)), (0.5, (0.95, 0.26, 0.32)), (1, (0.70, 0.06, 0.16)))); ctx.fill(); ctx.rectangle(-200, 1226, W + 400, 10); ctx.rectangle(-200, 1436, W + 400, 10); ctx.set_source_rgb(*INK); ctx.fill()
        for i in range(9):
            x = (i * 150 + t * 190) % 1300 - 110; P.oval(ctx, x, 1335 + 42 * math.sin(i * 2.1), 46, 28, (1, 0.45, 0.45), 7, 0.2)
        garlic(ctx, 540, 380 + 26 * abs(math.sin(t * 9)) * (t < g), 1.9, 0, True); P.shout(ctx, "crushed", 540, 400, c.on("skin", "crushed") * (t < g), 110, WHITE)
        for i in range(6):                                    # paths through the gaps between cells
            q = prog(t, g + i * 0.12, g + i * 0.12 + 0.4); u = clamp((t - sl + 0.2 - i * 0.16) / 1.5, 0, 1); x0 = 160 + i * 152; y0 = 590; xs = [x0, x0 + 8, x0 - 40, x0 + 45, x0 - 40, x0 + 30, x0]; v = u * 5.999; j = int(v); f = ease(v - j); x = lerp(xs[j], xs[min(6, j + 1)], f); y = lerp(y0, 1335, u)
            if u >= 1:
                x += 190 * (t - (sl - 0.2 + i * 0.16 + 1.5))
            if q > 0:
                mol(ctx, lerp(540, x, ease_out(q)), lerp(420, y, ease_out(q)), 0.62 * min(1, q + .2), t, i)
        P.say(ctx, "allicin", 880, 260, c.on("skin", "allicin"), 100, GAR); P.say(ctx, "skin", 930, 560, c.on("skin", "skin"), 66, WHITE); P.say(ctx, "blood", 930, 1530, c.on("skin", "skin", 0.1), 66, (1, 0.66, 0.64))
ROUTE = [(330, 1440), (420, 1450), (452, 1290), (468, 1080), (500, 900), (520, 740), (560, 620), (548, 500), (540, 392)]
def rt(k):
    n = len(ROUTE) - 1; q = clamp(k, 0, 0.9999) * n; i = int(q); f = q - i; g = lambda j: ROUTE[max(0, min(n, j))]; p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
    return tuple(0.5 * (2 * p1[m] + (p2[m] - p0[m]) * f + (2 * p0[m] - 5 * p1[m] + 4 * p2[m] - p3[m]) * f * f + (3 * p1[m] - p0[m] - 3 * p2[m] + p3[m]) * f ** 3) for m in (0, 1))
def body(ctx, x=0):
    """Simple standing figure, seen from the front."""
    col = lin(300, 0, 800, 0, (0, (0.32, 0.38, 0.74)), (1, (0.20, 0.24, 0.54)))
    P.line(ctx, [(452, 600), (330, 800), (300, 1010)], 74, (0.30, 0.36, 0.70), 11); P.line(ctx, [(628, 600), (750, 800), (780, 1010)], 74, (0.30, 0.36, 0.70), 11)
    P.line(ctx, [(478, 960), (455, 1420), (330, 1448)], 92, (0.30, 0.36, 0.70), 11); P.line(ctx, [(602, 960), (625, 1420), (750, 1448)], 92, (0.30, 0.36, 0.70), 11)
    P.path(ctx, "M 420 560 C 450 520 630 520 660 560 C 650 700 640 800 650 980 C 640 1040 440 1040 430 980 C 440 800 430 700 420 560 Z"); P.ink(ctx, col, 11); ctx.rectangle(505, 470, 70, 80); ctx.set_source_rgb(0.30, 0.36, 0.70); ctx.fill(); P.oval(ctx, 540, 350, 135, 155, (0.36, 0.42, 0.78), 11)
def s_blood(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.10, 0.07, 0.26)), (1, (0.24, 0.05, 0.22)))); ctx.fill(); a, b = c.w("blood", "picks") - 0.1, c.w("blood", "mouth"); k = ease(prog(t, a, b)); m = prog(t, b - 0.05, b + 0.25)
    with c.plane() as ctx:
        body(ctx); pts = [rt(i / 70) for i in range(71)]; P.line(ctx, pts, 26, (0.92, 0.20, 0.28), 7)
        he = 1 + 0.12 * abs(math.sin(t * 6)); ctx.save(); ctx.translate(565, 660); ctx.scale(he, he); P.path(ctx, "M 0 50 C -70 0 -56 -56 -18 -48 C -4 -46 0 -34 0 -28 C 0 -34 6 -46 20 -48 C 58 -56 70 0 0 50 Z"); P.ink(ctx, (0.98, 0.30, 0.36), 9); ctx.restore()
        for sd in (-1, 1):
            P.eye(ctx, 540 + sd * 52, 310, 32, (0, 0.7 * (1 - m)), (0.4, 0.3, 0.2), 0.45)
        P.oval(ctx, 540, 408, 40 + 16 * m, 14 + 22 * m, (0.30, 0.04, 0.12), 8)
        for i in range(5):
            u = clamp(k * 1.25 - i * 0.06, 0, 1); x, y = rt(u); mol(ctx, x, y, 0.62 if u < 1 else 0.62 * (1 - m * .0), t, i) if u < 1 else None
        if m > 0:
            S.glow(ctx, 540, 400, 300 * m, GAR, 0.7); fumes(ctx, 560, 400, t, 5, m)
        P.oval(ctx, 330, 1440, 60, 40, (*GAR, 0.9), 8) if t < a + 1.2 else None; S.tag(ctx, "feet", 180, 1270, 320, 1420, c.on("blood", "blood"), size=72, bg=GAR); S.tag(ctx, "mouth and nose", 790, 560, 560, 400, c.on("blood", "mouth"), size=64, bg=YELLOW)
def s_patch(c, t):
    Z.bathroom(c, floor=1560, tint=(0.80, 0.86, 0.98), tag="clinic"); k = ease_out(prog(t, c.t0 + 0.05, c.t0 + 0.5))
    with c.plane() as ctx:
        ctx.save(); ctx.translate(540, 1000); ctx.rotate(-0.35); D.rrect(ctx, -900, -190, 1800, 380, 170); ctx.set_source(lin(0, -190, 0, 190, (0, (0.92, 0.70, 0.54)), (1, SK))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke(); s = lerp(1.6, 1, k); ctx.scale(s, s); D.rrect(ctx, -150, -120, 300, 240, 60); ctx.set_source_rgba(0.99, 0.93, 0.82, k); ctx.fill_preserve(); ctx.set_source_rgba(*INK, k); ctx.set_line_width(12); ctx.stroke(); D.rrect(ctx, -90, -66, 180, 132, 34); ctx.set_source_rgba(0.55, 0.80, 0.98, k); ctx.fill_preserve(); ctx.set_source_rgba(*INK, k); ctx.set_line_width(8); ctx.stroke(); ctx.restore()
        q = c.on("patch", "patches")
        for sd in (-1, 1):
            S.arrow(ctx, 540 + sd * 190, 1000 - sd * 69, 540 + sd * 350, 1000 - sd * 127, min(1, q), 34, (0.20, 0.55, 0.95))
        P.say(ctx, "medicine patch", 540, 560, c.on("patch", "medicine"), 84, (0.75, 0.90, 1)); P.say(ctx, "through the skin, into the blood", 540, 1430, c.on("patch", "same"), 56, WHITE)
P8 = Actor("pip", [(None, dict(x=280, y=1540, s=1.4, mood="deadpan", pose="point_r", look=(0.7, -0.4)))])
def s_warn(c, t):
    Z.solid(c, (0.96, 0.44, 0.22), (0.62, 0.12, 0.16)); k = c.on("warn", "don't")
    with c.plane() as ctx:
        x, y = 600, 830; P.oval(ctx, x, y, 290 * min(1, max(.05, k)), 290 * min(1, max(.05, k)), WHITE, 16); garlic(ctx, x, y + 40, 2.0, 0.08 * math.sin(t * 5))
        if k > 0.3:
            ctx.new_path(); ctx.arc(x, y, 275, 0, TAU); ctx.set_source_rgb(0.92, 0.14, 0.18); ctx.set_line_width(44); ctx.stroke(); P.line(ctx, [(x - 190, y - 190), (x + 190, y + 190)], 44, (0.92, 0.14, 0.18))
        P.shout(ctx, "DON'T TRY IT", 540, 350, k, 150, WHITE, -0.02); P.say(ctx, "raw garlic burns skin", 620, 1240, c.on("warn", "burn"), 76, YELLOW); P8.draw(c, t)
def s_loop(c, t):
    room(c)
    with c.plane() as ctx:
        fumes(ctx, 560, 1230, t, 6); sock_noodle(c, t, "angry", "hips", (0, 0.6)); garlic(ctx, 860, 1500, 0.9, 0.1); 

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1000), (1.12, 540, 1120))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1000), (1.05, 580, 1000)), "down"),
    Shot(("rub", -0.08), s_rub, ((1.0, 540, 940), (1.05, 540, 940)), "right"),
    Shot(("tongue", -0.08), s_tongue, ((1.0, 540, 940), (1.08, 540, 920)), "zoom"),
    Shot(("skin", -0.08), s_skin, ((1.0, 540, 940), (1.03, 540, 980)), "iris"),
    Shot(("blood", -0.08), s_blood, ((1.0, 540, 940), (1.04, 540, 900)), "up"),
    Shot(("patch", -0.08), s_patch, ((1.0, 540, 960), (1.04, 540, 980)), "left"),
    Shot(("warn", -0.08), s_warn, ((1.0, 540, 940), (1.04, 540, 920)), "zoom"),
    Shot(("loop", -0.08), s_loop, ((1.12, 540, 1120), (1.0, 540, 1000)), "up"),
], cap_y=1700, shakes=[(("warn", "don't"), 0.35, 14)], beats=[("claim", "garlic"), ("fact", "socks"), ("rub", "about"), ("rub", "hour"), ("rub", "taste"), ("skin", "crushed"), ("skin", "smelly"), ("skin", "allicin"), ("skin", "small"), ("skin", "slip"), ("skin", "skin"), ("blood", "blood"), ("blood", "picks"), ("blood", "carries"), ("blood", "mouth"), ("patch", "medicine"), ("patch", "patches"), ("patch", "same"), ("warn", "don't"), ("warn", "burn"), ("loop", "socks")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
