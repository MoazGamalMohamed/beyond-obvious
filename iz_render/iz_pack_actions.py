"""IZ-156 'Actions speak louder than words' - gag: in a messy bedroom Bruno shouts I'LL HELP! into a megaphone, again
and again, but the TIDY bar does not move. Then he straps on a drum and cleans: on every BOOM and BANG a toy flies
into the toy box and the bar jumps, the loudest cleaning ever (Kiki covers her ears). Explain: doing beats saying
(a tiny speech bubble next to a huge helping hand). Payoff: the toy box shut, with a gold star."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R
import iz_pack_props4 as F
import iz_pack_props5 as V

PALETTE = {
    "gag":     dict(top=(0.34, 0.76, 0.78), bot=(0.70, 0.92, 0.92), floor=(0.96, 0.58, 0.30), glow=0.9),
    "hook":    dict(top=(0.98, 0.56, 0.24), bot=(1.00, 0.80, 0.52), floor=(0.80, 0.36, 0.14), glow=1.0),
    "explain": dict(top=(0.95, 0.99, 0.99), bot=(1.00, 1.00, 1.00), floor=(0.76, 0.88, 0.88), glow=0.4),
    "payoff":  dict(top=(1.00, 0.84, 0.36), bot=(1.00, 0.95, 0.70), floor=(0.86, 0.62, 0.20), glow=0.9),
}
BOX_X, BOX_TOP = 640, GROUND_Y - 170                                  # the toy box (opening)
BRUNO_AT, KIKI_AT = 360, 225                                        # Kiki sits on the window sill
SILL_Y = 690
BED_TOP = GROUND_Y - 190
DRUM_U = 0.50
SHOUTS = ((0.04, "I'LL HELP!"), (0.27, "I WILL!"), (0.39, "I'LL HELP!"))
MESS = (("sock", 130, GROUND_Y + 50), ("ball", 250, GROUND_Y + 80), ("book", 500, GROUND_Y + 70), ("block", 420, GROUND_Y + 110),
        ("teddy", 880, BED_TOP + 10), ("shirt", 1000, BED_TOP + 4), ("car", 700, GROUND_Y + 110))
HITS = tuple(0.53 + 0.06 * i for i in range(len(MESS)))               # one toy per BANG
COVER_U = 0.66                                                        # cold open: drum cleaning, toys flying into the box


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def toy(ctx, kind, x, y, s, rot, t):
    """(x, y) = bottom centre of the toy."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if kind == "sock":
        ctx.move_to(-20, -90); ctx.line_to(20, -90); ctx.line_to(20, -30); ctx.curve_to(20, 0, 60, 0, 70, -10)
        ctx.curve_to(80, -30, 50, -50, 40, -44); ctx.line_to(-20, -44); ctx.close_path(); D.fill_stroke(ctx, (0.96, 0.40, 0.50), lw=5)
        ctx.rectangle(-20, -90, 40, 16); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    elif kind == "ball":
        Q.striped_ball(ctx, 0, -46, 46, spin=t)
    elif kind == "book":
        D.rrect(ctx, -60, -26, 120, 26, 4); D.fill_stroke(ctx, (0.30, 0.56, 0.96), lw=5)
        ctx.rectangle(-50, -20, 100, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    elif kind == "block":
        ctx.rectangle(-36, -72, 72, 72); D.fill_stroke(ctx, (1.0, 0.80, 0.26), lw=5)
        Q.sparkle(ctx, 0, -36, 20, col=(0.96, 0.36, 0.40))
    elif kind == "teddy":
        V.teddy(ctx, 0, 0, 0.55, t)
    elif kind == "shirt":
        ctx.move_to(-50, -90); ctx.line_to(-90, -60); ctx.line_to(-70, -36); ctx.line_to(-46, -50); ctx.line_to(-46, 0)
        ctx.line_to(46, 0); ctx.line_to(46, -50); ctx.line_to(70, -36); ctx.line_to(90, -60); ctx.line_to(50, -90)
        ctx.curve_to(30, -70, -30, -70, -50, -90); ctx.close_path(); D.fill_stroke(ctx, (0.56, 0.80, 0.44), lw=5)
    else:
        D.rrect(ctx, -56, -44, 112, 30, 10); D.fill_stroke(ctx, (0.92, 0.30, 0.32), lw=5)
        D.rrect(ctx, -30, -66, 60, 26, 8); D.fill_stroke(ctx, (0.92, 0.30, 0.32), lw=5)
        for wx in (-32, 32):
            ctx.arc(wx, -12, 13, 0, 2 * math.pi); D.fill_stroke(ctx, (0.20, 0.20, 0.24), lw=4)
    ctx.restore()


def toy_state(i, u, t):
    """(x, y, rot, visible) of mess item i: lying about, flying into the box on its BANG, then gone."""
    kind, x0, y0 = MESS[i]
    h = HITS[i]
    if u < h:
        return x0, y0, 0.2 * math.sin(i), True
    k = (u - h) / 0.05
    if k >= 1:
        return BOX_X, BOX_TOP, 0.0, False
    x = x0 + (BOX_X - x0) * k
    y = y0 + (BOX_TOP - y0) * k - 420 * k * (1 - k)
    return x, y, 6 * k, True


def tidy(u):
    done = sum(1 for h in HITS if u >= h + 0.05)
    return done / len(HITS)


def bedroom(ctx, t, u, shake):
    ctx.save(); ctx.translate(6 * shake * math.sin(t * 60), 0)
    C.wall_window(ctx, 100, 470, 250, 220, sky=(0.70, 0.88, 1.0))
    ctx.rectangle(80, SILL_Y, 290, 20); D.fill_stroke(ctx, WHITE, lw=6)
    for k, (x, col) in enumerate(((880, (0.98, 0.64, 0.30)), (1000, (0.94, 0.40, 0.50)))):     # picture frames over the bed
        ctx.save(); ctx.translate(x, 700 - 20 * k); ctx.rotate(0.12 * shake * math.sin(t * 40 + k))
        D.rrect(ctx, -50, -60, 100, 120, 8); D.fill_stroke(ctx, WHITE, lw=6)
        ctx.arc(0, -4, 26, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill()
        ctx.restore()
    ctx.rectangle(800, BED_TOP, 280, GROUND_Y - BED_TOP); D.fill_stroke(ctx, (0.40, 0.56, 0.96), lw=7)   # the bed
    D.rrect(ctx, 820, BED_TOP - 60, 130, 60, 24); D.fill_stroke(ctx, WHITE, lw=6)
    ctx.rectangle(1040, BED_TOP - 180, 40, GROUND_Y - BED_TOP + 180); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=6)
    ctx.restore()
    ctx.rectangle(BOX_X - 110, BOX_TOP, 220, GROUND_Y - BOX_TOP + 20); D.fill_stroke(ctx, (0.98, 0.78, 0.30), lw=7)   # toy box
    ctx.save(); ctx.translate(BOX_X - 110, BOX_TOP); ctx.rotate(-1.9)
    ctx.rectangle(0, -14, 220, 22); D.fill_stroke(ctx, (0.96, 0.66, 0.22), lw=6); ctx.restore()
    Q.sparkle(ctx, BOX_X, BOX_TOP + 80, 26, col=(0.30, 0.70, 0.96))
    for x0, y0, x1, y1 in ((380, 620, 740, 620),):                     # the TIDY bar
        D.text(ctx, "TIDY", (x0 + x1) / 2, y0 - 56, 40, color=INK, sw=0)
        D.rrect(ctx, x0, y0 - 26, x1 - x0, 52, 26); D.fill_stroke(ctx, WHITE, lw=6)
        f = tidy(u)
        if f > 0:
            D.rrect(ctx, x0 + 6, y0 - 20, (x1 - x0 - 12) * f, 40, 20); ctx.set_source_rgb(0.30, 0.78, 0.40); ctx.fill()


def megaphone(ctx, x, y):
    """(x, y) = mouthpiece; the bell points right."""
    ctx.move_to(x, y - 18); ctx.line_to(x + 150, y - 66); ctx.line_to(x + 150, y + 66); ctx.line_to(x, y + 18); ctx.close_path()
    D.fill_stroke(ctx, (0.96, 0.36, 0.30), lw=6)
    ctx.save(); ctx.translate(x + 150, y); ctx.scale(0.3, 1.0); ctx.arc(0, 0, 66, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, WHITE, lw=5)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=True)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        shake = 1.0 if u > 0.76 else 0.0
        bedroom(ctx, t, u, shake)
        for i, (kind, x0, y0) in enumerate(MESS):
            x, y, rot, vis = toy_state(i, u, t)
            if vis:
                toy(ctx, kind, x, y, 1.25, rot, t)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: P.drum(ctx, x, y + 150, 0.7, t, hit=abs(math.sin(t * math.pi / beat + i))), amp=120)
    elif act == "explain":
        C.sign(ctx, t, "DOING BEATS SAYING", (0.20, 0.66, 0.70))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a); ctx.translate(-540, 0)
            P.speech(ctx, 260, 760, "I'LL HELP!", 26)                     # a tiny promise...
            ctx.save(); ctx.translate(700, 872); ctx.rotate(0.08 * math.sin(t * 3)); ctx.scale(0.9, 0.9)   # Dec 22: clear of the sign   # ...next to a huge helping hand
            ctx.move_to(-110, 170); ctx.line_to(-120, -10)
            fingers = ((-120, -10, -110, -160), (-56, -60, -50, -230), (4, -70, 10, -250), (62, -60, 70, -220))
            for x0, y0, x1, y1 in fingers:
                ctx.line_to(x0, y0); ctx.line_to(x1, y1); ctx.curve_to(x1 + 10, y1 - 30, x1 + 50, y1 - 30, x1 + 56, y1)
                ctx.line_to(x0 + 56, y0)
            ctx.line_to(120, -10); ctx.line_to(170, -110); ctx.curve_to(190, -140, 230, -120, 214, -80)
            ctx.line_to(150, 60); ctx.line_to(120, 170); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.80, 0.62), lw=8)
            ctx.restore()
            for k in range(3):
                Q.sparkle(ctx, 560 + 150 * k, 650 + 40 * (k % 2), 30 * (0.7 + 0.3 * math.sin(t * 5 + k)))
            ctx.restore()
    else:
        ctx.rectangle(830, GROUND_Y - 170, 220, 190); D.fill_stroke(ctx, (0.98, 0.78, 0.30), lw=7)   # the toy box, shut
        ctx.rectangle(820, GROUND_Y - 190, 240, 30); D.fill_stroke(ctx, (0.96, 0.66, 0.22), lw=6)
        ctx.save(); ctx.translate(940, 960); ctx.rotate(0.3 * math.sin(t * 2)); ctx.new_path()
        for j in range(10):
            r = 70 if j % 2 == 0 else 30
            ang = -math.pi / 2 + j * math.pi / 5
            ctx.line_to(r * math.cos(ang), r * math.sin(ang))
        ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.80, 0.20), lw=6); ctx.restore()
        for k in range(3):
            Q.sparkle(ctx, 860 + 80 * k, 880 + 60 * (k % 2), 18 * (0.7 + 0.3 * math.sin(t * 5 + k)))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        loud = u > 0.76
        E.kiki(ctx, t, "shock" if loud else ("sly" if u < DRUM_U else "happy"), "both_up" if loud else "rest", (-0.8, 0.1),
               dx=KIKI_AT - E.KIKI_X, dy=SILL_Y - GROUND_Y + 4, scale=0.5)
        drumming = u >= DRUM_U
        hit = 0.0
        for h in HITS:
            if h - 0.02 <= u < h + 0.03:
                hit = 1.0 - abs(u - h) / 0.03
        mood = "excited" if drumming else "happy"
        E.bruno(ctx, t, mood, "up" if drumming else "point", (0.8, -0.1), dx=BRUNO_AT - E.BRUNO_X, dy=0, scale=1.0)
        if drumming:
            P.drum(ctx, BRUNO_AT, GROUND_Y - 40, 0.85, t, hit=max(0.0, hit))
            for i, h in enumerate(HITS):
                if h <= u < h + 0.05:
                    word = ("BOOM!", "BANG!")[i % 2]
                    C.burst(ctx, BRUNO_AT + (-170 if i % 2 else 190), GROUND_Y - 470 - 30 * (i % 3), 84, word, size=36,
                            fill=((1.0, 0.86, 0.30), (0.98, 0.56, 0.40))[i % 2])
            if loud:
                for k in range(3):                                         # sound rings
                    r = 120 + ((t * 300 + 80 * k) % 240)
                    ctx.arc(BRUNO_AT, GROUND_Y - 120, r, 1.1 * math.pi, 1.9 * math.pi)
                    ctx.set_source_rgba(*INK, max(0.0, 0.5 - r / 720)); ctx.set_line_width(6); ctx.stroke()
        else:
            megaphone(ctx, BRUNO_AT + 70, GROUND_Y - 222)
            for s0, word in SHOUTS:
                if s0 <= u < s0 + 0.10:
                    k = (u - s0) / 0.10
                    D.text(ctx, word, 570 + 20 * k, GROUND_Y - 420 - 60 * k, 66, color=(1.0, 0.92, 0.30), sw=9, alpha=1 - 0.4 * k)
            if 0.30 < u < DRUM_U:
                P.speech(ctx, KIKI_AT + 70, SILL_Y - 250, "...AND?", 40)
    else:
        C.rest(ctx, t, act, beat)
