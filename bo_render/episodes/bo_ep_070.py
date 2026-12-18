"""BO-070 (Tue Feb 2 2027): why stirred tea leaves gather in the middle, not at the rim (tea-leaf paradox).

Claim: stir a cup of tea with loose leaves and you expect the spin to fling the leaves outward to the rim.
They do the opposite: they collect in a neat pile at the centre of the bottom. Einstein explained it in 1926.
Friction at the bottom of the cup slows the fluid there, while the fluid higher up keeps spinning fast. The
fast-spinning upper fluid needs an inward pressure gradient to balance its rotation; near the slow bottom
that same inward pressure is no longer balanced by rotation, so it drives a SECONDARY FLOW — fluid spirals
inward along the bottom (carrying the leaves to the centre) and rises in the middle, then flows outward along
the top. Einstein introduced this to explain why rivers meander (the same secondary circulation erodes the
outer bank and deposits sediment on the inner bank).
Sources: A. Einstein, "Die Ursache der Maeanderbildung der Flusslaeufe und des sogenannten Baerschen Gesetzes,"
Die Naturwissenschaften 14, 223 (1926); standard tea-leaf paradox / secondary-flow treatment.
Cover style: NOODLE stirring a cup, leaves pulled to the middle, red arrow at the central pile (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-070", hook="WHY STIRRED TEA LEAVES\nGO TO THE *MIDDLE*", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Where did you think the leaves would end up? 👇", cap_y=1330, cta_y=1200,
            next_tease="Drop a Slinky and its bottom just hangs in the air. Why?")

SCRIPT = [
    ("noodle", "I'll spin my tea and fling these leaves out to the rim.", {"id": "claim"}),
    ("pip", "They'll do the opposite. They pile up in the center.", {"id": "fact"}),
    ("noodle", "That's backwards! Spinning throws things outward.", {"id": "shock"}),
    ("pip", "Einstein solved this in 1926. It's the tea-leaf paradox.", {"id": "test", "caption": "The tea-leaf paradox. Einstein, 1926."}),
    ("pip", "Friction slows the fluid at the bottom. Down there, the spin can't hold the leaves out.", {"id": "build"}),
    ("noodle", "So where do they go?", {"id": "ask"}),
    ("pip", "A hidden secondary flow spirals inward along the bottom and sweeps them to the middle.", {"id": "slam"}),
    ("noodle", "My tea has a secret current?", {"id": "wow"}),
    ("pip", "Fast on top, slow on the bottom, curling inward. Einstein used it to explain why rivers bend.", {"id": "why"}),
    ("noodle", "Wait. My teacup explains rivers?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "pop"), ("ask", "pop"),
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
    return [_wt(("fact", "center"), s("fact") + 1.4), _wt(("test", "paradox"), s("test") + 2.2),
            _wt(("build", "friction"), s("build") + 0.5), _wt(("build", "bottom"), s("build") + 1.6),
            _wt(("slam", "spiral"), s("slam") + 1.4) if ("slam", "spiral") in WT else _wt(("slam", "inward"), s("slam") + 1.6),
            _wt(("slam", "middle"), s("slam") + 2.6), _wt(("why", "rivers"), s("why") + 2.6),
            _wt(("wow", "current"), s("wow") + 0.6)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.24, 540, 560),
            (s("build"), 1.26, 540, 560),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 560),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.26, 540, 560),
            (s("loop"), 1.45, 540, 1040),
            (tl.duration + 1, 1.5, 540, 1040)], tl, events(tl))


_RNG = __import__("random").Random(70)
# each leaf: start angle, start radius, phase
LEAVES = [(_RNG.uniform(0, 6.28), _RNG.uniform(0.45, 0.92), _RNG.uniform(0, 6.28)) for _ in range(16)]


def cast(t, tl):
    s = tl.s
    if t < s("fact"):
        nm, npo = "happy", "point_r"
    elif t < s("shock"):
        nm, npo = "neutral", "chin"
    elif t < s("test"):
        nm, npo = "shocked", "shrug"
    elif t < s("ask"):
        nm, npo = "neutral", "chin"
    elif t < s("slam"):
        nm, npo = "worried", "chin"
    elif t < s("why"):
        nm, npo = ("shocked", "up") if t < s("wow") else ("happy", "shrug")
    elif t < s("loop"):
        nm, npo = "neutral", "chin"
    else:
        nm, npo = "shocked", "point_r"
    pm, ppo = ("smug", "point_l") if s("fact") <= t < s("shock") or s("test") <= t < s("ask") or s("slam") <= t < s("loop") else ("deadpan", "hips")
    return {"n": dict(x=NX, s=NS, mood=nm, pose=npo), "p": dict(x=PX, s=PS, mood=pm, pose=ppo)}


def background(ctx, t, tl):
    D.vgrad(ctx, (0.16, 0.12, 0.10), (0.30, 0.20, 0.14), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.22, 0.16, 0.12); ctx.fill()
    for i in range(6):                                                          # warm kitchen glow
        x = -40 + 220 * i
        ctx.move_to(x, -100); ctx.line_to(x - 150, B.FEET); ctx.line_to(x + 150, B.FEET); ctx.close_path()
        ctx.set_source_rgba(1.0, 0.80, 0.45, 0.04 + 0.03 * (1 + math.sin(t * 1.5 + i))); ctx.fill()
    ctx.rectangle(-400, B.FEET - 18, 1900, 900); ctx.set_source_rgb(0.14, 0.10, 0.08); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 520, -1.9, t, L=95)


# ---- cards -----------------------------------------------------------------------------------------
def _leaf(ctx, x, y, r, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(1.0, 0.6)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(0.35, 0.22, 0.10, a); ctx.fill()
    ctx.restore()


def cup_card(ctx, t, tl, a):
    """Top view of the cup: stir it and the leaves spiral inward to a pile in the center."""
    if a < 0.03:
        return
    s = tl.s
    kstir = ease(min(1.0, prog(t, s("fact") + 0.3, s("slam") + 2.6)))           # 0 = spread, 1 = gathered
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    ctx.rectangle(-440, -360, 880, 720); ctx.set_source_rgb(0.97, 0.94, 0.88); ctx.fill()
    R = 300
    ctx.arc(0, -20, R + 18, 0, 2 * math.pi); D.fill_stroke(ctx, (0.93, 0.78, 0.55), lw=14)   # cup rim
    ctx.arc(0, -20, R, 0, 2 * math.pi); ctx.set_source_rgb(0.56, 0.33, 0.14); ctx.fill()      # tea
    spin = t * 2.6                                                              # swirl streaks in the tea
    for j in range(5):
        rr = R * (0.3 + 0.13 * j)
        ctx.new_path()
        for k in range(41):
            ang = spin + k * 0.16 + j
            ctx.line_to(rr * math.cos(ang) * (1 - 0.04 * k / 40), -20 + rr * math.sin(ang) * (1 - 0.04 * k / 40))
        ctx.set_source_rgba(0.70, 0.46, 0.22, 0.5); ctx.set_line_width(4); ctx.stroke()
    for (ang0, rad0, ph) in LEAVES:                                            # the leaves migrate inward
        rad = lerp(rad0, 0.10, kstir) * R
        ang = ang0 + spin * (0.6 + 0.4 * (1 - kstir)) + ph * 0.0
        lx, ly = rad * math.cos(ang), -20 + rad * math.sin(ang)
        _leaf(ctx, lx, ly, 13)
    ctx.restore()
    D.rrect(ctx, -440, -360, 880, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    kp = ease_out_back(prog(t, _wt(("test", "paradox"), s("test") + 2.0), _wt(("test", "paradox"), s("test") + 2.0) + 0.3))
    if kp > 0.03 and t < s("build"):
        D.label(ctx, "TEA-LEAF PARADOX", 0, -300, size=46, fg=INK, bg=YELLOW, alpha=min(1, kp))
    km = ease_out_back(prog(t, s("slam") + 2.0, s("slam") + 2.4))
    if km > 0.03 and t > s("slam"):
        D.label(ctx, "GATHER IN THE MIDDLE", 0, 320, size=44, fg=INK, bg=TEAL, alpha=min(1, km))
    ctx.restore()


def flow_card(ctx, t, tl, a):
    """Cross-section: fast at top, slow at the friction floor, driving a secondary loop that curls inward."""
    if a < 0.03:
        return
    s = tl.s
    kf = ease(prog(t, _wt(("build", "friction"), s("build") + 0.3), _wt(("build", "bottom"), s("build") + 1.6)))
    kc = ease(prog(t, s("slam") + 0.2, s("slam") + 1.3))
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -440, -340, 880, 680, 40)
    ctx.save(); D.rrect(ctx, -440, -340, 880, 680, 40); ctx.clip()
    ctx.rectangle(-440, -340, 880, 680); ctx.set_source_rgb(0.97, 0.94, 0.88); ctx.fill()
    L, Rr, Top, Bot = -300, 300, -200, 240                                     # cup walls (side view)
    ctx.rectangle(L, Top, Rr - L, Bot - Top); ctx.set_source_rgb(0.56, 0.33, 0.14); ctx.fill()
    ctx.move_to(L, Top); ctx.line_to(L, Bot); ctx.line_to(Rr, Bot); ctx.line_to(Rr, Top)
    ctx.set_source_rgb(0.93, 0.78, 0.55); ctx.set_line_width(14); ctx.stroke()
    def arrow(x0, y0, x1, y1, col, lw=9):
        ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.stroke()
        ang = math.atan2(y1 - y0, x1 - x0)
        for da in (2.5, -2.5):
            ctx.move_to(x1, y1); ctx.line_to(x1 - 22 * math.cos(ang + da), y1 - 22 * math.sin(ang + da))
        ctx.set_line_width(lw); ctx.stroke()
    if kf > 0.05:                                                              # fast top vs slow bottom
        arrow(-220, Top + 40, 180, Top + 40, TEAL, 10)
        D.text(ctx, "fast", 0, Top + 10, 32, (0.1, 0.4, 0.4), alpha=kf)
        arrow(-120, Bot - 40, 70, Bot - 40, (0.75, 0.45, 0.25), 7)
        D.text(ctx, "slow (friction)", 0, Bot - 60, 30, (0.5, 0.3, 0.15), alpha=kf)
    if kc > 0.05:                                                              # the secondary circulation loop
        ctx.save(); ctx.set_source_rgba(*CORAL, min(1, kc)); ctx.set_line_width(10)
        arrow(220, Bot - 30, -10, Bot - 30, CORAL, 10)                         # inward along the floor
        arrow(0, Bot - 30, 0, Top + 70, CORAL, 10)                             # up the middle
        arrow(10, Top + 60, 220, Top + 60, CORAL, 10)                          # out along the top
        ctx.restore()
        D.label(ctx, "SECONDARY FLOW", 0, -300, size=44, fg=INK, bg=CORAL, alpha=min(1, kc))
    ctx.restore()
    D.rrect(ctx, -440, -340, 880, 680, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def river_card(ctx, t, tl, a):
    """Einstein's bonus: the same secondary flow makes rivers meander."""
    if a < 0.03:
        return
    s = tl.s
    kr = ease(prog(t, s("why") + 0.4, s("why") + 1.9))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -280, 880, 560, 40)
    ctx.save(); D.rrect(ctx, -440, -280, 880, 560, 40); ctx.clip()
    ctx.rectangle(-440, -280, 880, 560); ctx.set_source_rgb(0.42, 0.55, 0.30); ctx.fill()   # land
    ctx.new_path()                                                             # a meandering river
    for k in range(81):
        x = -380 + 760 * k / 80
        y = 95 * math.sin(x / 78) * min(1.0, kr * 1.1)
        ctx.line_to(x, y)
    ctx.set_source_rgb(0.30, 0.55, 0.80); ctx.set_line_width(48); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
    D.rrect(ctx, -440, -280, 880, 560, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    if kr > 0.1:
        D.label(ctx, "WHY RIVERS BEND", 0, -230, size=44, fg=INK, bg=GOLD, alpha=min(1, kr * 1.3))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    cup_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    flow_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("slam") + 1.4, s("slam") + 1.8))))
    cup_card(ctx, t, tl, ease_out_back(prog(t, s("slam") + 1.6, s("slam") + 1.95)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    river_card(ctx, t, tl, ease_out_back(prog(t, s("why") + 0.1, s("why") + 0.45)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
