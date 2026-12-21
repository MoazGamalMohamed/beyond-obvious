"""BO-145 (Sun Apr 18 2027): you can hear whether water is hot or cold.

Claim: in listening tests most people can tell hot from cold water by the sound of pouring. Measurements: hot pouring has more low and
less high frequency sound. One idea, not settled: hot water traps bigger bubbles, and a bigger bubble rings at a lower note.
The two pouring sounds here are RE-CREATED from ringing bubbles (Minnaert notes: about 1.5-3 kHz for 1-2 mm bubbles, 300-600 Hz for
5-10 mm ones), exactly the ranges in the paper, and labelled as re-created on screen.
Sources: X. Bi, D. Su & Q. Zhou, arXiv:2403.14740 (2024) (read); C. Velasco et al., "The sound of temperature", J. Sensory Studies 28,
335 (2013); NPR, "You can hear the difference between hot and cold water" (read).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import bo_nb as B
import bo_stage as S, bo_sets as Z, bo_props as P
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-145", hook="CLOSE YOUR EYES.\nHOT OR *COLD?*", hook_out=2.3, hook_y=250, bpm=92, peak="howd", clean_audio=True,
            next_tease="How long should an eyelash be?")
PA, PB = 1.75, 1.75                                           # length of each pouring sound
SCRIPT = [
    ("pip", "Close your eyes. Cup one.", {"id": "claim"}),
    ("pip", "Now cup two.", {"id": "two", "gap": PA + 0.25}),
    ("pip", "So, which one was hot?", {"id": "ask", "gap": PB + 0.2}),
    ("noodle", "Two! Wait. How did I know that?!", {"id": "howd", "gap": 0.6}),
    ("pip", "Most people can tell. They just don't know they can.", {"id": "most"}),
    ("pip", "Cold water sounds bright and splashy. Hot water sounds deeper, duller.", {"id": "sound"}),
    ("pip", "One idea: hot water makes bigger bubbles, and big bubbles ring lower.", {"id": "bubble"}),
    ("pip", "You've heard thousands of showers and cups of tea. Your brain took notes.", {"id": "notes"}),
    ("noodle", "Shh. My shower is still cold. I can hear it.", {"id": "loop"}),
]
SFX = [("howd", "ding_hi", 0.1), ("most", "pop"), ("sound", "whoosh", -0.1), ("bubble", "whoosh", -0.1), ("notes", "whoosh", -0.1), ("loop", "pop")]
CO, HO = (0.30, 0.68, 1.0), (1.0, 0.45, 0.22)


def pour(sr, dur, f0, f1, rate, seed):
    """Pouring rebuilt from bubbles: each one is a short ringing note that rises slightly as it closes."""
    r = np.random.default_rng(seed); n = int(dur * sr); out = np.zeros(n + sr // 3, np.float32)
    for t0 in np.sort(r.uniform(0.0, dur, int(rate * dur))):
        f = np.exp(r.uniform(np.log(f0), np.log(f1))); L = 26.0 / f + 0.012; m = int(min(0.28, 5 * L) * sr); t = np.arange(m) / sr; a = r.uniform(0.25, 1.0) ** 1.5 * np.minimum(1, t / 0.0015) * np.exp(-t / L); i = int(t0 * sr); out[i:i + m] += (a * np.sin(TAU * f * t * (1 + 1.2 * t))).astype(np.float32)[: len(out) - i]
    e = np.ones(len(out), np.float32); q = int(0.08 * sr); e[:q] = np.linspace(0, 1, q); w = int(0.25 * sr); e[n - w:n] = np.linspace(1, 0, w); e[n:] = 0; out *= e
    return out / np.sqrt(np.mean(out[:n] ** 2)) * 0.62

def sounds(tl, sr):
    a = tl.e("claim") + 0.12; b = tl.e("two") + 0.12
    return [(a, pour(sr, PA, 1500, 3000, 120, 3), 0.32), (b, pour(sr, PB, 300, 600, 60, 5), 0.32)]


def dark(c, blur=9):
    Z.room(c, blur=blur, floor=1440, wall=((0.13, 0.10, 0.30), (0.26, 0.16, 0.42)), night=True, tag="hush")

def kettle(ctx, x, y, s, rot, col=(0.55, 0.50, 0.75)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    P.path(ctx, "M -130 -120 L -250 -190 L -262 -150 L -140 -40 Z"); P.ink(ctx, tuple(k * 0.8 for k in col), 11); ctx.new_path(); ctx.arc(0, -150, 150, math.pi * 1.05, math.pi * 1.95); ctx.set_source_rgb(*INK); ctx.set_line_width(48); ctx.stroke_preserve(); ctx.set_source_rgb(0.25, 0.22, 0.36); ctx.set_line_width(28); ctx.stroke()
    P.path(ctx, "M -120 -170 C -170 -120 -170 60 -120 90 L 120 90 C 170 60 170 -120 120 -170 Z"); P.ink(ctx, lin(-150, 0, 150, 0, (0, tuple(k * 0.7 for k in col)), (0.35, tuple(min(1, k + 0.25) for k in col)), (1, tuple(k * 0.6 for k in col))), 12); P.oval(ctx, 0, -172, 112, 26, tuple(min(1, k + 0.1) for k in col), 10); P.oval(ctx, 0, -205, 20, 20, col, 8); ctx.restore()
def cup(ctx, x, y, s, lvl, col, t, name=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); S.shadow(ctx, 0, 8, 170, 22, 0.4); ctx.new_path(); ctx.arc(128, -120, 62, -1.4, 1.5); ctx.set_source_rgb(*INK); ctx.set_line_width(44); ctx.stroke_preserve(); ctx.set_source_rgb(0.95, 0.93, 0.98); ctx.set_line_width(24); ctx.stroke()
    P.path(ctx, "M -130 -230 L -110 -30 C -100 0 100 0 110 -30 L 130 -230 Z"); P.ink(ctx, lin(-130, 0, 130, 0, (0, (0.70, 0.68, 0.82)), (0.35, WHITE), (1, (0.66, 0.64, 0.80))), 11); P.oval(ctx, 0, -230, 130, 24, tuple(k * 0.5 for k in col), 10)
    if lvl > 0:
        ctx.save(); P.oval(ctx, 0, -230, 124, 20); ctx.clip(); P.oval(ctx, 0, -214 - 10 * lvl, 118, 20, tuple(col), 0); ctx.restore()
    if name:
        D.text(ctx, name, 0, -115, 110, INK)
    ctx.restore()
def stream(ctx, x, y0, y1, k, t, col):
    if k > 0:
        ye = lerp(y0, y1, k); P.path(ctx, f"M {x - 16} {y0} C {x - 12 + 3 * math.sin(t * 30)} {(y0 + ye) / 2} {x - 10} {ye} {x - 10} {ye} L {x + 10} {ye} C {x + 10} {ye} {x + 12 + 3 * math.sin(t * 27)} {(y0 + ye) / 2} {x + 16} {y0} Z"); P.ink(ctx, col, 6)
def waves(ctx, x, y, t, n, col, amp, wl):
    for sd in (-1, 1):
        for i in range(3):
            q = (t * 1.2 + i / 3) % 1; xx = x + sd * (170 + 210 * q); P.line(ctx, [(xx + sd * amp * math.sin(j / wl * TAU / 4 - t * 20), y - 110 + j * 10) for j in range(23)], 10, (*col, 1 - q))

BLIND = (0.93, 0.28, 0.42)
def blindfold(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); P.path(ctx, "M -146 -222 C -70 -240 70 -240 146 -222 L 150 -150 C 70 -166 -70 -166 -150 -150 Z"); P.ink(ctx, BLIND, 8); P.path(ctx, "M 140 -196 L 214 -240 L 206 -186 L 226 -140 L 142 -172 Z"); P.ink(ctx, BLIND, 7); ctx.restore()
def quiz(c, t, i, start, dur, mood="neutral"):
    """Mystery kettle: both pours look the same, only the sound differs."""
    dark(c); on = start <= t < start + dur; x = 740; k = ease(prog(t, start - 0.35, start - 0.05)) * (1 - ease(prog(t, start + dur, start + dur + 0.25))); grey = (0.78, 0.76, 0.92)
    with c.plane() as ctx:
        n = c.tl.mouth("noodle", t); D.noodle(ctx, 260, 1500, s=1.2, t=t, mouth=n, mood=mood, look=(0, 0), pose="chin" if on else "rest"); blindfold(ctx, 260, 1500, 1.2)
        if on:
            stream(ctx, x - 4, 860, 1262, prog(t, start, start + 0.12), t, grey); waves(ctx, x, 1330, t, 3, WHITE, 9, 6)
        cup(ctx, x, 1500, 1.05, prog(t, start, start + dur), grey, t, str(i)); kettle(ctx, x + 195, 860, 0.8, -0.62 * k)
        if on:
            P.say(ctx, "re-created sound", 740, 560, 1, 44)
def s_claim(c, t):
    quiz(c, t, 1, c.tl.e("claim") + 0.12, PA)
def s_two(c, t):
    quiz(c, t, 2, c.tl.e("two") + 0.12, PB)
def s_ask(c, t):
    dark(c); k = c.on("ask", "hot"); g = (0.78, 0.76, 0.92)
    with c.plane() as ctx:
        for x, n in ((290, "1"), (790, "2")):
            cup(ctx, x, 1320, 1.35, 1, g, t, n); P.shout(ctx, "?", x, 850, k, 190, YELLOW, 0.1 * math.sin(t * 5 + x))
N4 = Actor("noodle", [(None, dict(x=300, y=1500, s=1.45, mood="happy", pose="point_r", look=(0.8, -0.2))), (("howd", "wait"), dict(mood="shocked", pose="up", look=(0, 0)))])
def steam(ctx, x, y, t, a=1.0):
    for i in range(3):
        P.line(ctx, [(x + (i - 1) * 60 + 16 * math.sin(j * 0.7 - t * 5 + i), y - j * 22) for j in range(9)], 15, (1, 1, 1, 0.75 * a))
def s_howd(c, t):
    dark(c)
    with c.plane() as ctx:
        S.glow(ctx, 790, 1300, 420, HO, 0.6); steam(ctx, 790, 1160, t); cup(ctx, 790, 1490, 1.3, 1, HO, t, "2"); N4.draw(c, t); P.say(ctx, "hot!", 790, 860, c.on("howd", 0.1), 92, YELLOW, -0.05)
P5 = Actor("pip", [(None, dict(x=540, y=1500, s=1.5, mood="smug", pose="shrug", look=(0, 0)))])
def s_most(c, t):
    """A row of listeners: most hands go up."""
    dark(c, 14); a = c.w("most", "tell")
    with c.plane() as ctx:
        for j in range(3):
            for i in range(5):
                n = j * 5 + i; up = n not in (3, 9) and t > a - 0.1 + 0.03 * ((n * 7) % 15); x, y = 140 + i * 200, 640 + j * 250; D.noodle(ctx, x, y, s=0.52, t=t + n, mouth=0, mood="happy" if up else "neutral", look=(0, 0), pose=((-40, 60), (60, -120)) if up else "rest", color=((1.0, 0.71, 0.15), (0.95, 0.52, 0.52), (0.55, 0.80, 0.45), (0.55, 0.65, 0.98), (0.90, 0.62, 0.95))[(n * 3) % 5])
        P5.draw(c, t)
def bars(ctx, x, y, w, col, peak, t, k):
    """Loudness of each pitch, low on the left; moving like a meter around the measured balance."""
    for i in range(12):
        u = i / 11; h = (90 + 330 * math.exp(-((u - peak) / 0.26) ** 2) * (0.85 + 0.15 * math.sin(t * 14 + i * 1.7))) * k; D.rrect(ctx, x + i * w / 12, y - h, w / 12 - 10, h, 12); P.ink(ctx, lin(0, y - h, 0, y, (0, col), (1, tuple(q * 0.6 for q in col))), 6)
def s_sound(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.12, 0.09, 0.28)), (1, (0.05, 0.03, 0.14)))); ctx.fill(); a, b = ease_out(prog(t, c.w("sound", "cold"), c.w("sound", "cold") + 0.5)), ease_out(prog(t, c.w("sound", "hot"), c.w("sound", "hot") + 0.5))
    with c.plane() as ctx:
        for y, col, pk, k, nm, w, tag in ((690, CO, 0.80, a, "cold", "bright", "more high notes"), (1370, HO, 0.20, b, "hot", "deeper", "more low notes")):
            P.line(ctx, [(130, y + 8), (950, y + 8)], 10, WHITE)
            if k > 0:
                bars(ctx, 150, y, 800, col, pk, t, k)
            P.say(ctx, nm, 240, y - 480, min(1, k * 1.2), 80, tuple(min(1, q + 0.3) for q in col)); P.say(ctx, tag, 660, y - 480, c.on("sound", w), 60, YELLOW); D.text(ctx, "low", 190, y + 60, 50, WHITE); D.text(ctx, "high", 890, y + 60, 50, WHITE)
def s_bubble(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W / 2, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.35, 0.76, 1.0)), (1, (0.06, 0.32, 0.68)))); ctx.fill(); ctx.rectangle(W / 2, 0, W / 2, H); ctx.set_source(lin(0, 0, 0, H, (0, (1.0, 0.66, 0.38)), (1, (0.75, 0.22, 0.14)))); ctx.fill(); r = S.rng(31); big = ease_out(prog(t, c.w("bubble", "bigger") - 0.2, c.w("bubble", "bigger") + 0.3))
    with c.plane() as ctx:
        for i in range(34):
            q = (t * (0.35 + 0.3 * r.random()) + r.random()) % 1; x = r.uniform(30, 510); P.oval(ctx, x + 8 * math.sin(t * 6 + i), 1500 - 1150 * q, 20, 20); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(5); ctx.stroke()
        for i in range(9):
            q = (t * (0.22 + 0.2 * r.random()) + r.random()) % 1; x = r.uniform(630, 990); rr = (24 + 56 * big) * r.uniform(0.85, 1.15); P.oval(ctx, x + 10 * math.sin(t * 4 + i), 1500 - 1150 * q, rr * (1 + 0.07 * math.sin(t * 16 + i)), rr * (1 - 0.07 * math.sin(t * 16 + i))); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(8); ctx.stroke()
        P.line(ctx, [(540, -100), (540, 2100)], 12); P.say(ctx, "cold", 270, 330, 1, 86); P.say(ctx, "hot", 810, 330, 1, 86); k = c.on("bubble", "ring"); P.say(ctx, "ting!", 270, 960, k, 96, (0.75, 0.93, 1), 0.06 * math.sin(t * 20)); P.say(ctx, "bong", 810, 960, k, 110, YELLOW, 0.05 * math.sin(t * 9))
        P.say(ctx, "one idea", 540, 200, c.on("bubble", 0.1), 56, YELLOW)
def s_notes(c, t):
    ctx = c.ctx; ctx.rectangle(0, 0, W, H); ctx.set_source(lin(0, 0, 0, H, (0, (0.20, 0.52, 0.55)), (1, (0.06, 0.20, 0.30)))); ctx.fill()
    with c.plane() as ctx:
        P.brain(ctx, 540, 720, t, 0.4, 1.05)
        for sd in (-1, 1):
            P.eye(ctx, 540 + sd * 100, 740, 56, (0.1, 0.8), (0.45, 0.30, 0.18), 0.4)
        ctx.save(); ctx.translate(520, 1220); ctx.rotate(-0.04); D.rrect(ctx, -290, -190, 580, 420, 16); D.fill_stroke(ctx, (1, 0.98, 0.88), lw=11); P.line(ctx, [(-200, -186), (-200, 226)], 5, (0.95, 0.40, 0.40))
        for i, (w, s_, col) in enumerate((("showers", "splashy = cold", CO), ("tea", "dull = hot", HO))):
            k = prog(t, c.w("notes", w), c.w("notes", w) + 0.6); y = -90 + i * 150; D.text(ctx, s_[: int(len(s_) * k + 0.5)], -170, y, 66, tuple(q * 0.75 for q in col), align="left"); P.line(ctx, [(-280, y + 50), (280, y + 50)], 4, (0.60, 0.72, 0.88))
        ctx.restore(); j = 18 * math.sin(t * 26); ctx.save(); ctx.translate(830 + j, 1330); ctx.rotate(0.6); D.rrect(ctx, -20, -250, 40, 230, 8); D.fill_stroke(ctx, GOLD, lw=9); P.path(ctx, "M -20 -22 L 20 -22 L 0 22 Z"); P.ink(ctx, (0.95, 0.85, 0.70), 8); ctx.restore()
N9 = Actor("noodle", [(None, dict(x=330, y=1550, s=1.45, mood="worried", pose=((-40, 60), (30, -80)), look=(0.8, -0.7)))])
def s_loop(c, t):
    Z.bathroom(c, blur=7, floor=1500, tint=(0.52, 0.60, 0.88), tag="nightbath")
    with c.plane() as ctx:
        P.line(ctx, [(1200, 420), (860, 420), (820, 520)], 34, (0.80, 0.83, 0.92), 9); P.path(ctx, "M 720 600 L 780 510 L 860 510 L 920 600 Z"); P.ink(ctx, (0.80, 0.83, 0.92), 10); r = S.rng(3)
        for i in range(34):
            q = (t * 1.9 + r.random()) % 1; x = r.uniform(-90, 90); P.line(ctx, [(820 + x * (1 + 0.5 * q), 610 + 880 * q), (820 + x * (1 + 0.5 * q) + x * 0.03, 660 + 880 * q)], 8, (0.75, 0.92, 1, 0.95))
        N9.draw(c, t); waves(ctx, 820, 1400, t, 3, WHITE, 9, 6)

STAGE = Stage([
    Shot(None, s_claim, ((1.0, 540, 1080), (1.1, 580, 1130))),
    Shot(("two", -0.08), s_two, ((1.0, 540, 1080), (1.1, 580, 1130)), "left"),
    Shot(("ask", -0.08), s_ask, ((1.0, 540, 1020), (1.06, 540, 1040)), "iris"),
    Shot(("howd", -0.1), s_howd, ((1.0, 540, 1080), (1.08, 540, 1110))),
    Shot(("most", -0.08), s_most, ((1.0, 540, 1000), (1.04, 540, 1000)), "up"),
    Shot(("sound", -0.08), s_sound, ((1.0, 540, 900), (1.0, 540, 900)), "zoom"),
    Shot(("bubble", -0.08), s_bubble, ((1.0, 540, 940), (1.0, 540, 940)), "down"),
    Shot(("notes", -0.08), s_notes, ((1.0, 540, 940), (1.05, 540, 960)), "left"),
    Shot(("loop", -0.08), s_loop, ((1.0, 540, 1050), (1.08, 520, 1110)), "iris"),
], cap_y=1660, shakes=[], beats=[("claim", 1.1), ("claim", 2.2), ("two", 0.9), ("two", 2.0), ("ask", "hot"), ("howd", "wait"), ("most", "tell"), ("sound", "bright"), ("sound", "hot"), ("sound", "deeper"), ("bubble", "bigger"), ("bubble", "ring"), ("notes", "showers"), ("notes", "tea"), ("notes", "brain"), ("loop", "cold")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
