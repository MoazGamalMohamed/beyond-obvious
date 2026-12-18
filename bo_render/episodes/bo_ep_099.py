"""BO-099 (Wed Mar 3 2027): a kettle gets loud, then goes quiet just before it boils (collapsing vapour bubbles).

Claim: the roar of a heating kettle is bubbles collapsing; the hush means it's nearly boiling.
Reason: vapour bubbles nucleate on the hot element/base and rise into cooler water above, where the vapour condenses
and the bubble collapses abruptly; thousands of collapses per second make the hiss/roar (peaking well before 100 C).
As the whole column approaches 100 C the bubbles no longer collapse, they rise to the surface intact and burst
gently, so the noise drops shortly before the full rolling boil.
Sources: Aljishi & Tatarkiewicz, Am. J. Phys. 59, 628 (1991), "Why does heating water in a kettle produce sound?";
Brennen, Cavitation and Bubble Dynamics (OUP, 1995) for collapse/propeller erosion.
Cover style: unfinished sentence + highlighted word, red arrow at the kettle (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-099", hook="WHY KETTLES GO\n*QUIET* AT THE END", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Ever noticed your kettle go quiet? 👇", cap_y=1330, cta_y=1200,
            next_tease="A skater spins faster with no push. How?")

SCRIPT = [
    ("noodle", "My kettle roars, then goes quiet right before it boils!", {"id": "claim"}),
    ("pip", "That roar is bubbles collapsing. The quiet means it's almost ready.", {"id": "fact"}),
    ("noodle", "Collapsing? I thought bubbles just pop at the top.", {"id": "shock"}),
    ("pip", "Listen next time. A loud hiss first, then a hush, then the bubbling boil.", {"id": "test"}),
    ("pip", "Steam bubbles form on the hot bottom and rise into cooler water above.", {"id": "build"}),
    ("noodle", "And the cool water squashes them?", {"id": "ask"}),
    ("pip", "They collapse with a tiny snap, thousands every second. Once all the water is hot, they make it to the top, and the noise drops.", {"id": "slam"}),
    ("noodle", "The quiet is the kettle saying almost done!", {"id": "wow"}),
    ("pip", "Collapsing bubbles like these are called cavitation. They can even chew holes in ship propellers.", {"id": "why"}),
    ("noodle", "Wait. So the loudest part comes before it boils?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
STEEL = (0.78, 0.82, 0.88); HOT = (0.98, 0.55, 0.45); COOL = (0.55, 0.75, 0.98); TABLE = (0.98, 0.96, 0.92)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "collapsing"), s("fact") + 1.4), _wt(("test", "hush"), s("test") + 3.0),
            _wt(("slam", "snap"), s("slam") + 1.4), _wt(("slam", "drops"), s("slam") + 6.0),
            _wt(("why", "propellers"), s("why") + 4.6)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.24, 540, 560),
            (s("build"), 1.24, 540, 560),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 560),
            (s("wow"), 1.3, 540, 600),
            (s("why"), 1.24, 540, 560),
            (s("loop"), 1.45, 540, 1040),
            (tl.duration + 1, 1.5, 540, 1040)], tl, events(tl))


def cast(t, tl):
    s = tl.s
    if t < s("fact"):
        nm, npo = "happy", "point_r"
    elif t < s("shock"):
        nm, npo = "neutral", "chin"
    elif t < s("ask"):
        nm, npo = "shocked", "shrug"
    elif t < s("slam"):
        nm, npo = "neutral", "chin"
    elif t < s("why"):
        nm, npo = ("shocked", "up") if t < s("wow") else ("happy", "shrug")
    elif t < s("loop"):
        nm, npo = "neutral", "chin"
    else:
        nm, npo = "shocked", "point_r"
    pm, ppo = ("smug", "point_l") if s("fact") <= t < s("shock") or s("test") <= t < s("ask") or s("slam") <= t < s("loop") else ("deadpan", "hips")
    return {"n": dict(x=NX, s=NS, mood=nm, pose=npo), "p": dict(x=PX, s=PS, mood=pm, pose=ppo)}


def background(ctx, t, tl):
    D.vgrad(ctx, (0.92, 0.94, 0.98), (0.98, 0.98, 1.0), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.92, 0.93, 0.97); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.60, 0.64, 0.74); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 620, -2.4, t, L=95)


# ---- drawings -----------------------------------------------------------------------------------------
import random


def _card(ctx, a, bg=TABLE):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, bg, lw=8)


def kettle(ctx, t, hot, x=0, y=0, s=1.0):
    """Cut-away kettle. hot 0..1: 0 = top layer cool (bubbles collapse midway), 1 = all hot (bubbles reach the top)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    top, bot, w = -150, 220, 300
    # water: gradient hot bottom -> cool top (top warms with 'hot')
    import cairo
    g = cairo.LinearGradient(0, bot, 0, top)
    g.add_color_stop_rgb(0, *HOT)
    c2 = tuple(lerp(COOL[i], HOT[i], hot) for i in range(3))
    g.add_color_stop_rgb(1, *c2)
    ctx.rectangle(-w / 2, top + 30, w, bot - top - 30); ctx.set_source(g); ctx.fill()
    # bubbles
    r = random.Random(99)
    ytop = lerp(10, top + 40, hot)                                         # how high bubbles survive
    for i in range(26):
        x0 = r.uniform(-w / 2 + 25, w / 2 - 25); ph = (t * r.uniform(0.5, 0.9) + r.random()) % 1.0
        yb = lerp(bot - 15, ytop, ph)
        rad = 6 + 10 * ph * (1 if hot > 0.7 else (1 - ph))
        if ph > 0.92 and hot < 0.7:                                        # collapse snap
            for k in range(5):
                a = k * 2 * math.pi / 5
                ctx.move_to(x0 + 8 * math.cos(a), yb + 8 * math.sin(a)); ctx.line_to(x0 + 20 * math.cos(a), yb + 20 * math.sin(a))
            ctx.set_source_rgb(*WHITE); ctx.set_line_width(4); ctx.stroke()
            continue
        ctx.arc(x0, yb, rad, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill_preserve()
        ctx.set_source_rgba(0.30, 0.40, 0.60, 0.8); ctx.set_line_width(3); ctx.stroke()
    # body outline + spout + handle
    ctx.move_to(-w / 2, top); ctx.line_to(-w / 2, bot); ctx.line_to(w / 2, bot); ctx.line_to(w / 2, top)
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.set_line_join(1); ctx.stroke()
    ctx.move_to(w / 2, top + 60); ctx.line_to(w / 2 + 90, top - 20); ctx.set_line_width(18); ctx.stroke()
    ctx.move_to(-w / 2, top + 20); ctx.curve_to(-w / 2 - 110, top + 20, -w / 2 - 110, top + 180, -w / 2, top + 180)
    ctx.set_line_width(14); ctx.stroke()
    ctx.rectangle(-w / 2 - 10, bot, w + 20, 30); ctx.set_source_rgb(*RED); ctx.fill()     # heater base
    ctx.restore()


def kettle_card(ctx, t, tl, a, hot, label=None, lbg=YELLOW, tags=False):
    if a < 0.03:
        return
    _card(ctx, a)
    kettle(ctx, t, hot, 0, -20, 1.0)
    if tags:
        D.label(ctx, "HOT", 270, 150, size=34, fg=WHITE, bg=HOT)
        D.label(ctx, "COOLER" if hot < 0.7 else "HOT", 270, -120, size=34, fg=WHITE, bg=COOL if hot < 0.7 else HOT)
    if label:
        D.label(ctx, label, 0, 300, size=38, fg=INK if lbg == YELLOW else WHITE, bg=lbg)
    ctx.restore()


def noise_card(ctx, t, tl, a):
    """Loudness over the heating: rises, peaks, then dips just before the boil."""
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a)
    x0, x1, yb = -340, 340, 180
    ctx.move_to(x0, -240); ctx.line_to(x0, yb); ctx.line_to(x1, yb)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    D.text(ctx, "time heating", 0, yb + 60, 34, (0.30, 0.33, 0.48))
    D.text(ctx, "loudness", x0, -270, 34, (0.30, 0.33, 0.48), align="left")
    def L(u):
        return 0.95 * math.exp(-((u - 0.45) / 0.18) ** 2) + 0.35 * clamp((u - 0.8) / 0.08, 0, 1) - 0.0 * u
    k = ease(prog(t, s("test") + 0.2, s("test") + 3.2))
    n = int(100 * k)
    for i in range(n + 1):
        u = i / 100.0
        (ctx.move_to if i == 0 else ctx.line_to)(lerp(x0, x1, u), yb - 360 * L(u))
    if n:
        ctx.set_source_rgb(*CORAL); ctx.set_line_width(10); ctx.stroke()
    for (u, nm, col, tt) in ((0.45, "HISS", RED, s("test") + 1.5), (0.73, "HUSH", TEAL, s("test") + 2.4), (0.93, "BOIL", GOLD, s("test") + 3.1)):
        al = ease(prog(t, tt, tt + 0.3))
        if al > 0.02:
            D.label(ctx, nm, lerp(x0, x1, u), yb - 360 * L(u) - 60, size=34, fg=WHITE, bg=col, alpha=al)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    kettle_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))), 0.2,
                label="ROAR = BUBBLES COLLAPSING" if t > s("fact") + 0.8 else None, lbg=RED)
    noise_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    td = _wt(("slam", "drops"), s("slam") + 6.0)
    hot = ease(prog(t, td - 2.4, td - 0.6))
    kettle_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))), hot,
                label="TINY SNAPS IN COOL WATER" if hot < 0.5 else "ALL HOT: BUBBLES REACH THE TOP", lbg=RED if hot < 0.5 else TEAL, tags=True)
    if s("why") <= t < s("loop"):
        a = ease_out_back(prog(t, s("why"), s("why") + 0.35))
        tp = _wt(("why", "propellers"), s("why") + 4.6)
        _card(ctx, a)
        ctx.save(); ctx.translate(0, 0)
        for i in range(3):                                                    # ship propeller with pitting
            ang = i * 2 * math.pi / 3 + 0.3 * t
            ctx.save(); ctx.rotate(ang); ctx.scale(1, 0.42)
            ctx.arc(150, 0, 140, 0, 2 * math.pi); ctx.restore()
            D.fill_stroke(ctx, (0.85, 0.65, 0.30), lw=7)
        ctx.arc(0, 0, 50, 0, 2 * math.pi); D.fill_stroke(ctx, STEEL, lw=7)
        pa = ease(prog(t, tp - 0.4, tp + 0.2))
        r = random.Random(7)
        for i in range(30):
            ang = r.uniform(0, 2 * math.pi); rr = r.uniform(120, 260)
            ctx.arc(rr * math.cos(ang), rr * math.sin(ang) * 0.6, r.uniform(4, 9), 0, 2 * math.pi)
            ctx.set_source_rgba(0.30, 0.20, 0.12, pa); ctx.fill()
        ctx.restore()
        D.label(ctx, "CAVITATION", 0, -300, size=46, fg=WHITE, bg=TEAL)
        D.label(ctx, "PITTED BY COLLAPSING BUBBLES", 0, 300, size=34, fg=INK, bg=YELLOW, alpha=pa)
        ctx.restore()
    if t >= s("loop"):
        kettle_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)), 0.2, label="LOUDEST BEFORE THE BOIL", lbg=RED)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
