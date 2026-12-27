"""BO-150 (Fri Apr 23 2027), try it: count the letter F.

Our own sentence: FIVE OF THE BEST / FACTS OF ALL / COME FROM / YEARS OF FUN. It holds 7 F's: five, of, facts, of, from, of, fun (checked in
code). Many people miss the F in "of": skilled readers take in short, very common words whole, and its F is said like a V.
Sources: A. F. Healy, "Detection errors on the word THE", J. Exp. Psychol. HPP 2, 235 (1976); R. M. Schindler, "The effect of prose
context on visual search for letters", Memory & Cognition 6, 124 (1978).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

LINES = ["FIVE OF THE", "BEST FACTS OF ALL", "COME FROM", "YEARS OF FUN"]; TXT = " ".join(LINES); NF = TXT.count("F"); assert NF == 7
META = dict(id="BO-150", hook="COUNT THE *F's*", hook_out=3.0, hook_y=210, hook_size=130, bpm=120, peak="seven", clean_audio=True,
            next_tease="There's a puddle on the road. Or is there?")
GAP = 5.0
SCRIPT = [
    ("pip", "Count the F's. Five seconds.", {"id": "claim"}),
    ("noodle", "Four! Easy!", {"id": "four", "gap": GAP + 0.3}),
    ("pip", "There are seven.", {"id": "seven"}),
    ("noodle", "What?! Where?", {"id": "what"}),
    ("pip", "You skipped the word of. Three times.", {"id": "of"}),
    ("pip", "Its F sounds like a V. And your brain swallows tiny words whole.", {"id": "why"}),
    ("noodle", "Count them again!", {"id": "loop"}),
]
SFX = [("claim", "pop"), ("four", "pop"), ("seven", "ding_hi", 0.1), ("what", "pop"), ("of", "whoosh", -0.1), ("why", "whoosh", -0.1), ("loop", "pop")] + [("four", "pop", -GAP - 0.1 + i) for i in range(5)]
PAPER = ((0.99, 0.95, 0.84), (0.93, 0.84, 0.66))


def card(c, size=128, y0=520, dy=170, hi=lambda i, w, k: None, tint=1.0):
    """The sentence on a pinned card; hi(line, word, f-index) -> (colour, scale) for that F's highlight ring."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.86, 0.20, 0.24)), (1, (0.52, 0.06, 0.16)))); ctx.fill()
    with c.plane() as ctx:
        for i in range(-2, 9):
            for j in range(-2, 15):
                D.text(ctx, "F", 60 + i * 160 + (j % 2) * 80, 60 + j * 150, 90, (1, 1, 1), INK, alpha=0.05)
        ctx.save(); ctx.translate(540, y0 + 1.5 * dy); ctx.rotate(-0.015); S.shadow(ctx, 10, 2 * dy + 110, 500, 50, 0.4); D.rrect(ctx, -485, -2 * dy - 70, 970, 4 * dy + 140, 26); ctx.set_source(lin(0, -400, 0, 400, (0, PAPER[0]), (1, PAPER[1]))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        for ring in (True, False):            # all rings first, then every letter on top of them
          n = 0
          for i, l in enumerate(LINES):
            y = (i - 1.5) * dy; D.font(ctx, size); s = min(1.0, 890 / D.text_w(ctx, l)); sz = size * s; D.font(ctx, sz); x = -D.text_w(ctx, l) / 2; words = l.split(" ")
            for w in words:
                for ch in w:
                    D.font(ctx, sz); ww = D.text_w(ctx, ch); col = INK
                    if ch == "F":
                        h = hi(i, w, n); n += 1
                        if ring and h and h[1] > 0.05:
                            P.oval(ctx, x + ww / 2, y, sz * 0.52 * h[1], sz * 0.60 * h[1], h[0], 9)
                    if not ring:
                        D.text(ctx, ch, x, y, sz, col, align="left")
                    x += ww
                D.font(ctx, sz); x += D.text_w(ctx, " ")
        P.oval(ctx, 0, -2 * dy - 66, 30, 30, (0.98, 0.80, 0.20), 9); ctx.restore()

P1 = Actor("pip", [(None, dict(x=230, y=1640, s=0.95, mood="smug", pose="up", look=(0.4, -0.9)))])
def s_claim(c, t):
    card(c); t0 = c.tl.s("four") - GAP - 0.1; k = prog(t, t0, t0 + GAP)
    with c.plane() as ctx:
        P1.draw(c, t); x, y = 640, 1440
        ctx.save(); ctx.translate(x, y); s = 1 + 0.06 * math.exp(-((t - t0) % 1) * 6) * (0 < k < 1); ctx.scale(s, s); P.oval(ctx, 0, 0, 128, 128, WHITE, 14); ctx.move_to(0, 0); ctx.arc(0, 0, 108, -math.pi / 2, -math.pi / 2 + TAU * max(0.001, 1 - k)); ctx.close_path(); ctx.set_source_rgb(1, 0.82, 0.25); ctx.fill(); D.text(ctx, str(max(0, math.ceil(GAP * (1 - k) - 1e-6))), 0, 0, 150, INK, WHITE, sw=22); ctx.restore()
N2 = Actor("noodle", [(None, dict(x=540, y=1560, s=1.7, mood="smug", pose=((-60, 20), (70, -110)), look=(0, 0)))])
def s_four(c, t):
    Z.solid(c, (0.98, 0.72, 0.22), (0.90, 0.40, 0.12), WHITE)
    with c.plane() as ctx:
        N2.draw(c, t); P.shout(ctx, "4", 800, 780, c.on("four", 0.05), 330, WHITE, 0.08)
def s_seven(c, t):
    a = c.w("seven", "seven") - 0.35
    card(c, hi=lambda i, w, n: ((1.0, 0.80, 0.18), ease_out_back(prog(t, a + n * 0.09, a + n * 0.09 + 0.22))))
    with c.plane() as ctx:
        P.shout(ctx, "7", 540, 1430, c.on("seven", "seven"), 300, YELLOW)
N4 = Actor("noodle", [(None, dict(x=540, y=1560, s=1.9, mood="shocked", pose="up", look=(0, 0)))])
def s_what(c, t):
    Z.solid(c, (0.98, 0.72, 0.22), (0.90, 0.40, 0.12), WHITE)
    with c.plane():
        N4.draw(c, t)
def s_of(c, t):
    order = {1: 0, 3: 1, 5: 2}; a = c.w("of", "three") - 0.1
    def hi(i, w, n):
        if w != "OF":
            return (1.0, 0.88, 0.55), 0.7
        return (0.35, 0.92, 0.80), 1.25 * ease_out_back(prog(t, c.w("of", "of") + order[n] * 0.3, c.w("of", "of") + order[n] * 0.3 + 0.25)) * (1 + 0.05 * math.sin(t * 14))
    card(c, hi=hi)
    with c.plane() as ctx:
        P.say(ctx, "3 times", 540, 1420, c.on("of", "three"), 110, (0.45, 0.97, 0.88))
def s_why(c, t):
    """The brain eats the little word whole."""
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.30, 0.10, 0.36)), (1, (0.12, 0.03, 0.18)))); ctx.fill(); sw = c.w("why", "swallows"); k = ease(prog(t, sw - 0.1, sw + 0.35)); op = ease_out(prog(t, c.w("why", "brain") - 0.1, c.w("why", "brain") + 0.2)) * (1 - prog(t, sw + 0.3, sw + 0.42))
    with c.plane() as ctx:
        P.brain(ctx, 540, 640, t, 0.5, 1.15)
        for sd in (-1, 1):
            P.eye(ctx, 540 + sd * 110, 610, 60, (0, 0.7 * (1 - k)), (0.45, 0.30, 0.18), 0.4, 0.6 * (t > sw + 0.3))
        P.oval(ctx, 540, 800, 150, 24 + 84 * op, (0.35, 0.04, 0.12), 13)
        if op > 0.3:
            for i in range(5):
                P.path(ctx, f"M {440 + i * 42} {800 - 84 * op + 10} L {478 + i * 42} {800 - 84 * op + 10} L {474 + i * 42} {800 - 84 * op + 44} L {444 + i * 42} {800 - 84 * op + 44} Z"); P.ink(ctx, WHITE, 5)
        s = lerp(1, 0.25, k); y = lerp(1240, 806, k); q = c.on("why", "v")
        if t < sw + 0.36:
            ctx.save(); ctx.translate(540, y); ctx.scale(s, s); D.rrect(ctx, -210, -130, 420, 260, 34); D.fill_stroke(ctx, PAPER[0], lw=12); D.text(ctx, "OF", 0, 0, 210, INK); ctx.restore()
        if q > 0.05 and t < sw:
            P.say(ctx, "sounds like \"ov\"", 540, 1420, q, 78, YELLOW)
        P.say(ctx, "gulp", 540, 1180, ease_out_back(prog(t, sw + 0.4, sw + 0.7)), 120, YELLOW, -0.05)
def s_loop(c, t):
    card(c)
    with c.plane():
        N7.draw(c, t)
N7 = Actor("noodle", [(None, dict(x=540, y=1580, s=1.0, mood="angry", pose="up", look=(0, -0.9)))])

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 940), (1.0, 540, 940))),
    Shot(("four", -0.06), s_four, ((1.0, 540, 1050), (1.08, 540, 1100))),
    Shot(("seven", -0.08), s_seven, ((1.0, 540, 940), (1.03, 540, 940)), "zoom"),
    Shot(("what", -0.06), s_what, ((1.0, 540, 1050), (1.1, 540, 1110))),
    Shot(("of", -0.08), s_of, ((1.0, 540, 940), (1.03, 540, 940)), "left"),
    Shot(("why", -0.08), s_why, ((1.0, 540, 900), (1.05, 540, 880)), "up"),
    Shot(("loop", -0.08), s_loop, ((1.03, 540, 940), (1.0, 540, 940)), "iris"),
], cap_y=1720, shakes=[(("seven", "seven"), 0.35, 16)], beats=[("four", -GAP - 0.1 + i) for i in range(5)] + [("seven", "seven"), ("of", "of"), ("of", "three"), ("why", "v"), ("why", "brain"), ("why", "swallows")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
