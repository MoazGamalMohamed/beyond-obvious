"""BO-123 (Sat Mar 27 2027): why popping candy pops.

Claim: each grain of popping candy is a tiny pressurised bottle of gas that bursts in your mouth.
Reason: hot liquid sugar syrup is mixed with carbon dioxide at about 600 psi (~40 atmospheres) and cooled
while still under pressure, so it hardens with tiny high-pressure CO2 bubbles trapped inside the glassy candy.
Saliva dissolves the sugar walls; when a wall gets thin enough the trapped gas bursts out with a crack you can
hear and feel. A car tyre holds ~3 atm absolute, so each bubble holds >10x a tyre pressure.
Sources: W. A. Mitchell, US Patent 3,012,893 (1961), "Gasified confection"; Pop Rocks process (~600 psi CO2).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-123", hook="WHY POPPING CANDY\n*EXPLODES* IN YOUR MOUTH", hook_out=2.0, hook_y=250, bpm=116, peak="slam",
            cta_mark="why", comment="Popping candy: love it or hate it? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why does a spoon flip you upside down, on one side only?")

SCRIPT = [
    ("noodle", "I put this candy on my tongue and it started exploding!", {"id": "claim"}),
    ("pip", "Every grain is a tiny bottle of gas, sealed at huge pressure.", {"id": "fact"}),
    ("noodle", "Bottles? In candy? How huge?", {"id": "shock"}),
    ("pip", "About forty times the air pressure around you. More than ten times a car tire.", {"id": "test"}),
    ("pip", "They melt sugar, then pump in carbon dioxide gas, and let it harden while still squeezed.", {"id": "build"}),
    ("noodle", "So the bubbles get trapped inside?", {"id": "ask"}),
    ("pip", "Locked in sugar walls. Your spit dissolves the walls, and each bubble bursts. Crack!", {"id": "slam"}),
    ("noodle", "So it's thousands of tiny fizzy explosions!", {"id": "wow"}),
    ("pip", "Yes. It's the same carbon dioxide that fizzes in soda, just packed in a solid.", {"id": "why", "caption": "Pressurized CO₂ trapped in hard sugar."}),
    ("noodle", "Wait. So what if I eat it with soda?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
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
    return [_wt(("fact", "bottle"), s("fact") + 1.4), _wt(("test", "tire"), s("test") + 3.6),
            _wt(("build", "carbon"), s("build") + 2.4), _wt(("slam", "crack"), s("slam") + 4.4),
            _wt(("why", "soda"), s("why") + 2.6)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.22, 540, 560),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.26, 540, 560),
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
    D.vgrad(ctx, (0.99, 0.82, 0.88), (1.00, 0.95, 0.97), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(1.00, 0.90, 0.93); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.75, 0.55, 0.60); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


def _panel(ctx, a, fill=(1, 1, 1)):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, fill, lw=8)


def _clip(ctx):
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()


CANDY = (0.95, 0.35, 0.55)
BUBBLES = [(-190, -60, 34), (-60, 40, 26), (70, -90, 40), (170, 50, 30), (-120, 140, 22), (40, 150, 28), (230, -150, 20), (-250, 90, 18)]


def _grain(ctx, t, burst_t, k=1.0):
    """Big cut-open candy grain: pink glassy chunk with CO2 bubbles; bubbles burst one by one after burst_t."""
    ctx.save(); ctx.scale(k, k)
    pts = [(-320, -60), (-230, -230), (20, -260), (260, -200), (330, 20), (230, 230), (-40, 260), (-280, 170)]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); D.fill_stroke(ctx, CANDY, lw=8)
    ctx.move_to(-230, -200); ctx.line_to(-120, -230); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(10); ctx.stroke()
    for j, (x, y, r) in enumerate(BUBBLES):
        tb = None if burst_t is None else burst_t + 0.22 * j
        if tb is not None and t > tb:
            u = prog(t, tb, tb + 0.35)
            if u < 1:
                B.burst(ctx, x, y, t, tb, YELLOW, R=110, n=12, dur=0.35, seed=j)
            continue
        ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.95, 1.0); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        if r > 25:
            D.text(ctx, "CO₂", x, y + 9, 22, color=INK)
    ctx.restore()


def grain_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    tb = _wt(("fact", "bottle"), s("fact") + 1.4)
    tt = _wt(("test", "tire"), s("test") + 3.6)
    _panel(ctx, a, (1.0, 0.96, 0.98))
    if t < s("test"):
        ctx.save(); ctx.translate(0, 30); _grain(ctx, t, 0.6 if t < s("fact") else None, 0.95); ctx.restore()
        if t > tb:
            D.label(ctx, "EACH BUBBLE = SEALED GAS", 0, -300, size=38, fg=WHITE, bg=INK)
        else:
            D.label(ctx, "POP! CRACK!", 0, -300, size=46, fg=INK, bg=YELLOW)
    else:                                    # pressure bars: air 1, tire ~2 above air (3 abs), candy bubble ~40
        D.label(ctx, "PRESSURE INSIDE", 0, -300, size=40, fg=WHITE, bg=INK)
        bars = [("AIR", 1, (0.60, 0.75, 0.95)), ("CAR TIRE", 3, (0.40, 0.40, 0.45)), ("CANDY BUBBLE", 40, CANDY)]
        for j, (nm, v, col) in enumerate(bars):
            x = -270 + 270 * j
            k = ease(prog(t, s("test") + 0.3 + 0.5 * j, s("test") + 0.9 + 0.5 * j)) if j < 2 else ease(prog(t, tt - 0.6, tt + 0.4))
            h = 520 * v / 40 * k
            D.rrect(ctx, x - 70, 250 - max(h, 6), 140, max(h, 6), 14); D.fill_stroke(ctx, col, lw=6)
            D.label(ctx, nm, x, 300, size=30, fg=INK, bg=WHITE)
            if k > 0.5:
                D.text(ctx, f"{v} atm" if j else "1 atm", x, 230 - max(h, 6), 34, color=INK)
    ctx.restore()


def make_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    tc = _wt(("build", "carbon"), s("build") + 2.4)
    tk = _wt(("slam", "crack"), s("slam") + 4.4)
    _panel(ctx, a, (1.0, 0.96, 0.98))
    if t < s("slam"):
        # pot of molten sugar with CO2 being pumped in
        D.rrect(ctx, -260, -60, 520, 300, 40); D.fill_stroke(ctx, (0.55, 0.58, 0.65), lw=8)
        ctx.rectangle(-240, -40, 480, 260); ctx.set_source_rgb(*CANDY); ctx.fill()
        D.label(ctx, "MELTED SUGAR", 0, 290, size=34, fg=INK, bg=WHITE)
        if t > tc:
            ctx.move_to(0, -300); ctx.line_to(0, -40); ctx.set_source_rgb(0.40, 0.40, 0.45); ctx.set_line_width(24); ctx.stroke()
            for j in range(10):
                u = (t * 1.5 + j / 10) % 1.0
                ctx.arc(-150 + 33 * j, 200 - 220 * u, 10 + 6 * u, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
            D.label(ctx, "CO₂ AT 40 atm", 0, -300, size=38, fg=WHITE, bg=TEAL)
        else:
            D.label(ctx, "STEP 1", 0, -300, size=38, fg=WHITE, bg=INK)
    else:
        ctx.save(); ctx.translate(0, 20); _grain(ctx, t, tk - 0.6, 0.9); ctx.restore()
        D.label(ctx, "SPIT DISSOLVES THE WALLS", 0, -300, size=36, fg=WHITE, bg=CORAL)
        if t > tk:
            D.label(ctx, "CRACK!", 0, 300, size=52, fg=INK, bg=YELLOW)
    ctx.restore()


def name_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    _panel(ctx, a, (1.0, 0.96, 0.98))
    ctx.save(); ctx.translate(-190, 80); _grain(ctx, t, None, 0.45); ctx.restore()
    B.emoji(ctx, "🥤", 200, 80, 190)
    D.text(ctx, "=", 10, 110, 90, color=INK)
    D.label(ctx, "SAME CO₂ AS SODA", 0, -260, size=46, fg=WHITE, bg=INK)
    D.label(ctx, "JUST LOCKED IN A SOLID", 0, -180, size=34, fg=INK, bg=WHITE)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    grain_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    make_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    name_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.3, s("loop") + 0.6))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
