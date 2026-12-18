"""BO-098 (Tue Mar 2 2027) RE-CUT of BO-011 (ice floats): almost every solid sinks in its own liquid; ice floats.

Sharper hook: open on the side-by-side (solid wax sinks in molten wax / ice floats in water), then the one reason.
Reason: when water freezes, hydrogen bonds lock the molecules into an open hexagonal lattice (ice Ih) with more
space between them than in the liquid, so ice is ~0.917 g/cm3 vs water ~1.000 g/cm3, about 9% less dense: it
floats with ~9/10 of its volume under water (fresh water). Most substances (wax, metals, CO2) pack tighter as
solids and sink in their melt; rare exceptions include silicon, gallium, germanium and bismuth.
Consequence: lakes freeze from the top down, and the ice lid insulates the water below, so fish survive winter.
Sources: CRC Handbook of Chemistry and Physics (density of ice and water); Ball, "H2O: A Biography of Water".
Cover style: side-by-side sink vs float with red arrow at the floating ice (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-098", hook="EVERY SOLID SINKS.\nEXCEPT *ICE*", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Name one other solid that floats in its melt 👇", cap_y=1330, cta_y=1200,
            next_tease="A kettle goes quiet right before it boils. Why?")

SCRIPT = [
    ("noodle", "Drop solid wax into melted wax, and it sinks straight to the bottom.", {"id": "claim"}),
    ("pip", "Almost every solid sinks in its own liquid. Ice is the odd one out. It floats.", {"id": "fact"}),
    ("noodle", "Wait, ice is the weird one?", {"id": "shock"}),
    ("pip", "Drop an ice cube in a glass. About nine tenths of it sits underwater.", {"id": "test"}),
    ("pip", "When water freezes, its molecules lock into hexagons, held by hydrogen bonds.", {"id": "build"}),
    ("noodle", "And hexagons take up more room?", {"id": "ask"}),
    ("pip", "They leave open gaps, so ice is about nine percent less dense than water. And less dense floats.", {"id": "slam"}),
    ("noodle", "Ice is full of empty space!", {"id": "wow"}),
    ("pip", "If ice sank, lakes would freeze from the bottom up, and fish would have nowhere to live.", {"id": "why"}),
    ("noodle", "Wait. So the weird one is what keeps lakes alive?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
WAX = (0.99, 0.86, 0.45); WAXL = (1.0, 0.93, 0.62); WATER = (0.55, 0.78, 0.98); ICE = (0.88, 0.96, 1.0); TABLE = (0.98, 0.96, 0.92)
EQS = {"rho": r"$\rho_{\mathrm{ice}} \approx 0.92\,\rho_{\mathrm{water}}$"}


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("claim", "sinks"), s("claim") + 2.2), _wt(("fact", "floats"), s("fact") + 4.4),
            _wt(("slam", "gaps"), s("slam") + 0.8), _wt(("slam", "floats"), s("slam") + 4.6),
            _wt(("why", "bottom"), s("why") + 2.6)]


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
    D.vgrad(ctx, (0.80, 0.92, 1.0), (0.94, 0.98, 1.0), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.88, 0.95, 1.0); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.55, 0.70, 0.85); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 620, -2.4, t, L=95)


# ---- drawings -----------------------------------------------------------------------------------------
import random


def _card(ctx, a, bg=TABLE):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, bg, lw=8)


def beaker(ctx, x, liquid, solid, drop, floats, bob, t):
    """Glass at x; a solid block drops in (drop 0..1) and either floats (9/10 under) or sinks to the bottom."""
    top, bot, w = -180, 200, 230
    lvl = -60
    ctx.rectangle(x - w / 2, lvl, w, bot - lvl); ctx.set_source_rgba(*liquid, 0.85); ctx.fill()
    bs = 110
    y_float = lvl - 0.1 * bs + bs / 2 + 4 * math.sin(3 * t) * bob
    y_sink = bot - bs / 2 - 6
    y_end = y_float if floats else y_sink
    y = lerp(top - 150, y_end, drop) if drop < 1 else y_end
    D.rrect(ctx, x - bs / 2, y - bs / 2, bs, bs, 14); D.fill_stroke(ctx, solid, lw=6)
    ctx.move_to(x - w / 2, top); ctx.line_to(x - w / 2, bot); ctx.line_to(x + w / 2, bot); ctx.line_to(x + w / 2, top)
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.set_line_join(1); ctx.stroke()


def pair_card(ctx, t, tl, a, d1, d2, show_tag):
    if a < 0.03:
        return
    _card(ctx, a)
    beaker(ctx, -200, WAXL, WAX, d1, False, 0, t)
    beaker(ctx, 200, WATER, ICE, d2, True, 1, t)
    D.text(ctx, "WAX in melted wax", -200, 270, 34, INK)
    D.text(ctx, "ICE in water", 200, 270, 34, INK)
    if d1 >= 1:
        D.label(ctx, "SINKS", -200, -280, size=42, fg=WHITE, bg=(0.45, 0.48, 0.60))
    if d2 >= 1:
        D.label(ctx, "FLOATS", 200, -280, size=42, fg=WHITE, bg=TEAL)
    if show_tag:
        ctx.move_to(310, -60); ctx.line_to(370, -60); ctx.set_source_rgb(*RED); ctx.set_line_width(5); ctx.stroke()
        D.label(ctx, "~1/10 above", 300, -130, size=30, fg=WHITE, bg=RED)
    ctx.restore()


def lattice_card(ctx, t, tl, a, k):
    """Liquid water: molecules crowded at random (k=0) -> ice: open hexagonal rings with gaps (k=1)."""
    if a < 0.03:
        return
    _card(ctx, a)
    r = random.Random(98)
    pts_liq = [(r.uniform(-330, 330), r.uniform(-250, 210)) for _ in range(40)]
    hexes = []
    R = 70
    for row in range(4):
        for col in range(4):
            cx = -270 + col * 1.732 * R + (row % 2) * 0.866 * R; cy = -200 + row * 1.5 * R
            hexes.append((cx, cy))
    pts_ice = []
    for (cx, cy) in hexes:
        for i in range(6):
            pts_ice.append((cx + R * math.cos(math.pi / 6 + i * math.pi / 3), cy + R * math.sin(math.pi / 6 + i * math.pi / 3)))
    if k > 0.5:
        for (cx, cy) in hexes:
            for i in range(6):
                a1 = math.pi / 6 + i * math.pi / 3; a2 = a1 + math.pi / 3
                ctx.move_to(cx + R * math.cos(a1), cy + R * math.sin(a1)); ctx.line_to(cx + R * math.cos(a2), cy + R * math.sin(a2))
            ctx.set_source_rgba(0.35, 0.55, 0.85, (k - 0.5) * 2); ctx.set_line_width(5); ctx.set_dash([8, 8]); ctx.stroke(); ctx.set_dash([])
    n = len(pts_liq)
    for i in range(n):
        x0, y0 = pts_liq[i]; x1, y1 = pts_ice[(i * 7) % len(pts_ice)]
        x = lerp(x0 + 8 * math.sin(3 * t + i), x1, k); y = lerp(y0 + 8 * math.cos(2.6 * t + i), y1, k)
        ctx.arc(x, y, 16, 0, 2 * math.pi); D.fill_stroke(ctx, (0.95, 0.35, 0.35), lw=4)
    D.label(ctx, "LIQUID WATER: CROWDED" if k < 0.5 else "ICE: OPEN HEXAGONS", 0, 285, size=38, fg=INK if k < 0.5 else WHITE,
            bg=WHITE if k < 0.5 else TEAL)
    ctx.restore()


def lake_card(ctx, t, tl, a, k):
    """Real lake: ice lid on top, liquid water and fish below. k fades in the 'if ice sank' version."""
    if a < 0.03:
        return
    _card(ctx, a)
    for j, (sank, nm) in enumerate(((False, "ICE FLOATS"), (True, "IF ICE SANK"))):
        x = -210 + 420 * j
        al = 1.0 if j == 0 else k
        if al < 0.02:
            continue
        ctx.push_group()
        ctx.move_to(x - 180, -120); ctx.line_to(x + 180, -120); ctx.line_to(x + 120, 200); ctx.line_to(x - 120, 200); ctx.close_path()
        ctx.set_source_rgb(*WATER); ctx.fill()
        if not sank:
            ctx.rectangle(x - 180, -120, 360, 50); ctx.set_source_rgb(*ICE); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            B.emoji(ctx, "🐟", x - 30, 60, 70); B.emoji(ctx, "🐟", x + 60, 130, 56)
        else:
            ctx.move_to(x - 140, 80); ctx.line_to(x + 140, 80); ctx.line_to(x + 120, 200); ctx.line_to(x - 120, 200); ctx.close_path()
            ctx.set_source_rgb(*ICE); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            B.emoji(ctx, "❄️", x, -20, 70)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(al)
        D.label(ctx, nm, x, -260, size=36, fg=WHITE, bg=TEAL if j == 0 else RED, alpha=al)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    ts = _wt(("claim", "sinks"), s("claim") + 2.2); tf = _wt(("fact", "floats"), s("fact") + 4.4)
    d1 = ease(prog(t, ts - 1.0, ts)); d2 = ease(prog(t, tf - 1.0, tf))
    pair_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))), d1, d2,
              s("test") + 1.5 <= t)
    tg = _wt(("slam", "gaps"), s("slam") + 0.8)
    lattice_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("wow") - 0.1, s("wow") + 0.2))),
                 ease(prog(t, s("build") + 1.5, s("build") + 3.0)))
    B.eq_card(ctx, t, s("wow"), s("why") + 1.4, B.EQ["rho"], cy=560, maxw=520, sub="about 9% less dense: it floats")
    tb = _wt(("why", "bottom"), s("why") + 2.6)
    lake_card(ctx, t, tl, ease_out_back(prog(t, s("why") + 1.4, s("why") + 1.75)) * (1 - ease(prog(t, s("loop") + 2.5, s("loop") + 2.8))),
              ease(prog(t, tb - 0.3, tb + 0.3)))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
