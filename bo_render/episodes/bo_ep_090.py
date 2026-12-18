"""BO-090 (Mon Feb 22 2027): why glass is clear but sand isn't (displaced spare "Glass vs Sand" from SEQUELS_RECUTS).

Each sand grain is a tiny piece of (mostly) clear quartz. Light crossing every air–grain boundary refracts and
partly reflects (index ~1.5 vs 1.0); a handful of sand has millions of such boundaries, so light is scattered in all
directions and the pile looks opaque/whitish. Melted into one continuous piece of glass there are no internal
boundaries, and silica absorbs no visible light (band gap ~9 eV), so light passes straight through. Crushed glass,
sugar and snow look white for the same reason (many surfaces).
Sources: Hecht, Optics (5th ed.), scattering at interfaces; Corning Museum of Glass, "What is glass?".
Replaces the slate's river-meander topic, which repeated BO-070 (tea-leaf paradox / Einstein's meanders).
"""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-090", hook="GLASS IS MELTED SAND.\nSO WHY IS IT *CLEAR*?", hook_out=2.0, hook_y=250, bpm=114,
            peak="slam", cta_mark="why", comment="Glass is basically melted sand — knew that? 👇", cap_y=1330, cta_y=1200,
            next_tease="The fridge makes bread go stale several times faster than the counter. Why?")

SCRIPT = [
    ("noodle", "Glass is basically melted sand. So why can I see through glass, but not sand?", {"id": "claim"}),
    ("pip", "Here's the twist: every grain of sand is see-through too. They're tiny bits of clear quartz.", {"id": "fact"}),
    ("noodle", "Sand is clear? It looks totally solid!", {"id": "shock"}),
    ("pip", "Light bends and bounces every time it crosses from air into a grain.", {"id": "test", "caption": "Every edge bends and bounces light."}),
    ("pip", "A handful of sand has millions of those edges, so light scatters every which way.", {"id": "build"}),
    ("noodle", "And glass has no edges inside?", {"id": "ask"}),
    ("pip", "Exactly. Melt the grains into one piece, and light goes straight through.", {"id": "slam", "caption": "One piece: light goes straight through."}),
    ("noodle", "So if I crush glass, it turns cloudy again?", {"id": "wow"}),
    ("pip", "Yes. Crushed glass looks white, like salt or snow. Same stuff, more surfaces.", {"id": "why", "caption": "Same stuff, more surfaces."}),
    ("noodle", "So why is glass clear when sand isn't?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
QUARTZ = (0.80, 0.92, 1.0)
SANDC = (0.92, 0.80, 0.56)
BEAM = (1.0, 0.92, 0.35)
RNG = random.Random(90)
GRAINS = [(RNG.uniform(-380, 380), RNG.uniform(-200, 260), RNG.uniform(26, 44), RNG.uniform(0, 6.28)) for _ in range(60)]
SCAT = [(RNG.uniform(-380, 380), RNG.uniform(-200, 260), RNG.uniform(0, 6.28)) for _ in range(26)]


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "mouse"), s("test") + 1.2), _wt(("test", "bear"), s("test") + 3.0), _wt(("build", "flies"), s("build") + 1.0),
            _wt(("slam", "squared"), s("slam") + 1.4), _wt(("why", "skin"), s("why") + 0.8)]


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
        B.red_arrow(ctx, 712, 560, -2.3, t, L=95)


def _grain(ctx, x, y, r, rot, a, fill=QUARTZ, fa=0.35):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    n = 7
    for i in range(n):
        an = i * 2 * math.pi / n
        rr = r * (0.82 + 0.18 * math.sin(i * 2.3 + rot))
        (ctx.move_to if i == 0 else ctx.line_to)(rr * math.cos(an), rr * math.sin(an))
    ctx.close_path(); ctx.set_source_rgba(*fill, fa * a); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def _ray(ctx, pts, a, w=8, col=BEAM):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgba(col[0], col[1], col[2], a); ctx.set_line_width(w); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()


def card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(0.08, 0.14, 0.22); ctx.fill()
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    p1 = 1 - ease(clamp(prog(t, s("build") - 0.2, s("build") + 0.2), 0, 1))         # one big grain (fact/test)
    p2 = ease(clamp(prog(t, s("build") - 0.2, s("build") + 0.2), 0, 1)) * (1 - ease(clamp(prog(t, s("slam") - 0.1, s("slam") + 0.3), 0, 1)))
    p3 = ease(clamp(prog(t, s("slam") - 0.1, s("slam") + 0.3), 0, 1)) * (1 - ease(clamp(prog(t, s("why") - 0.1, s("why") + 0.3), 0, 1)))
    p4 = ease(clamp(prog(t, s("why") - 0.1, s("why") + 0.3), 0, 1))
    if p1 > 0.03:
        _grain(ctx, 0, 20, 230, 0.2, p1, fa=0.30)
        kt = ease(clamp(prog(t, s("test") + 0.2, s("test") + 1.2), 0, 1))
        if t < s("test"):
            _ray(ctx, [(-460, -60), (460, 80)], p1 * min(1, prog(t, s("fact") + 0.6, s("fact") + 1.2)))
            D.label(ctx, "one sand grain = clear quartz", 0, -300, size=32, fg=INK, bg=QUARTZ, alpha=p1 * min(1, prog(t, s("fact") + 0.8, s("fact") + 1.1)))
        else:
            _ray(ctx, [(-460, -120), (-215, -40), (215, 60), (460, 200)], p1 * kt)
            _ray(ctx, [(-215, -40), (-380, -260)], 0.6 * p1 * kt, w=5)
            _ray(ctx, [(215, 60), (380, -120)], 0.6 * p1 * kt, w=5)
            kb = min(1, prog(t, _wt(("test", "bounces"), s("test") + 1.4), _wt(("test", "bounces"), s("test") + 1.4) + 0.3))
            D.label(ctx, "each edge: light bends + bounces", 0, -300, size=32, fg=INK, bg=BEAM, alpha=p1 * kb)
    if p2 > 0.03:
        for (x, y, r, rot) in GRAINS:
            _grain(ctx, x, y, r, rot, p2, fill=SANDC, fa=0.55)
        ks = ease(clamp(prog(t, _wt(("build", "millions"), s("build") + 1.4) - 0.2, _wt(("build", "millions"), s("build") + 1.4) + 1.0), 0, 1))
        _ray(ctx, [(-460, -300), (-300, -150)], p2)
        for (x, y, an) in SCAT:
            ln = 110 * ks
            _ray(ctx, [(x, y), (x + ln * math.cos(an), y + ln * math.sin(an))], 0.8 * p2 * ks, w=5)
        D.label(ctx, "millions of edges → light scattered everywhere", 0, -300, size=30, fg=INK, bg=SANDC, alpha=p2 * ks)
    if p3 > 0.03:
        D.rrect(ctx, -330, -200, 660, 400, 30); ctx.set_source_rgba(*QUARTZ, 0.25 * p3); ctx.fill_preserve()
        ctx.set_source_rgba(1, 1, 1, 0.9 * p3); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(-300, -170); ctx.line_to(-200, -170); ctx.set_source_rgba(1, 1, 1, 0.7 * p3); ctx.set_line_width(8); ctx.stroke()
        km = ease(clamp(prog(t, _wt(("slam", "melt"), s("slam") + 0.8), _wt(("slam", "melt"), s("slam") + 0.8) + 0.8), 0, 1))
        _ray(ctx, [(-460, 0), (lerp(-460, 460, km), 0)], p3)
        D.label(ctx, "glass: one piece, no inner edges", 0, -300, size=32, fg=INK, bg=QUARTZ, alpha=p3)
    if p4 > 0.03:
        kk = min(1, prog(t, _wt(("why", "snow"), s("why") + 2.4) - 1.4, _wt(("why", "snow"), s("why") + 2.4)))
        for (x, y, r, rot) in GRAINS[:40]:
            _grain(ctx, x * 0.55 - 150, y * 0.55 + 60, r * 0.6, rot, p4, fill=(1, 1, 1), fa=0.85)
        D.text(ctx, "crushed glass", -150, 260, 34, WHITE, alpha=p4)
        B.emoji(ctx, "🧂", 180, -20, 120, k=kk, alpha=p4)
        B.emoji(ctx, "❄️", 330, -20, 120, k=kk, alpha=p4)
        D.label(ctx, "same stuff, more surfaces = white", 0, -300, size=32, fg=INK, bg=WHITE, alpha=p4)
    ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
