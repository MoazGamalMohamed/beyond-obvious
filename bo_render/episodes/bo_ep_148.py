"""BO-148 (Wed Apr 21 2027): why the room keeps spinning after you stop.

Claim: each inner ear has loops filled with liquid and a little flag (the cupula). Start turning and the liquid lags, bending the flag; keep
turning and it catches up, so the feeling fades; stop, and the liquid keeps going and bends the flag the other way: you feel yourself
spinning backwards until it settles.
Sources: Purves et al., Neuroscience, ch. "The Vestibular System" (semicircular canals); Kandel et al., Principles of Neural Science.
The ring animation integrates a real lag: d(liquid)/dt = (loop - liquid) / tau, sped up to fit the clip.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-148", hook="I STOPPED.\nTHE ROOM *DIDN'T*", hook_out=2.3, hook_y=250, bpm=128, peak="other", clean_audio=True,
            next_tease="Why do old books smell like vanilla?")
SCRIPT = [
    ("noodle", "Okay, stop. Stop! Why won't it stop?!", {"id": "claim"}),
    ("pip", "You did stop. Your ears didn't get the message.", {"id": "fact"}),
    ("pip", "Deep in each ear are tiny loops, full of liquid, with a little flag inside.", {"id": "loops"}),
    ("pip", "Start to spin, and the liquid lags behind. It bends the flag. Your brain says: we're turning!", {"id": "start"}),
    ("pip", "Keep spinning, and the liquid catches up. The flag stands up. You feel nothing.", {"id": "keep"}),
    ("pip", "Now stop. The loop stops. The liquid keeps going.", {"id": "stop"}),
    ("pip", "The flag bends the other way, so you feel yourself spinning backward.", {"id": "other"}),
    ("noodle", "How do I turn it off?!", {"id": "off"}),
    ("pip", "Sit down. Stare at one spot. The liquid settles in under a minute.", {"id": "spot"}),
    ("noodle", "All better. Again!", {"id": "loop"}),
]
SFX = [("claim", "whoosh", -0.2), ("fact", "pop"), ("loops", "whoosh", -0.1), ("start", "whoosh", 0.1), ("keep", "pop"), ("stop", "ding_hi", 0.1), ("other", "whoosh", 0.1), ("off", "pop"), ("spot", "ding", 0.1), ("loop", "whoosh", 0.6)]


def park(c, dx=0.0, smear=False, blur=7):
    """Playground; dx slides the far view sideways, wrapping."""
    dx = (dx + 540) % 1080 - 540
    Z.field(c, blur=26 if smear else blur, floor=1500, sky=((0.32, 0.76, 0.98), (0.90, 0.98, 1.0)), hills=((0.98, 0.76, 0.36), (0.52, 0.80, 0.42)), ground=((0.98, 0.72, 0.42), (0.80, 0.46, 0.26)), sun=(500, 340), tag="parkb" if smear else "park")
    with c.plane(0.6) as ctx:
        for off in (-1080, 0, 1080):
            x = dx + off
            for i, (px, h, col) in enumerate(((120, 520, (0.95, 0.36, 0.36)), (520, 380, (0.30, 0.55, 0.95)), (880, 600, (0.45, 0.75, 0.40)))):
                xx = x + px
                if i == 0:
                    P.line(ctx, [(xx - 110, 1500), (xx, 1500 - h), (xx + 110, 1500)], 26, col, 6); P.line(ctx, [(xx, 1500 - h), (xx + 300, 1500 - h)], 26, col, 6); P.line(ctx, [(xx + 190, 1500), (xx + 300, 1500 - h), (xx + 410, 1500)], 26, col, 6)
                    for q in (90, 210):
                        P.line(ctx, [(xx + q, 1500 - h), (xx + q, 1330)], 7); D.rrect(ctx, xx + q - 44, 1326, 88, 24, 8); D.fill_stroke(ctx, YELLOW, lw=7)
                elif i == 1:
                    P.line(ctx, [(xx + 60, 1500), (xx + 60, 1500 - h)], 22, (0.75, 0.78, 0.86), 6); P.line(ctx, [(xx + 60, 1500 - h), (xx + 200, 1360), (xx + 290, 1470)], 58, col, 8)
                else:
                    P.line(ctx, [(xx, 1500), (xx, 1500 - h * 0.5)], 44, (0.52, 0.34, 0.22), 7)
                    for a, b in ((-80, 0), (80, 0), (0, -80), (0, 20)):
                        P.oval(ctx, xx + a, 1500 - h * 0.72 + b, 110, 100, col, 0)
def ride(ctx, y, t, w):
    """Merry-go-round disc with bars, turned by angle w."""
    S.shadow(ctx, 540, y + 60, 470, 50, 0.45); P.oval(ctx, 540, y + 26, 420, 92, (0.60, 0.16, 0.30), 11); P.oval(ctx, 540, y, 420, 92, (0.95, 0.34, 0.42), 11)
    for i in range(6):
        a0, a1 = w + i * TAU / 6, w + (i + 0.5) * TAU / 6; ctx.new_path(); ctx.move_to(540, y); [ctx.line_to(540 + 408 * math.cos(lerp(a0, a1, k / 8)), y + 82 * math.sin(lerp(a0, a1, k / 8))) for k in range(9)]; ctx.close_path(); ctx.set_source_rgb(1, 0.86, 0.45); ctx.fill()
def swirl(ctx, x, y, r, t, d=1):
    ctx.new_path()
    for i in range(70):
        a = i * 0.22 + d * t * 7; q = r * i / 70; ctx.line_to(x + q * math.cos(a), y + q * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
def dizzy(c, t, x, y, s, amp=1.0, **k):
    m = c.tl.mouth("noodle", t); sw = 0.13 * amp * math.sin(t * 5); ctx = c.ctx; D.noodle(ctx, x + 30 * amp * math.sin(t * 5), y, s=s, t=t, mouth=m, rot=sw, **k); ctx.save(); ctx.translate(x + 30 * amp * math.sin(t * 5), y - 6 * m * s); ctx.rotate(sw); ctx.scale(s, s)
    for sd in (-1, 1):
        P.oval(ctx, sd * 46, -190, 38, 46, WHITE, 7); swirl(ctx, sd * 46, -190, 32, t, 1)
    ctx.restore()

def s_claim(c, t):
    park(c, -t * 1150, True)
    with c.plane() as ctx:
        ride(ctx, 1480, t, 0.4); dizzy(c, t, 540, 1480, 1.65, mood="worried", pose=((-90, -40), (90, -40)))
        for i in range(5):
            q = t * 3 + i * TAU / 5; P.sparkle(ctx, 540 + 260 * math.cos(q), 950 + 50 * math.sin(q), 34, 1, (1, 0.92, 0.35))
P2 = Actor("pip", [(None, dict(x=800, y=1530, s=1.4, mood="deadpan", pose="point_l", look=(-0.7, -0.2)))])
def s_fact(c, t):
    park(c, 0)
    with c.plane() as ctx:
        ride(ctx, 1500, t, 0.4); dizzy(c, t, 360, 1500, 1.3, mood="worried", pose="shrug"); P2.draw(c, t); P.say(ctx, "not moving", 380, 900, c.on("fact", "did"), 76, YELLOW)
def bone(c):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.98, 0.80, 0.66)), (1, (0.84, 0.48, 0.42)))); ctx.fill()
RED, LIQ = (0.95, 0.24, 0.30), (0.36, 0.76, 0.98)
def canal(ctx, x, y, r, wall, liq, bend, k=1.0):
    """One loop seen face-on. wall, liq = angles of the loop and of the liquid; bend = tilt of the flag (rad)."""
    for lw, col in ((128 * k, INK), (108 * k, (0.99, 0.92, 0.84)), (80 * k, LIQ)):
        ctx.new_path(); ctx.arc(x, y, r, 0, TAU); ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.stroke()
    for i in range(18):                                       # flecks riding in the liquid
        a = liq + i * TAU / 18; rr = r + (-24 if i % 3 == 0 else 20 if i % 3 == 1 else 0) * k; P.oval(ctx, x + rr * math.cos(a), y + rr * math.sin(a), 11 * k, 11 * k, (1, 1, 1, 0.95), 0)
    for i in range(6):                                        # studs on the wall
        a = wall + i * TAU / 6 + 0.35; P.oval(ctx, x + (r + 60 * k) * math.cos(a), y + (r + 60 * k) * math.sin(a), 13 * k, 13 * k, (0.80, 0.50, 0.42), 5)
    a = wall + math.pi / 2; bx, by = x + (r + 44 * k) * math.cos(a), y + (r + 44 * k) * math.sin(a); inward = a + math.pi; pts = [(bx + 96 * k * u * math.cos(inward - bend * u), by + 96 * k * u * math.sin(inward - bend * u)) for u in (0, 0.3, 0.6, 0.85, 1.0)]; P.line(ctx, pts, 36 * k, RED, 7 * k); P.oval(ctx, bx, by, 30 * k, 30 * k, (0.80, 0.50, 0.42), 7 * k)

def spin(c, t, t_on, t_off, rate=2.3):
    """Integrate the loop and the liquid from t_on; returns (loop angle, liquid angle, bend)."""
    wall = liq = 0.0; v = 0.0; w = 0.0; dt = 1 / 60; q = t_on; tc = c.w("keep", "liquid")       # lag slowed or sped up only to match the words
    while q < t:
        tau = 0.35 if tc < q < t_off else 7.0; w = rate * prog(q, t_on, t_on + 0.35) * (1 - prog(q, t_off, t_off + 0.2)); v += (w - v) * dt / tau; wall += w * dt; liq += v * dt; q += dt
    return wall, liq, clamp((v - w) / rate, -1, 1) * 1.05
def ring(c, t, txt=None, k=1.0, body=True):
    bone(c); ts = c.w("start", "spin"); te = c.w("stop", "stops"); wall, liq, bend = spin(c, t, ts, te)
    with c.plane() as ctx:
        canal(ctx, 540, 830, 300, wall, liq, bend); w = 2.3 * prog(t, ts, ts + 0.35) * (1 - prog(t, te, te + 0.2))
        if w > 0.2:
            for a0 in (0.3, 0.3 + math.pi):
                ctx.new_path(); ctx.arc(540, 830, 425, a0 + wall, a0 + wall + 1.1); ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(40); ctx.stroke_preserve(); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(24); ctx.stroke()
        q = bend; P.say(ctx, "you feel: " + ("turning" if q < -0.22 else "backward!" if q > 0.22 else "nothing"), 540, 830, 1, 54, YELLOW if abs(q) > 0.22 else WHITE)
        if txt:
            txt(ctx)
def s_loops(c, t):
    bone(c); a = ease(prog(t, c.t0, c.w("loops", "loops") + 0.2))
    with c.plane() as ctx:
        P.path(ctx, "M 170 1010 C 60 940 40 640 110 480 C 190 300 480 290 530 500 C 560 640 470 720 440 820 C 410 960 330 1100 170 1010 Z"); P.ink(ctx, lin(60, 0, 540, 0, (0, (0.99, 0.80, 0.62)), (1, (0.90, 0.58, 0.44))), 14)
        P.path(ctx, "M 150 560 C 200 400 430 400 440 530 C 440 620 330 600 320 700 C 310 780 390 790 360 870"); ctx.set_line_cap(1); ctx.set_source_rgb(0.72, 0.38, 0.30); ctx.set_line_width(30); ctx.stroke(); x, y = 760, 880
        S.glow(ctx, x, y, 420, WHITE, 0.6); ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
        for rx, ry, rot in ((150, 60, -0.5), (70, 160, 0.35)):
            P.oval(ctx, 40, -20, rx, ry, None, rot=rot); ctx.set_source_rgb(*INK); ctx.set_line_width(58); ctx.stroke_preserve(); ctx.set_source_rgb(0.99, 0.92, 0.84); ctx.set_line_width(42); ctx.stroke_preserve(); ctx.set_source_rgb(*LIQ); ctx.set_line_width(24); ctx.stroke()
        canal(ctx, 0, 40, 150, 0.0, t * 0.1, 0, 0.55); ctx.restore(); S.tag(ctx, "liquid", 640, 470, x + 40, y - 175, c.on("loops", "liquid"), size=66, bg=(0.72, 0.92, 1)); S.tag(ctx, "little flag", 620, 1290, x, y + 200, c.on("loops", "flag"), size=66, bg=(1, 0.78, 0.76))
def s_start(c, t):
    def ex(ctx):
        P.say(ctx, "the liquid lags", 540, 290, c.on("start", "lags"), 78, (0.72, 0.92, 1)); P.say(ctx, "the flag bends", 540, 1390, c.on("start", "bends"), 72, (1, 0.78, 0.76))
    ring(c, t, ex)
def s_keep(c, t):
    ring(c, t, lambda ctx: (P.say(ctx, "caught up", 540, 290, c.on("keep", "catches"), 78, (0.72, 0.92, 1)), P.say(ctx, "the flag stands up", 540, 1390, c.on("keep", "stands"), 72, (1, 0.78, 0.76))))
def s_stop(c, t):
    ring(c, t, lambda ctx: (P.shout(ctx, "STOP", 540, 270, c.on("stop", "stop"), 150, WHITE), P.say(ctx, "still going!", 540, 1390, c.on("stop", "keeps"), 78, (0.72, 0.92, 1))))
def s_other(c, t):
    """Same moment, slowed down: the bend is held for reading."""
    bone(c); ts = c.w("start", "spin"); te = c.w("stop", "stops"); wall, _, _ = spin(c, te + 0.25, ts, te); liq = 1.25 * (t - c.t0); k = ease_out_back(prog(t, c.t0, c.t0 + 0.4))
    with c.plane() as ctx:
        canal(ctx, 540, 830, 300, wall, liq, 1.0 * k + 0.06 * math.sin(t * 6)); P.say(ctx, "you feel: backward!", 540, 830, 1, 54, YELLOW); P.say(ctx, "bent the other way", 540, 1390, c.on("other", "other"), 72, (1, 0.78, 0.76))
        q = min(1, c.on("other", "backward")) * 1.5
        if q > 0.1:
            ctx.new_path(); ctx.arc_negative(540, 830, 425, -0.8, -0.8 - q); ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(40); ctx.stroke_preserve(); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(24); ctx.stroke(); a = -0.8 - q - 0.02; ctx.save(); ctx.translate(540 + 425 * math.cos(a), 830 + 425 * math.sin(a)); ctx.rotate(a - math.pi / 2); P.path(ctx, "M -4 -52 L 74 0 L -4 52 Z"); P.ink(ctx, YELLOW, 9); ctx.restore()
def s_off(c, t):
    park(c, t * 700, True)
    with c.plane() as ctx:
        dizzy(c, t, 540, 1530, 2.0, 1.3, mood="worried", pose="up")
P9 = Actor("pip", [(None, dict(x=850, y=1530, s=1.1, mood="smug", pose="point_l", look=(-0.7, 0)))])
def s_spot(c, t):
    q = prog(t, c.t0, c.w("spot", "settles") + 0.3); park(c, 240 * math.sin(t * 3) * (1 - q) ** 2)
    with c.plane() as ctx:
        x, y = 470, 700; k = c.on("spot", "spot")
        for r, col in ((90, RED), (60, WHITE), (30, RED)):
            P.oval(ctx, x, y, r * max(0.1, k), r * max(0.1, k), col, 8)
        D.noodle(ctx, 400, 1530, s=1.4, t=t, mouth=0, mood="neutral", look=(0.1, -1), rot=0.10 * math.sin(t * 4) * (1 - q)); P9.draw(c, t); P.say(ctx, "under a minute", 640, 480, c.on("spot", "under"), 76, YELLOW)
def s_loop(c, t):
    a = c.w("loop", "again"); q = max(0, t - a); park(c, -900 * q * q, q > 0.25)
    with c.plane() as ctx:
        ride(ctx, 1480, t, 0.4 + 6 * q); D.noodle(ctx, 540, 1480, s=1.65, t=t, mouth=c.tl.mouth("noodle", t), mood="happy", look=(0, 0), pose="up" if q > 0 else "hips")

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1050), (1.1, 540, 1110))),
    Shot(("fact", -0.08), s_fact, ((1.0, 540, 1080), (1.05, 540, 1100)), "cut"),
    Shot(("loops", -0.08), s_loops, ((1.0, 540, 900), (1.22, 640, 890)), "zoom"),
    Shot(("start", -0.08), s_start, ((1.0, 540, 880), (1.0, 540, 880)), "zoom"),
    Shot(("keep", -0.05), s_keep, ((1.0, 540, 880), (1.0, 540, 880))),
    Shot(("stop", -0.05), s_stop, ((1.0, 540, 880), (1.0, 540, 880))),
    Shot(("other", -0.05), s_other, ((1.0, 540, 880), (1.06, 540, 880))),
    Shot(("off", -0.08), s_off, ((1.0, 540, 1080), (1.06, 540, 1110)), "left"),
    Shot(("spot", -0.08), s_spot, ((1.0, 540, 1050), (1.05, 520, 1040)), "right"),
    Shot(("loop", -0.08), s_loop, ((1.1, 540, 1110), (1.0, 540, 1050)), "up"),
], cap_y=1690, shakes=[(("stop", "stops"), 0.3, 14)], beats=[("claim", "won't"), ("fact", "did"), ("fact", "ears"), ("loops", "loops"), ("loops", "liquid"), ("loops", "flag"), ("start", "spin"), ("start", "lags"), ("start", "bends"), ("start", "brain"), ("start", "turning"), ("keep", "catches"), ("keep", "stands"), ("keep", "nothing"), ("stop", "stops"), ("stop", "keeps"), ("other", "other"), ("other", "backward"), ("spot", "spot"), ("spot", "settles"), ("spot", "under"), ("loop", "again")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
