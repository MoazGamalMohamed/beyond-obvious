"""BO-091 (Tue Feb 23 2027): bread goes stale faster in the fridge than on the counter (starch retrogradation).

Claim: the fridge is the worst place for bread; it goes stale roughly three times faster than on the counter.
Reason: staling is not drying out. In fresh bread the starch was gelatinised by baking (chains loose, holding
water). As it cools, the amylopectin chains slowly line up and pack into crystals (retrogradation), squeezing
water out and making the crumb firm. That recrystallisation runs fastest just above freezing (fridge, ~4 C),
slower at room temperature and almost stops in the freezer (-18 C). Toasting re-melts the crystals.
Sources: Gray & BeMiller, Compr. Rev. Food Sci. Food Saf. 2, 1 (2003), bread staling; refrigeration roughly
triples the staling rate vs room temperature (classic Pyler / AIB baking-science data).
Cover style: unfinished sentence + highlighted word, red arrow at the fridge loaf (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-091", hook="YOUR FRIDGE MAKES\nBREAD *STALE*", hook_out=2.0, hook_y=250, bpm=108, peak="slam",
            cta_mark="why", comment="Where do you keep your bread? 👇", cap_y=1330, cta_y=1200,
            next_tease="Spilled coffee dries into a dark ring. Why?")

SCRIPT = [
    ("noodle", "I keep my bread in the fridge, so it stays fresh longer.", {"id": "claim"}),
    ("pip", "In the fridge, bread goes stale about three times faster.", {"id": "fact"}),
    ("noodle", "Faster? But cold keeps food fresh!", {"id": "shock"}),
    ("pip", "Try it. One slice on the counter, one in the fridge. Squeeze both tomorrow.", {"id": "test"}),
    ("pip", "Stale isn't dry. In fresh bread, the starch chains are loose and soft.", {"id": "build"}),
    ("noodle", "So what makes them go hard?", {"id": "ask"}),
    ("pip", "As bread cools, the chains line up and pack into crystals, and they do it fastest at fridge temperature.", {"id": "slam"}),
    ("noodle", "My fridge is a stale bread machine!", {"id": "wow"}),
    ("pip", "It's called retrogradation. Keep bread on the counter, or freeze it.", {"id": "why"}),
    ("noodle", "Wait. So the fridge was the worst place all along?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
BREAD = (0.93, 0.72, 0.42); CRUMB = (1.0, 0.93, 0.78); FRIDGE = (0.86, 0.93, 0.98)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "three"), s("fact") + 1.6), _wt(("test", "squeeze"), s("test") + 3.0),
            _wt(("slam", "crystals"), s("slam") + 2.6), _wt(("slam", "fridge"), s("slam") + 4.6),
            _wt(("why", "freeze"), s("why") + 3.0)]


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
    D.vgrad(ctx, (0.99, 0.90, 0.78), (1.0, 0.96, 0.90), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.98, 0.91, 0.80); ctx.fill()
    for j in range(9):                                                          # kitchen tiles
        ctx.rectangle(-300 + 200 * j, 200, 190, 600); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.80, 0.62, 0.45); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 620, -2.4, t, L=95)


# ---- drawings -----------------------------------------------------------------------------------------
def _loaf(ctx, x, y, s=1.0, stale=0.0):
    """Side view of a bread loaf; stale 0..1 greys the crust and adds cracks."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = (lerp(BREAD[0], 0.78, stale), lerp(BREAD[1], 0.70, stale), lerp(BREAD[2], 0.58, stale))
    ctx.move_to(-130, 50); ctx.line_to(-130, -10)
    ctx.curve_to(-130, -80, -60, -95, 0, -95); ctx.curve_to(60, -95, 130, -80, 130, -10)
    ctx.line_to(130, 50); ctx.close_path(); D.fill_stroke(ctx, col, lw=7)
    for k in (-70, 0, 70):                                                     # score marks
        ctx.move_to(k - 22, -70); ctx.line_to(k + 22, -48)
        ctx.set_source_rgba(0.55, 0.35, 0.15, 0.8); ctx.set_line_width(6); ctx.stroke()
    if stale > 0.2:
        a = clamp((stale - 0.2) / 0.6, 0, 1)
        for (px, py) in ((-90, 5), (-20, 20), (60, -5), (95, 25)):
            ctx.move_to(px, py); ctx.line_to(px + 14, py + 10); ctx.line_to(px + 6, py + 22)
            ctx.set_source_rgba(0.35, 0.28, 0.22, a); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def _fridge(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -150, -170, 300, 300, 26); D.fill_stroke(ctx, FRIDGE, lw=8)
    for k in range(6):                                                         # frost flecks
        ctx.arc(-110 + 44 * k, -140 + 18 * (k % 2), 6, 0, 2 * math.pi); ctx.set_source_rgba(0.55, 0.75, 0.95, 0.8); ctx.fill()
    ctx.restore()


def race_card(ctx, t, tl, a):
    """Counter vs fridge: a staleness bar fills 3x faster in the fridge."""
    if a < 0.03:
        return
    s = tl.s
    t0 = s("fact"); k = clamp((t - t0) / 6.0, 0, 1)
    fr, co = clamp(3 * k * 0.33, 0, 1), clamp(k * 0.33, 0, 1)
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (1.0, 0.98, 0.94), lw=8)
    for j, (nm, st, box) in enumerate((("COUNTER", co, False), ("FRIDGE", fr, True))):
        x = -210 + 420 * j
        if box:
            _fridge(ctx, x, -80, 0.95)
        _loaf(ctx, x, -60, 0.8, st)
        D.label(ctx, nm, x, -300, size=42, fg=INK, bg=WHITE if not box else (0.80, 0.92, 1.0))
        D.rrect(ctx, x - 150, 120, 300, 46, 23); D.fill_stroke(ctx, WHITE, lw=6)
        if st > 0.01:
            D.rrect(ctx, x - 150, 120, 300 * st, 46, 23); D.fill_stroke(ctx, CORAL if box else GOLD, lw=6)
        D.text(ctx, "staleness", x, 210, 34, (0.30, 0.33, 0.48))
    tf = _wt(("fact", "three"), s("fact") + 1.6)
    D.label(ctx, "~3× FASTER", 210, 290, size=48, fg=WHITE, bg=RED, alpha=ease(prog(t, tf, tf + 0.3)))
    ctx.restore()


def _chain(ctx, x0, y0, n, amp, ph, col):
    ctx.move_to(x0, y0)
    for i in range(1, 41):
        x = x0 + i * 7; y = y0 + amp * math.sin(i * 0.55 + ph) + amp * 0.6 * math.sin(i * 0.23 + 2 * ph)
        ctx.line_to(x, y)
    ctx.set_source_rgb(*col); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()


def starch_card(ctx, t, tl, a):
    """Starch chains: loose and wavy (fresh) -> lined up into a packed crystal (stale)."""
    if a < 0.03:
        return
    s = tl.s
    tc = _wt(("slam", "crystals"), s("slam") + 2.6)
    k = ease(prog(t, s("slam") + 0.6, tc + 0.4))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (1.0, 0.98, 0.94), lw=8)
    cols = [(0.95, 0.70, 0.30), (0.90, 0.55, 0.25), (0.98, 0.80, 0.40)]
    for j in range(7):
        ph = j * 1.7 + 0.8 * t
        y_loose = -210 + 70 * j + 30 * math.sin(j * 2.1)
        y_tight = -120 + 34 * j
        y = lerp(y_loose, y_tight, k); amp = lerp(26, 3, k)
        _chain(ctx, -140 + lerp(40 * math.sin(j), 0, k), y, 40, amp, ph * (1 - k), cols[j % 3])
    if k > 0.5:
        ctx.rectangle(-170, -150, 340, 260); ctx.set_source_rgba(0.35, 0.60, 0.95, 0.9 * (k - 0.5))
        ctx.set_line_width(8); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
        for dx in (-230, 230):                                                  # water squeezed out
            B.emoji(ctx, "💧", dx, -20 + 30 * math.sin(3 * t + dx), 54, alpha=k)
    D.label(ctx, "FRESH: LOOSE STARCH" if k < 0.5 else "STALE: STARCH CRYSTALS", 0, -300, size=40, fg=INK,
            bg=WHITE if k < 0.5 else YELLOW)
    ctx.restore()


def temp_card(ctx, t, tl, a):
    """How fast starch crystallises vs temperature: peak near fridge, ~0 in the freezer."""
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (1.0, 0.98, 0.94), lw=8)
    x0, x1, yb, yt = -340, 360, 200, -230
    ctx.move_to(x0, yt); ctx.line_to(x0, yb); ctx.line_to(x1, yb)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    D.text(ctx, "temperature", 10, yb + 70, 34, (0.30, 0.33, 0.48))
    D.text(ctx, "staling speed", x0 - 10, yt - 30, 34, (0.30, 0.33, 0.48), align="left")

    def X(T):                                                                    # -20..30 C
        return lerp(x0 + 20, x1 - 20, (T + 20) / 50.0)

    def Y(T):
        r = 0.0 if T < -6 else math.exp(-((T - 3.0) / (18.0 if T > 3 else 5.0)) ** 2) * clamp((T + 6) / 6.0, 0, 1)
        return yb - 360 * r
    tf = _wt(("slam", "fridge"), s("slam") + 4.6)
    k = ease(prog(t, tf - 0.4, tf + 0.6))
    n = int(80 * k)
    for i in range(n + 1):
        T = -20 + 50 * i / 80.0
        (ctx.move_to if i == 0 else ctx.line_to)(X(T), Y(T))
    if n:
        ctx.set_source_rgb(*CORAL); ctx.set_line_width(10); ctx.stroke()
    for T, nm, col in ((-18, "FREEZER", TEAL), (4, "FRIDGE", RED), (22, "COUNTER", GOLD)):
        tt = {-18: s("why") + 2.2, 4: tf + 0.5, 22: s("why") + 1.0}[T]
        al = ease(prog(t, tt - 0.1, tt + 0.25))
        if al > 0.02:
            ctx.arc(X(T), Y(T), 16, 0, 2 * math.pi); ctx.set_source_rgba(*col, al); ctx.fill()
            D.label(ctx, nm, X(T), Y(T) - 60 if T == 4 else Y(T) - 50, size=34, fg=WHITE, bg=col, alpha=al)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    race_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    tf = _wt(("slam", "fridge"), s("slam") + 4.6) - 0.5
    starch_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, tf, tf + 0.3))))
    temp_card(ctx, t, tl, ease_out_back(prog(t, tf, tf + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    if s("why") <= t < s("loop"):
        D.label(ctx, "RETROGRADATION", 540, 190, size=50, fg=WHITE, bg=TEAL, alpha=ease(prog(t, s("why"), s("why") + 0.3)))
    if t >= s("loop"):
        _loaf(ctx, 540, 640, 1.2 * ease_out_back(prog(t, s("loop"), s("loop") + 0.35)), 0.9)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
