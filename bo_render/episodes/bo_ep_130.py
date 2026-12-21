"""BO-130 (Sat Apr 3 2027), try it: cut a postcard so a person can walk through it.

Method: fold the card lengthwise; cut alternately from the fold and from the open edge, stopping short each time; then snip along
the fold from the first cut to the last, leaving both end strips whole. The card opens into one closed ring.
Why: the area stays the same while the cuts add edge; the ring's length grows with the number of cuts.
Source: M. Gardner, classic "walk through a card" puzzle; geometry checked in _ring() below (one closed strip).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairo
import bo_nb as B
import bo_stage as S, bo_sets as Z
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-130", hook="WALK THROUGH\nTHIS *POSTCARD*", hook_out=2.2, hook_y=270, bpm=120, peak="ring", clean_audio=True,
            next_tease="Why does a stubbed toe hurt late?")
SCRIPT = [
    ("pip", "I bet you can walk through this postcard.", {"id": "claim"}),
    ("noodle", "It's smaller than my face!", {"id": "no"}),
    ("pip", "Fold it. Cut from the fold, then from the edge, back and forth.", {"id": "cut"}),
    ("pip", "Now snip the fold, but leave both ends.", {"id": "snip"}),
    ("noodle", "It's a giant ring!", {"id": "ring"}),
    ("pip", "Same paper. You just gave it way more edge.", {"id": "why"}),
    ("noodle", "Next, a receipt!", {"id": "loop"}),
]
SFX = [("no", "pop"), ("cut", "whoosh", -0.1), ("snip", "pop"), ("ring", "ding_hi", 0.1), ("why", "pop"), ("loop", "pop")]
CW, CH, N = 760, 500, 9                      # card size; N cuts from the fold (odd-numbered slots), N-1 from the edge
STEP = CW / (2 * N); LEAVE = 34


def _art(ctx):
    D.rrect(ctx, 0, 0, CW, CH, 10); ctx.clip(); ctx.rectangle(0, 0, CW, CH); ctx.set_source(lin(0, 0, 0, 330, (0, (0.35, 0.20, 0.55)), (0.5, (0.98, 0.45, 0.42)), (1, (1.0, 0.80, 0.40)))); ctx.fill()
    ctx.arc(430, 300, 86, 0, TAU); ctx.set_source_rgb(1, 0.95, 0.70); ctx.fill()
    ctx.rectangle(0, 320, CW, 200); ctx.set_source(lin(0, 320, 0, CH, (0, (0.98, 0.62, 0.45)), (1, (0.12, 0.35, 0.60)))); ctx.fill()
    for i in range(9):
        ctx.rectangle(430 - 80 + i * 5, 332 + i * 16, 160 - i * 10, 6); ctx.set_source_rgba(1, 0.95, 0.75, 0.8); ctx.fill()
    ctx.move_to(0, CH); ctx.curve_to(60, 400, 230, 400, 330, CH); ctx.close_path(); ctx.set_source_rgb(0.12, 0.10, 0.24); ctx.fill()
    ctx.move_to(130, 440); ctx.curve_to(150, 320, 170, 250, 215, 190); ctx.set_line_width(17); ctx.set_source_rgb(0.12, 0.10, 0.24); ctx.stroke()
    for a in (-2.9, -2.3, -1.6, -0.8, -0.2, 0.4, 2.8):
        x, y = 215 + 125 * math.cos(a), 190 + 85 * math.sin(a) + 26; ctx.move_to(215, 190); ctx.curve_to(215 + 70 * math.cos(a), 150 + 60 * math.sin(a), x, y - 40, x, y); ctx.curve_to(x - 10, y - 26, 225, 205, 215, 190); ctx.fill()
    ctx.save(); ctx.translate(560, 95); ctx.rotate(-0.06); D.text(ctx, "ALOHA!", 0, 0, 92, WHITE, (0.35, 0.1, 0.35), sw=14); ctx.restore()
    D.rrect(ctx, 5, 5, CW - 10, CH - 10, 8); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(16); ctx.stroke()


def card(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); D.rrect(ctx, -CW / 2 + 10, -CH / 2 + 14, CW, CH, 12); ctx.set_source_rgba(0, 0, 0, 0.28); ctx.fill()
    S.layer(ctx, "card", _art, -CW / 2, -CH / 2, CW, CH, res=2.0); ctx.restore()


def scissors(ctx, x, y, ang, t, s=1.0):
    q = 0.10 + 0.16 * abs(math.sin(t * 16)); ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for sd in (-1, 1):
        ctx.save(); ctx.translate(-120, 0); ctx.rotate(sd * q); ctx.move_to(130, 0); ctx.line_to(0, -15 * sd); ctx.line_to(-20, 12 * sd); ctx.close_path(); ctx.set_source_rgb(0.86, 0.89, 0.94); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(-10, 0); ctx.line_to(-70, -sd * 22); ctx.set_line_width(26); ctx.stroke_preserve(); ctx.set_source_rgb(*D.CORAL); ctx.set_line_width(15); ctx.stroke()
        for lw, col in ((30, INK), (17, D.CORAL)):
            ctx.save(); ctx.translate(-110, -sd * 40); ctx.scale(46, 32); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.stroke()
        ctx.restore()
    ctx.arc(-120, 0, 9, 0, TAU); D.fill_stroke(ctx, (0.6, 0.62, 0.7), lw=4); ctx.restore()


def _ring(k, x, y, R):
    """The opened card: one closed strip. k = 0 the cut, flat card; k = 1 a stretched ring. Upper and lower halves join only at the
    two end strips, so the points form a single loop (upper left to right, lower right to left)."""
    up = []; n = 2 * N
    for i in range(n + 1):
        zig = (CH / 2 - LEAVE / 2) if i % 2 else LEAVE                      # leg tops near the edge, bottoms near the fold
        fx, fy = -CW / 2 + 8 + i * (CW - 16) / n, -zig
        a = math.pi * i / n; r = R + (26 if i % 2 else -26); ox, oy = -r * 0.86 * math.cos(a), -r * math.sin(a)
        up.append((x + lerp(fx, ox, k), y + lerp(fy, oy, k)))
    return up + [(px, 2 * y - py) for px, py in reversed(up)]


def ring(ctx, k, x, y, R, half=None):
    P = _ring(k, x, y, R); m = len(P) // 2
    if half == "back":
        P = P[:m]
    elif half == "front":
        P = P[m:]
    for lw, col in ((46, INK), (33, WHITE), (21, (0.98, 0.55, 0.42))):
        ctx.move_to(*P[0])
        for p in P[1:]:
            ctx.line_to(*p)
        if half is None:
            ctx.close_path()
        ctx.set_line_join(1); ctx.set_line_cap(1); ctx.set_source_rgb(*col); ctx.set_line_width(lw * lerp(0.62, 1, k)); ctx.stroke()


N1 = Actor("noodle", [(None, dict(x=250, y=1610, s=0.95, mood="neutral", pose="chin", look=(0.6, -0.8)))])
P1 = Actor("pip", [(None, dict(x=800, y=1610, s=1.15, mood="smug", pose="up", flip=True, look=(-0.5, -0.4)))])
def s_claim(c, t):
    Z.room(c)
    with c.plane() as ctx:
        card(ctx, 700, 960 + 8 * math.sin(t * 4), 0.82, -0.05 + 0.03 * math.sin(t * 5)); N1.draw(c, t); P1.draw(c, t)

N2 = Actor("noodle", [(None, dict(x=540, y=1680, s=1.5, mood="shocked", pose="up", look=(0, 0.1)))])
def s_no(c, t):
    Z.room(c, blur=16)
    with c.plane() as ctx:
        N2.draw(c, t); card(ctx, 540, lerp(1010, 1330, ease_out_back(prog(t, c.w("no", "face") - 0.35, c.w("no", "face")))), 0.40, 0.06 * math.sin(t * 6))


def s_cut(c, t):
    """The card seen from above, unfolded for clarity: a cut from the fold is a slit across it, a cut from the edge comes in twice."""
    ctx0 = c.ctx; ctx0.rectangle(0, 0, W, H); ctx0.set_source(lin(0, 0, W, H, (0, (0.10, 0.45, 0.50)), (1, (0.05, 0.22, 0.34)))); ctx0.fill()
    with c.plane(0.9) as ctx:
        for i in range(-6, 30):
            for a in ((i * 90, -400, i * 90, 2400), (-400, i * 90, 1500, i * 90)):
                ctx.move_to(a[0], a[1]); ctx.line_to(a[2], a[3])
        ctx.set_source_rgba(1, 1, 1, 0.10); ctx.set_line_width(3); ctx.stroke()
    fold = ease(prog(t, c.t0 + 0.15, c.w("cut", "cut") - 0.15)); snip = c.i == 3
    with c.plane() as ctx:
        x, y = 540, 960; hh = CH / 2
        ta, tb = c.w("cut", "cut"), c.stage.starts[3] - 0.15; q = prog(t, ta, tb) * (2 * N - 1)
        opened = ease(prog(t, c.t0, c.t0 + 0.35)) if snip else 0.0; fy = lerp(1, -1, fold); ctx.save(); ctx.translate(x, y); ctx.scale(1.18, 1.18)
        ctx.rectangle(-CW / 2 + 12, -hh + 16 if not fold > 0.5 or snip else 16, CW, CH if snip or fold < 0.5 else hh); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
        def slits(sign_all):
            for i in range(2 * N - 1):                                      # slot i: from the fold (even) or from the edge (odd)
                k = clamp(q - i); xx = -CW / 2 + (i + 1) * STEP
                if k > 0:
                    L = (hh - LEAVE) * k
                    for sg in ((1, -1) if sign_all else (1,)):
                        yield (xx, 0, xx, sg * L) if i % 2 == 0 else (xx, sg * hh, xx, sg * (hh - L))
        ctx.save(); ctx.rectangle(-CW, 0, 2 * CW, CH); ctx.clip(); S.layer(ctx, "card", _art, -CW / 2, -hh, CW, CH, res=2.0); ctx.restore()
        yy = 1.0 if not snip else opened
        if not snip and fold < 0.999 or snip:                               # upper half: folding down over the lower one, or open again
            sc = fy if not snip else lerp(-1, 1, opened)
            ctx.save(); ctx.scale(1, max(0.02, abs(sc)) * (1 if sc > 0 else -1)); ctx.rectangle(-CW, -CH, 2 * CW, CH); ctx.clip()
            if sc > 0:
                S.layer(ctx, "card", _art, -CW / 2, -hh, CW, CH, res=2.0)
            else:
                ctx.rectangle(-CW / 2, -hh, CW, hh); ctx.set_source_rgb(0.96, 0.95, 0.92); ctx.fill()
            ctx.restore()
        if not snip and fold >= 0.999:
            ctx.rectangle(-CW / 2, 0, CW, hh); ctx.set_source_rgb(0.96, 0.95, 0.92); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        for x0, y0, x1, y1 in slits(snip and opened > 0.5):
            for lw, col in ((11, INK), (5, (0.10, 0.42, 0.48))):
                ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_line_cap(1); ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.stroke()
        if not snip:
            ctx.move_to(-CW / 2 - 40, 0); ctx.line_to(CW / 2 + 40, 0); ctx.set_dash([22, 16]); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(8); ctx.stroke(); ctx.set_dash([])
            i = min(2 * N - 2, int(q)); k = clamp(q - i); xx = -CW / 2 + (i + 1) * STEP
            if 0 < q < 2 * N - 1:
                scissors(ctx, xx, (hh - LEAVE) * k if i % 2 == 0 else hh - (hh - LEAVE) * k, math.pi / 2 * (1 if i % 2 == 0 else -1), t, 1.0)
        else:
            k = ease(prog(t, c.w("snip", "snip"), c.w("snip", "ends") - 0.1)); a, b = -CW / 2 + STEP, CW / 2 - STEP; xx = lerp(a, b, k)
            for lw, col in ((13, INK), (6, (0.10, 0.42, 0.48))):
                ctx.move_to(a, 0); ctx.line_to(xx, 0); ctx.set_line_cap(1); ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.stroke()
            if k < 1:
                scissors(ctx, xx, 0, 0, t, 1.0)
            kk = c.on("snip", "both")
            for sg in (-1, 1):
                B.red_circle(ctx, sg * (CW / 2 - STEP / 2), 0, 46, 80, t, min(1, kk), min(1, kk))
        ctx.restore()
        if not snip:
            S.tag(ctx, "fold", 170, 620, 200, 955, c.on("cut", "fold", -0.1), size=60, bg=YELLOW)


N5 = Actor("noodle", [(None, dict(x=540, y=1450, s=0.62, mood="shocked", pose="up", look=(0, 0))), (("ring", "giant"), dict(x=540, y=1640, s=1.05, mood="happy", glide=0.6))])
def s_ring(c, t):
    Z.room(c, blur=14)
    k = ease_out_back(prog(t, c.t0 + 0.05, c.t0 + 0.75), 1.1); front = t > c.w("ring", "giant") + 0.3
    with c.plane() as ctx:
        S.glow(ctx, 540, 1080, 700, (1, 0.8, 0.4), 0.35 * min(1, k))
        if not front:
            N5.draw(c, t)
        ring(ctx, max(0, k), 540, 1090, 480)
        if front:
            N5.draw(c, t)

P6 = Actor("pip", [(None, dict(x=540, y=1570, s=1.25, mood="deadpan", pose="present", look=(0, 0))), (("why", "way"), dict(mood="smug", pose="up"))])
def s_why(c, t):
    Z.room(c, blur=12)
    k = c.w("why", "way"); q = prog(t, k - 0.2, k + 0.7)
    with c.plane() as ctx:
        card(ctx, 540, 640, 0.72); P = [(540 - 0.36 * CW, 640 - 0.36 * CH), (540 + 0.36 * CW, 640 - 0.36 * CH), (540 + 0.36 * CW, 640 + 0.36 * CH), (540 - 0.36 * CW, 640 + 0.36 * CH)]
        ctx.move_to(*P[0]); [ctx.line_to(*p) for p in P[1:]]; ctx.close_path(); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(13); ctx.stroke()
        if q > 0:                                                          # the real edge lengths: 2(w+h) before, about 2(w + 2N h) after
            short, long_ = 2 * (CW + CH), 2 * (CW + CH) + 2 * ((2 * N - 1) * 2 * (CH / 2 - LEAVE)) + 2 * (CW - 2 * STEP); r = long_ / short
            for y, L, col in ((960, 900 / r, YELLOW), (1070, 900 * ease_out(q), D.CORAL)):
                D.rrect(ctx, 90, y, max(30, L), 62, 31); D.fill_stroke(ctx, col, lw=8)
            D.text(ctx, "edge before", 90 + 900 / r + 30, 991, 48, WHITE, INK, sw=14, align="left")
            if q > 0.7:
                D.text(ctx, "edge after", 540, 1101, 52, WHITE, INK, sw=14)
        P6.draw(c, t)

N7 = Actor("noodle", [(None, dict(x=360, y=1640, s=1.2, mood="smug", pose="point_r", look=(0.9, -0.5))), (("loop", "receipt"), dict(mood="happy", pose="up"))])
def s_loop(c, t):
    Z.room(c)
    with c.plane() as ctx:
        N7.draw(c, t); k = c.on("loop", 0.1); ctx.save(); ctx.translate(800, 1000); ctx.rotate(0.06 + 0.05 * math.sin(t * 6)); ctx.scale(max(0.05, k), max(0.05, k))
        ctx.move_to(-110, -260); ctx.line_to(110, -260); ctx.line_to(110, 250)
        for i in range(11):
            ctx.line_to(110 - i * 22, 250 + (18 if i % 2 else 0))
        ctx.close_path(); D.fill_stroke(ctx, (0.99, 0.99, 0.97), lw=8); D.text(ctx, "RECEIPT", 0, -210, 42, INK)
        for i in range(8):
            ctx.rectangle(-84, -160 + i * 42, 90 + (i * 37) % 40, 11); ctx.rectangle(50, -160 + i * 42, 36, 11)
        ctx.set_source_rgba(*INK, 0.45); ctx.fill(); ctx.restore()


STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1080), (1.14, 600, 1130))),
    Shot(("no", -0.08), s_no, ((0.98, 540, 1120), (1.12, 540, 1200))),
    Shot(("cut", -0.08), s_cut, ((1.0, 540, 1000), (1.06, 540, 1010)), "zoom"),
    Shot(("snip", -0.08), s_cut, ((1.06, 540, 1010), (0.98, 540, 1000)), "cut"),
    Shot(("ring", -0.12), s_ring, ((1.15, 540, 1120), (0.95, 540, 1050)), "iris"),
    Shot(("why", -0.08), s_why, ((1.0, 540, 1030), (1.05, 540, 1060)), "up"),
    Shot(("loop", -0.08), s_loop, ((1.0, 540, 1100), (1.1, 560, 1130)), "left"),
], cap_y=1560, beats=[("no", "face"), ("cut", "cut"), ("cut", "edge"), ("snip", "both"), ("ring", "giant"), ("why", "way")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
