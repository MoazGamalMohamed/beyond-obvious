"""BO-079 (Thu Feb 11 2027): a coin and a feather fall at the same rate once you remove the air.

Claim: drop a coin and a feather in air and the coin wins easily -- but only because of air resistance. In a
vacuum they fall side by side and land at the exact same instant. Gravity gives every object the same
downward acceleration g regardless of its mass (the mass that makes gravity stronger is the same mass that is
harder to accelerate, so it cancels: mg = ma -> a = g). In air, the light feather is held back by drag while
the dense coin barely notices it, so the feather lags. Pump the air out and both accelerate at g together.
Galileo argued it around 1590; Apollo 15's David Scott dropped a hammer and a feather on the airless Moon in
1971 and they hit the dust together.
Sources: Galileo Galilei (c. 1590), falling-bodies argument; Apollo 15 hammer-and-feather demonstration (1971).
Cover style: NOODLE at a vacuum tube; a coin and a feather falling level with each other inside (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-079", hook="COIN & FEATHER,\n*SAME* SPEED?", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Which hits first with air — and without? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why do leaves turn red and gold in autumn, when the color was hidden all summer?")

SCRIPT = [
    ("noodle", "Drop a coin and a feather. The coin hits the floor first, obviously.", {"id": "claim"}),
    ("pip", "Only because of the air. Remove it, and they land together.", {"id": "fact"}),
    ("noodle", "A feather falling as fast as a coin? No way.", {"id": "shock"}),
    ("pip", "Gravity gives every object the same acceleration, whatever its mass.", {"id": "test", "caption": "Same acceleration for all."}),
    ("pip", "In air, the light feather is held back by drag. The heavy coin barely notices it.", {"id": "build"}),
    ("noodle", "So the feather isn't slower. It's just fighting the air?", {"id": "ask"}),
    ("pip", "Right. Pump the air out, and the coin and feather fall side by side.", {"id": "slam", "caption": "No air → they tie."}),
    ("noodle", "They actually land at the same instant?", {"id": "wow"}),
    ("pip", "Galileo said so. Apollo 15 proved it on the Moon with a hammer and a feather.", {"id": "why"}),
    ("noodle", "So without air, everything falls the same?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "acceleration"), s("test") + 1.6), _wt(("build", "drag"), s("build") + 2.0),
            _wt(("slam", "pump"), s("slam") + 0.8), _wt(("why", "apollo"), s("why") + 1.6)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.26, 540, 600),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.20, 540, 600),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.24, 540, 600),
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
    D.vgrad(ctx, (0.10, 0.18, 0.26), (0.14, 0.26, 0.34), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.12, 0.22, 0.30); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.09, 0.16, 0.22); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 710, 560, -2.3, t, L=95)


def _coin(ctx, x, y, r=26):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.78, 0.26); ctx.fill_preserve()
    ctx.set_source_rgb(0.70, 0.55, 0.12); ctx.set_line_width(4); ctx.stroke()


def _feather(ctx, x, y, sway=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.3 + sway)
    ctx.move_to(0, -30); ctx.curve_to(16, -10, 14, 18, 0, 30); ctx.curve_to(-14, 18, -16, -10, 0, -30); ctx.close_path()
    ctx.set_source_rgb(0.86, 0.92, 0.98); ctx.fill_preserve(); ctx.set_source_rgb(0.55, 0.68, 0.80); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(0, -26); ctx.line_to(0, 28); ctx.set_source_rgb(0.55, 0.68, 0.80); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


# ---- two drop chambers -----------------------------------------------------------------------------
def drop_card(ctx, t, tl, a):
    """Left tube has air (coin wins); right tube is a vacuum (coin and feather fall and land together)."""
    if a < 0.03:
        return
    s = tl.s
    cyc = ((t - s("fact")) * 0.62) % 1.0                                       # repeating drop cycle
    top, bot = -250.0, 250.0
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    ctx.rectangle(-470, -360, 940, 720); ctx.set_source_rgb(0.15, 0.24, 0.33); ctx.fill()
    for cxc, vac in ((-225, False), (225, True)):                              # the two glass tubes
        D.rrect(ctx, cxc - 130, top - 24, 260, (bot - top) + 70, 26)
        ctx.set_source_rgba(0.60, 0.80, 0.95, 0.10); ctx.fill()
        D.rrect(ctx, cxc - 130, top - 24, 260, (bot - top) + 70, 26)
        ctx.set_source_rgba(0.75, 0.88, 0.98, 0.55); ctx.set_line_width(5); ctx.stroke()
        ctx.rectangle(cxc - 128, bot + 20, 256, 24); ctx.set_source_rgb(0.30, 0.40, 0.50); ctx.fill()   # floor
        if not vac:                                                            # air molecules (left tube)
            for i in range(9):
                ax = cxc - 90 + (i * 53 + t * 30) % 180 - 90
                ay = top + (i * 61 + t * 18) % (bot - top)
                ctx.arc(cxc + 70 * math.sin(i * 1.7 + t), top + ((i * 55) % int(bot - top)), 5, 0, 2 * math.pi)
                ctx.set_source_rgba(0.55, 0.80, 0.95, 0.5); ctx.fill()
        if vac:                                                               # coin and feather fall together
            yc = lerp(top, bot, ease(cyc)); yf = yc
        else:                                                                 # coin fast, feather dragged slow
            yc = lerp(top, bot, ease(cyc)); yf = lerp(top, bot, min(1.0, cyc * 0.5))
        _coin(ctx, cxc - 46, yc)
        _feather(ctx, cxc + 46, yf, sway=(0.0 if vac else 0.5 * math.sin(t * 5 + yf * 0.03)))
    ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    D.label(ctx, "WITH AIR", -225, -300, size=36, fg=INK, bg=CORAL, alpha=min(1, a))
    D.label(ctx, "VACUUM", 225, -300, size=36, fg=INK, bg=TEAL, alpha=min(1, a))
    kb = min(1, prog(t, s("build") + 1.2, s("build") + 1.6))
    if s("build") < t < s("ask") and kb > 0.03:
        D.label(ctx, "DRAG HOLDS IT BACK", -225, 300, size=30, fg=INK, bg=CORAL, alpha=kb)
    kw = ease_out_back(prog(t, _wt(("slam", "pump"), s("slam") + 0.6), _wt(("slam", "pump"), s("slam") + 0.6) + 0.3))
    if kw > 0.03 and t > s("slam"):
        D.label(ctx, "SAME ACCELERATION", 0, 318, size=40, fg=INK, bg=GOLD, alpha=min(1, kw))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    drop_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
