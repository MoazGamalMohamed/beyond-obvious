"""BO-152 (Sun Apr 25 2027): hydroplaning, and the NASA rule for how fast is too fast.

Claim: a rolling tire has to push the water out of its way. Above a certain speed the water cannot leave in time, its pressure holds the
tire up, and brakes and steering stop working because no rubber touches the road.
Equation: v_p = 9 sqrt(p) in knots with p in lb/in^2 = 10.35 sqrt(p) in mph; p = 32 gives 58.6 mph (computed below).
Sources: W. B. Horne and R. C. Dreher, "Phenomena of pneumatic tire hydroplaning", NASA TN D-2056 (1963). It was measured mostly on aircraft
tires with water deeper than the tread, so the screen calls it a rough guide for cars. Advice: AAA and state driver manuals.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

KNOT = 1.15078; COEF = 9 * KNOT; PSI = 32; MPH = COEF * math.sqrt(PSI); assert abs(COEF - 10.35) < 0.01 and round(MPH) == 59
META = dict(id="BO-152", hook="BRAKES ON.\nSTILL *SLIDING!*", hook_out=2.4, hook_y=250, bpm=132, peak="mph", clean_audio=True,
            next_tease="Why does your ice scream at you?")
SCRIPT = [
    ("noodle", "Brakes! Brakes! Why won't it stop?!", {"id": "claim"}),
    ("pip", "The brakes are fine. Your tires aren't touching the road.", {"id": "fact"}),
    ("pip", "Go slow, and the tire squeezes the water out of its way.", {"id": "slow"}),
    ("pip", "Go fast, and the water can't leave in time. It piles up in front.", {"id": "fast"}),
    ("pip", "Then it slips underneath, and lifts the rubber right off the road.", {"id": "lift"}),
    ("noodle", "So I'm water skiing?!", {"id": "ski"}),
    ("pip", "Pretty much. And NASA worked out how fast is too fast.", {"id": "nasa"}),
    ("pip", "Take the tire pressure. Square root. Times about ten.", {"id": "rule"}),
    ("pip", "For a normal car tire, that's about fifty-nine miles an hour. Worn or soft tires float even sooner.", {"id": "mph"}),
    ("pip", "If it happens: off the gas, steer straight, and don't slam the brakes.", {"id": "do"}),
    ("noodle", "Brakes. Not helping. Got it.", {"id": "loop"}),
]
SFX = [("claim", "whoosh", -0.2), ("fact", "pop"), ("slow", "whoosh", -0.1), ("fast", "whoosh", -0.1), ("lift", "riser", -0.2), ("ski", "whoosh", -0.1), ("nasa", "pop"), ("rule", "whoosh", -0.1), ("mph", "ding_hi", 0.3), ("do", "pop"), ("loop", "whoosh", -0.1)]
SKY = ((0.20, 0.27, 0.42), (0.52, 0.62, 0.74)); WAT = (0.36, 0.72, 0.95); CAR = (0.98, 0.42, 0.24)


def rain(ctx, t, n=70, v=1700, slant=-0.35, a=0.45):
    r = S.rng(21); ctx.set_line_width(5); ctx.set_line_cap(1); ctx.set_source_rgba(0.85, 0.94, 1, a)
    for _ in range(n):
        x, y, s = r.uniform(-100, W + 700), r.uniform(0, H), r.uniform(0.7, 1.3); yy = (y + t * v * s) % (H + 200) - 100; xx = x + slant * yy; ctx.move_to(xx, yy); ctx.line_to(xx + slant * 60 * s, yy + 60 * s); ctx.stroke()
def road_ahead(ctx, t, v, y0, sway=0.0):
    """View through the windscreen: wet road under a storm sky."""
    ctx.rectangle(-200, -200, W + 400, y0 + 200); ctx.set_source(lin(0, 0, 0, y0, (0, SKY[0]), (1, SKY[1]))); ctx.fill()
    for i in range(7):
        P.oval(ctx, -60 + i * 200, 150 + 40 * math.sin(i * 2.3), 190, 90, (0.28, 0.34, 0.48), 0)
    P.path(ctx, f"M -200 {y0 + 6} L -200 {y0 - 60} C 100 {y0 - 130} 260 {y0 - 40} 420 {y0 - 70} C 620 {y0 - 110} 900 {y0 - 40} 1300 {y0 - 90} L 1300 {y0 + 6} Z"); ctx.set_source_rgb(0.20, 0.34, 0.36); ctx.fill()
    ctx.rectangle(-200, y0, W + 400, H); ctx.set_source_rgb(0.22, 0.38, 0.33); ctx.fill(); cx = 540 + sway
    P.path(ctx, f"M {cx - 14} {y0} L {cx + 14} {y0} L {cx * .6 + 216 + 1500} {H + 300} L {cx * .6 + 216 - 1500} {H + 300} Z"); ctx.set_source(lin(0, y0, 0, y0 + 700, (0, (0.62, 0.72, 0.80)), (0.35, (0.36, 0.42, 0.52)), (1, (0.22, 0.26, 0.36)))); ctx.fill()
    for i in range(9):
        z = i - (t * v) % 1 + 0.75
        if z > 0.3:
            a, b = y0 + 520 / z, y0 + 520 / (z + 0.45); k = lambda y: lerp(cx, cx * .6 + 216, (y - y0) / 900); P.path(ctx, f"M {k(a) - (a - y0) * .04} {a} L {k(a) + (a - y0) * .04} {a} L {k(b) + (b - y0) * .04} {b} L {k(b) - (b - y0) * .04} {b} Z"); ctx.set_source_rgb(1, 0.86, 0.40); ctx.fill()

def cabin(c, t, wh, v=3.0, sway=0.0, pip=None, mood="shocked", wide=1.0, rain_on=True):
    """Inside the car, seen from the dashboard side: windscreen behind the drivers."""
    with c.plane(0.7) as ctx:
        road_ahead(ctx, t, v, 720, sway); rain(ctx, t) if rain_on else None
    with c.plane() as ctx:
        ctx.new_path(); ctx.rectangle(-300, -300, W + 600, H + 600); D.rrect(ctx, 50, 190, 980, 900, 130); ctx.set_fill_rule(1); ctx.set_source(lin(0, 0, 0, H, (0, (0.24, 0.22, 0.34)), (1, (0.12, 0.11, 0.20)))); ctx.fill(); ctx.set_fill_rule(0); D.rrect(ctx, 50, 190, 980, 900, 130); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
        q = 0.75 * math.sin(t * 7)                            # wipers
        for x in (330, 760):
            P.line(ctx, [(x, 1080), (x + 430 * math.sin(q), 1080 - 430 * math.cos(q))], 16, (0.10, 0.10, 0.16)); 
        x = 400 if pip else 540
        for px in ([x, 800] if pip else [x]):
            D.rrect(ctx, px - 190, 1010, 380, 700, 90); D.fill_stroke(ctx, (0.62, 0.24, 0.26), lw=12)
        shake = 7 * math.sin(t * 41); D.noodle(ctx, x + shake, 1515, s=1.45, t=t, mouth=c.tl.mouth("noodle", t), mood=mood, look=(0.0, 0.5), pose=((-80, 10), (80, 10)))
        if pip:
            pip.draw(c, t)
        ctx.rectangle(-300, 1520, W + 600, 800); ctx.set_source(lin(0, 1520, 0, H, (0, (0.30, 0.28, 0.42)), (1, (0.14, 0.13, 0.22)))); ctx.fill(); ctx.rectangle(-300, 1520, W + 600, 12); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.save(); ctx.translate(x, 1575); ctx.rotate(wh); P.oval(ctx, 0, 0, 185, 160, None); ctx.set_source_rgb(*INK); ctx.set_line_width(58); ctx.stroke_preserve(); ctx.set_source_rgb(0.22, 0.24, 0.34); ctx.set_line_width(38); ctx.stroke(); P.line(ctx, [(-165, 0), (165, 0)], 34, (0.22, 0.24, 0.34), 9); P.line(ctx, [(0, 0), (0, 145)], 34, (0.22, 0.24, 0.34), 9); P.oval(ctx, 0, 0, 52, 46, CAR, 9); ctx.restore()

def s_claim(c, t):
    cabin(c, t, 0.9 * math.sin(t * 5), 3.4, 160 * math.sin(t * 2.6))
P2 = Actor("pip", [(None, dict(x=800, y=1570, s=1.35, mood="deadpan", pose="rest", look=(-0.7, 0)))])
def s_fact(c, t):
    cabin(c, t, 0.4 * math.sin(t * 4), 3.4, 130 * math.sin(t * 2.6), P2, "worried")
    with c.plane() as ctx:
        P.say(ctx, "brakes: fine", 540, 330, c.on("fact", "fine"), 80, (0.62, 0.95, 0.70)); P.say(ctx, "grip: zero", 540, 460, c.on("fact", "touching"), 80, (1, 0.62, 0.55))

GY = 1370; WX, R = 560, 430                                  # road level, wheel centre and radius
def tire_view(c, t, speed, lift=0.0, pile=0.0, squeeze=0.0):
    """Side view of one tire on wet road, car moving right. lift = px of water under it, pile = height of the wedge in front."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, GY, (0, SKY[0]), (1, (0.70, 0.79, 0.88)))); ctx.fill()
    with c.plane(0.7) as ctx:
        rain(ctx, t, 55, 1700, -0.35 - 0.25 * min(1, speed / 2), 0.5)
    with c.plane() as ctx:
        ctx.rectangle(-200, GY, W + 400, 900); ctx.set_source(lin(0, GY, 0, GY + 420, (0, (0.36, 0.37, 0.44)), (1, (0.17, 0.18, 0.24)))); ctx.fill(); r = S.rng(4)
        for i in range(46):                                   # stones in the road slide by
            x = (r.uniform(0, 1400) - t * speed * 420) % 1400 - 160; P.oval(ctx, x, GY + r.uniform(26, 330), r.uniform(8, 20), r.uniform(6, 13), (0.52, 0.53, 0.60), 0)
        y = GY - R - lift; a = t * speed * (0.9 if lift < 8 else 0.25)
        P.path(ctx, f"M {WX - 600} {y - 230} L {WX - 560} {y - 420} C {WX - 300} {y - 600} {WX + 300} {y - 600} {WX + 560} {y - 420} L {WX + 620} {y - 230} C {WX + 500} {y - 260} {WX + 480} {y - 500} {WX} {y - 500} C {WX - 480} {y - 500} {WX - 470} {y - 260} {WX - 600} {y - 230} Z"); P.ink(ctx, lin(0, y - 600, 0, y - 230, (0, (1, 0.60, 0.36)), (1, (0.70, 0.18, 0.14))), 14)
        P.oval(ctx, WX, y, R, R, (0.13, 0.14, 0.19), 0)
        for i in range(30):                                   # tread blocks with grooves
            q = a + i * TAU / 30; ctx.save(); ctx.translate(WX + (R - 14) * math.cos(q), y + (R - 14) * math.sin(q)); ctx.rotate(q + math.pi / 2); D.rrect(ctx, -34, -22, 68, 40, 8); ctx.set_source_rgb(0.24, 0.26, 0.33); ctx.fill(); ctx.restore()
        P.oval(ctx, WX, y, R * 0.60, R * 0.60, lin(0, y - R, 0, y + R, (0, (0.88, 0.90, 0.95)), (1, (0.52, 0.56, 0.66))), 13); P.oval(ctx, WX, y, R * 0.50, R * 0.50, (0.22, 0.23, 0.32), 0)
        for i in range(5):
            q = a + i * TAU / 5; P.line(ctx, [(WX, y), (WX + R * 0.50 * math.cos(q), y + R * 0.50 * math.sin(q))], 54, (0.80, 0.83, 0.90), 9)
        P.oval(ctx, WX, y, 56, 56, (0.92, 0.93, 0.97), 11)
        h = 46; front = WX + 150; ph = pile * 190; ctx.new_path(); ctx.move_to(-200, GY)   # the water: film, wedge, gap under the tire
        back = WX - 170; hb = h * 0.35 if lift < 6 else lift + 36; ctx.line_to(-200, GY - hb); ctx.line_to(back, GY - hb - (4 * math.sin(t * 9)))
        cy = lambda x: GY - R - lift + math.sqrt(max(0, R * R - (x - WX) ** 2))
        for i in range(21):
            x = lerp(back, front, i / 20); ctx.line_to(x, min(GY, max(cy(x) - 2, GY - h - ph) if lift > 1 else max(cy(x) - 2, GY - (hb if x < WX else h + ph))))
        ctx.curve_to(front + 60, GY - h - ph * 1.25, front + 170, GY - h - ph * 0.9, front + 300, GY - h)
        for i in range(8):
            x = front + 300 + i * 60; ctx.line_to(x, GY - h + 5 * math.sin(x * 0.03 + t * 8) * min(1, i / 2))
        ctx.line_to(W + 200, GY); ctx.close_path(); ctx.set_source_rgba(*WAT, 0.86); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(7); ctx.stroke(); ctx.rectangle(-200, GY, W + 400, 12); ctx.set_source_rgb(*INK); ctx.fill()
        if squeeze > 0:                                       # water thrown back and out by the tread
            for i in range(18):
                k = (t * 1.7 + i / 18) % 1; an = 2.55 + 0.5 * ((i * 7) % 5) / 5; S.droplet(ctx, WX - 150 + 560 * k * math.cos(an), GY - 40 - 560 * k * math.sin(an) + 560 * k * k, 20 * (1 - 0.4 * k), 1.1, squeeze * (1 - k))
def s_slow(c, t):
    tire_view(c, t, 0.9, 0, 0.12, 1)
    with c.plane() as ctx:
        P.say(ctx, "slow", 180, 330, 1, 84, (0.62, 0.95, 0.70)); S.tag(ctx, "rubber on road", 700, GY + 190, WX, GY - 4, c.on("slow", "way"), size=66, bg=(0.62, 0.95, 0.70)); S.tag(ctx, "water leaves", 260, 1010, WX - 250, GY - 120, c.on("slow", "squeezes"), size=60, bg=(0.75, 0.93, 1))
def s_fast(c, t):
    k = ease(prog(t, c.w("fast", "can't"), c.w("fast", "piles") + 0.4)); tire_view(c, t, 3.0, 0, 0.12 + 0.88 * k, 0.6)
    with c.plane() as ctx:
        P.say(ctx, "fast", 180, 330, 1, 84, (1, 0.70, 0.45)); S.tag(ctx, "pile-up", 890, 930, 800, GY - 150, c.on("fast", "piles"), size=76, bg=YELLOW)
def s_lift(c, t):
    k = ease_out(prog(t, c.w("lift", "slips"), c.w("lift", "lifts") + 0.4)); q = c.w("lift", "off"); tire_view(c, t, 3.0, 62 * k + 5 * math.sin(t * 12) * k, 1.0 - 0.25 * k, 0.6 * (1 - k))
    with c.plane() as ctx:
        for i, x in enumerate((-110, 0, 110)):
            if k > 0.2:
                S.arrow(ctx, WX + x, GY + 170, WX + x, GY - 26, min(1, k * 1.2), 26, YELLOW)
        P.say(ctx, "no contact", 540, GY + 220, c.on("lift", "off"), 88, (1, 0.62, 0.55))
def s_ski(c, t):
    Z.field(c, blur=8, floor=1240, sky=((0.12, 0.60, 0.90), (0.80, 0.96, 1.0)), hills=((0.35, 0.72, 0.62), (0.22, 0.58, 0.50)), ground=((0.20, 0.68, 0.88), (0.04, 0.32, 0.58)), sun=(1250, 380), tag="lake")
    with c.plane() as ctx:
        y = 1450 + 22 * math.sin(t * 6); rot = 0.05 * math.sin(t * 5)
        for i in range(24):
            k = (t * 2 + i / 24) % 1; S.droplet(ctx, 250 - 420 * k, y + 60 - 420 * k * (0.4 + 0.6 * ((i * 5) % 7) / 7) + 330 * k * k, 24 * (1 - 0.4 * k), 1, 1 - k)
        P.line(ctx, [(1250, 1120), (840, y - 120)], 9, (0.95, 0.93, 0.85), 4); ctx.save(); ctx.translate(540, y); ctx.rotate(rot); D.noodle(ctx, 10, -230, s=1.0, t=t, mouth=c.tl.mouth("noodle", t), mood="shocked", look=(0, 0.2), pose="up"); P.car(ctx, 0, 0, 2.35, CAR, t * 0.5)
        for q in (-215, 235):
            P.path(ctx, f"M {q - 210} 34 L {q + 190} 34 C {q + 250} 34 {q + 260} 0 {q + 250} -30 C {q + 230} 2 {q + 200} 6 {q + 160} 6 L {q - 210} 6 Z"); P.ink(ctx, YELLOW, 10); P.line(ctx, [(q, -14), (q, 6)], 24)
        ctx.restore(); ctx.rectangle(-200, y + 44, W + 400, 700); ctx.set_source(lin(0, y + 44, 0, y + 500, (0, (0.36, 0.80, 0.96), 0.85), (1, (0.04, 0.32, 0.58), 1))); ctx.fill(); P.line(ctx, [(x, y + 46 + 9 * math.sin(x * 0.02 + t * 9)) for x in range(-40, W + 60, 30)], 11, WHITE)
def lab(c):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.07, 0.17, 0.42)), (1, (0.02, 0.06, 0.20)))); ctx.fill(); ctx.set_line_width(3); ctx.set_source_rgba(0.5, 0.75, 1, 0.13)
    for i in range(0, H, 90):
        ctx.move_to(0, i); ctx.line_to(W, i); ctx.move_to(i, 0); ctx.line_to(i, H)
    ctx.stroke()
P7 = Actor("pip", [(None, dict(x=290, y=1560, s=1.35, mood="smug", pose="point_r", look=(0.7, -0.5)))])
def s_nasa(c, t):
    """A landing jet's wheels throwing spray."""
    lab(c); k = ease_out(prog(t, c.t0, c.t0 + 1.3))
    with c.plane() as ctx:
        x, y = lerp(-500, 560, k), lerp(560, 760, k); gy = 1130; ctx.save(); ctx.translate(x, y); ctx.rotate(-0.06 * (1 - k)); ctx.scale(1.12, 1.12)
        for q in (-60, 250):
            P.line(ctx, [(q, 60), (q, 268)], 20, (0.75, 0.80, 0.90), 6); P.oval(ctx, q, 280, 46, 46, (0.14, 0.15, 0.20), 9); P.oval(ctx, q, 280, 18, 18, (0.8, 0.84, 0.9), 0)
        P.path(ctx, "M -400 -60 L -470 -250 L -390 -250 L -290 -90 Z"); P.ink(ctx, (0.96, 0.38, 0.32), 11); P.path(ctx, "M -430 -40 C -300 -100 200 -110 330 -80 C 430 -50 440 10 340 40 C 200 80 -200 70 -430 -40 Z"); P.ink(ctx, lin(0, -100, 0, 70, (0, WHITE), (1, (0.66, 0.74, 0.86))), 12)
        for q in range(-230, 260, 70):
            D.rrect(ctx, q, -52, 34, 40, 12); ctx.set_source_rgb(0.25, 0.45, 0.75); ctx.fill()
        P.path(ctx, "M -40 10 L -260 150 L -150 150 L 110 20 Z"); P.ink(ctx, (0.74, 0.80, 0.90), 10); ctx.restore(); ctx.rectangle(-200, gy, W + 400, 26); ctx.set_source_rgb(*WAT); ctx.fill(); ctx.rectangle(-200, gy + 26, W + 400, 50); ctx.set_source_rgb(0.30, 0.33, 0.42); ctx.fill()
        if k > 0.9:
            for i in range(26):
                q = (t * 1.9 + i / 26) % 1; S.droplet(ctx, (490 if i % 2 else 840) - 460 * q, gy - 330 * q * (0.3 + 0.7 * ((i * 5) % 7) / 7) + 260 * q * q, 22, 1, 1 - q)
        P7.draw(c, t); P.shout(ctx, "NASA, 1963", 540, 290, c.on("nasa", "nasa"), 130, WHITE); P.say(ctx, "airplane tire tests", 690, 1330, c.on("nasa", "worked"), 64, YELLOW)
def eqcard(ctx, y, tex, size, k, bg=WHITE):
    if k > 0.05:
        ctx.save(); ctx.translate(540, y); s = min(1, k); ctx.scale(s, s); w = D.eq_w(tex, size); assert w < 900, w; D.rrect(ctx, -w / 2 - 50, -size * 1.0, w + 100, size * 2.0, 36); D.fill_stroke(ctx, bg, lw=11); D.eq(ctx, tex, 0, 0, size, INK); ctx.restore()
def gauge(ctx, x, y, r, k):
    P.oval(ctx, x, y, r, r, WHITE, 13)
    for i in range(9):
        a = math.pi * (0.8 + 1.4 * i / 8); P.line(ctx, [(x + r * .72 * math.cos(a), y + r * .72 * math.sin(a)), (x + r * .86 * math.cos(a), y + r * .86 * math.sin(a))], 9)
    a = math.pi * (0.8 + 1.4 * 0.5 * k); P.line(ctx, [(x, y), (x + r * .66 * math.cos(a), y + r * .66 * math.sin(a))], 15, (0.95, 0.25, 0.25)); P.oval(ctx, x, y, 18, 18, INK, 0); D.text(ctx, "psi", x, y + r * 0.52, r * 0.30, INK)
def s_rule(c, t):
    lab(c)
    with c.plane() as ctx:
        gauge(ctx, 540, 420, 200 * max(.05, c.on("rule", "take")), ease(prog(t, c.w("rule", "pressure") - 0.2, c.w("rule", "pressure") + 0.5))); P.say(ctx, "p = tire pressure", 540, 700, c.on("rule", "pressure"), 72, YELLOW)
        a, b = c.on("rule", "square"), c.on("rule", "times")
        eqcard(ctx, 960, r"\sqrt{p}" if b < 0.05 else r"v \approx 10.35\,\sqrt{p}", 138, a if b < 0.05 else 1 + 0.0 * b); P.say(ctx, "v in mph, p in psi", 540, 1200, b, 66, WHITE); P.say(ctx, "v = the speed where tires float", 540, 1330, b, 58, (0.75, 0.93, 1))
def s_mph(c, t):
    lab(c); f = c.w("mph", "fiftynine"); w = c.w("mph", "worn")
    with c.plane() as ctx:
        eqcard(ctx, 330, r"10.35 \times \sqrt{32} \approx 59", 104, c.on("mph", "normal")); P.shout(ctx, "59 mph", 540, 640, c.on("mph", "fiftynine"), 230, YELLOW); P.say(ctx, "rough guide for cars", 540, 830, c.on("mph", "miles"), 62, WHITE)
        for i, (x, n, col, tr, kk) in enumerate(((290, "new", (0.62, 0.95, 0.70), 46, c.on("mph", "tire")), (790, "worn", (1, 0.62, 0.55), 8, c.on("mph", "worn")))):
            if kk > 0.05:
                ctx.save(); ctx.translate(x, 1180); s = min(1, kk); ctx.scale(s, s); D.rrect(ctx, -165, -210, 330, 420, 60); D.fill_stroke(ctx, (0.17, 0.18, 0.24), lw=12)
                for q in (-90, 0, 90):                        # grooves seen face-on
                    D.rrect(ctx, q - tr / 2, -196, tr, 392, 6); ctx.set_source_rgb(*(WAT if tr > 20 else (0.30, 0.32, 0.40))); ctx.fill()
                for j in range(6):
                    for q in (-128, -45, 45, 128):
                        P.line(ctx, [(q - 20, -160 + j * 64), (q + 20, -176 + j * 64)], 9 if tr > 20 else 3, (0.05, 0.05, 0.09))
                ctx.restore(); P.say(ctx, n, x, 1450, kk, 76, col)
def s_do(c, t):
    ctx = c.ctx; Z.solid(c, (0.10, 0.44, 0.46), (0.03, 0.18, 0.28))
    with c.plane() as ctx:
        for i, (w, s, y) in enumerate((("off", "off the gas", 420), ("steer", "steer straight", 800), ("slam", "don't slam brakes", 1180))):
            k = c.on("do", w)
            if k > 0.05:
                s0 = min(1, k); ctx.save(); ctx.translate(180, y); ctx.scale(s0, s0); P.oval(ctx, 0, 0, 135, 135, (WHITE, WHITE, (1, 0.86, 0.82))[i], 12)
                if i == 0:
                    ctx.rotate(0.18 * math.sin(t * 5)); D.rrect(ctx, -38, -88, 76, 160, 20); D.fill_stroke(ctx, (0.45, 0.48, 0.58), lw=10); [P.line(ctx, [(-22, yy), (22, yy)], 9) for yy in (-55, -20, 15, 48)]
                elif i == 1:
                    P.oval(ctx, 0, 0, 84, 84); ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke(); P.line(ctx, [(-80, 0), (80, 0)], 20); P.line(ctx, [(0, 0), (0, 80)], 20)
                else:
                    P.path(ctx, "M -80 -50 L 80 -50 L 62 50 L -62 50 Z"); P.ink(ctx, (0.45, 0.48, 0.58), 10); P.line(ctx, [(-92, 92), (92, -92)], 26, (0.95, 0.22, 0.22), 6)
                ctx.restore(); P.say(ctx, s, 690, y, k, 72, (YELLOW, YELLOW, (1, 0.72, 0.66))[i])
def s_loop(c, t):
    cabin(c, t, 0.06 * math.sin(t * 5), 3.4, 160 * math.sin((t - c.tl.duration) * 2.6), None, "worried")

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 960), (1.10, 540, 1040))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 960), (1.05, 560, 980)), "cut"),
    Shot(("slow", -0.08), s_slow, ((1.0, 540, 960), (1.05, 540, 1050)), "down"),
    Shot(("fast", -0.05), s_fast, ((1.0, 540, 960), (1.06, 600, 1060)), "right"),
    Shot(("lift", -0.05), s_lift, ((1.06, 600, 1060), (1.14, 560, 1130))),
    Shot(("ski", -0.08), s_ski, ((1.0, 540, 1000), (1.07, 540, 1080)), "zoom"),
    Shot(("nasa", -0.08), s_nasa, ((1.0, 540, 960), (1.04, 540, 940)), "left"),
    Shot(("rule", -0.08), s_rule, ((1.0, 540, 940), (1.03, 540, 940)), "up"),
    Shot(("mph", -0.08), s_mph, ((1.0, 540, 940), (1.03, 540, 940))),
    Shot(("do", -0.08), s_do, ((1.0, 540, 940), (1.03, 540, 900)), "iris"),
    Shot(("loop", -0.08), s_loop, ((1.10, 540, 1040), (1.0, 540, 960)), "down"),
], cap_y=1700, shakes=[(("claim", "stop"), 0.4, 14), (("lift", "lifts"), 0.4, 12)], beats=[("claim", "won't"), ("claim", "stop"), ("fact", "fine"), ("fact", "tires"), ("fact", "touching"), ("slow", "squeezes"), ("slow", "way"), ("fast", "can't"), ("fast", "piles"), ("lift", "slips"), ("lift", "lifts"), ("lift", "off"), ("nasa", "nasa"), ("nasa", "worked"), ("rule", "take"), ("rule", "pressure"), ("rule", "square"), ("rule", "times"), ("mph", "normal"), ("mph", "tire"), ("mph", "fiftynine"), ("mph", "miles"), ("mph", "worn"), ("do", "off"), ("do", "steer"), ("do", "slam"), ("loop", "helping")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
