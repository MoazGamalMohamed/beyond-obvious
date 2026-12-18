"""BO-102 (Sat Mar 6 2027): why a bruise turns purple, then green, then yellow (heme breakdown).

Claim: a bruise changes colour over about two weeks, purple/blue -> green -> yellow, before it fades.
Reason: a knock breaks small blood vessels and blood leaks into the tissue under the skin (red-purple, seen
through skin as blue-purple: haemoglobin). Clean-up white blood cells (macrophages) engulf the red cells and the
enzyme haem oxygenase turns the haem into green BILIVERDIN; biliverdin reductase then turns it into yellow
BILIRUBIN, which is carried away. So the colours are the steps of the body recycling spilled blood. Timing
varies a lot between people and places, so bruise colour can't be used to date a bruise exactly.
Sources: StatPearls "Bruising"/"Physiology, Bilirubin" (NCBI Bookshelf); Langlois & Gresham, Forensic Sci
Int 50, 227 (1991) on bruise colour and age.
Cover style: unfinished sentence + highlighted word + red arrow at the coloured bruise (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-102", hook="WHY A BRUISE TURNS\n*GREEN*, THEN YELLOW", hook_out=2.0, hook_y=250, bpm=108, peak="slam",
            cta_mark="why", comment="Why do bruises change color? 👇", cap_y=1330, cta_y=1200,
            next_tease="Those squiggles drifting across the sky? They're inside your eye.")

SCRIPT = [
    ("noodle", "I bumped my arm, and the bruise went purple, then green, then yellow!", {"id": "claim"}),
    ("pip", "That's your body recycling spilled blood. Each color is a different step.", {"id": "fact"}),
    ("noodle", "My bruise is a recycling plant?", {"id": "shock"}),
    ("pip", "A bump breaks tiny blood vessels, and blood leaks under the skin. That's the purple.", {"id": "test"}),
    ("pip", "Cleanup cells eat it, and turn the red pigment, hemoglobin, into a green one.", {"id": "build"}),
    ("noodle", "Green? From blood?", {"id": "ask"}),
    ("pip", "Then the green turns into a yellow pigment called bilirubin, and it gets carried away.", {"id": "slam"}),
    ("noodle", "Purple, green, yellow. It's a color countdown!", {"id": "wow"}),
    ("pip", "Hemoglobin, then biliverdin, then bilirubin. Yellow means it's nearly done.", {"id": "why", "caption": "Hemoglobin, then biliverdin, then bilirubin."}),
    ("noodle", "Wait. So a yellow bruise is the good news?", {"id": "loop"}),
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
    return [_wt(("fact", "recycling"), s("fact") + 1.6), _wt(("test", "purple"), s("test") + 4.0),
            _wt(("build", "green"), s("build") + 4.0), _wt(("slam", "bilirubin"), s("slam") + 3.0),
            _wt(("why", "yellow"), s("why") + 3.4)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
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
    D.vgrad(ctx, (0.98, 0.90, 0.86), (1.00, 0.96, 0.93), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.97, 0.88, 0.84); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.86, 0.74, 0.70); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 700, 600, -2.4, t, L=95)


SKIN = (0.98, 0.80, 0.66)
PURPLE, GREENB, YELLOWB = (0.45, 0.22, 0.55), (0.45, 0.62, 0.30), (0.88, 0.78, 0.30)


def _stage(t, tl):
    """0 = fresh purple, 1 = green, 2 = yellow, 3 = faded (drives the bruise colour); keyed to the spoken colours."""
    s = tl.s
    def run(line, base, extra=0.0):
        g = _wt((line, "green"), base + 1.0); y = _wt((line, "yellow"), base + 2.0)
        return ease(prog(t, g - 0.25, g + 0.15)) + ease(prog(t, y - 0.25, y + 0.15)) + extra
    if t >= s("wow"):                                                          # the countdown, then nearly gone
        return run("wow", s("wow")) + 0.6 * prog(t, s("why") + 3.0, s("loop") + 1.0)
    if t < s("fact"):
        return run("claim", s("claim") + 1.6)
    if t < s("build"):
        return 0.0
    g = _wt(("build", "green"), s("build") + 4.0); y = _wt(("slam", "yellow"), s("slam") + 2.6)
    return ease(prog(t, g - 0.4, g + 0.4)) + ease(prog(t, y - 0.4, y + 0.4))


def _bcol(st):
    cs = [PURPLE, GREENB, YELLOWB, SKIN]
    i = min(int(st), 2); f = st - i
    a, b = cs[i], cs[i + 1]
    return tuple(lerp(a[k], b[k], f) for k in range(3))


def _blob(ctx, cx, cy, r, col, alpha, seed=3):
    rng = __import__("random").Random(seed)
    pts = [(r * (0.82 + 0.3 * rng.random()), 2 * math.pi * j / 14) for j in range(14)]
    ctx.move_to(cx + pts[0][0] * math.cos(pts[0][1]), cy + pts[0][0] * 0.75 * math.sin(pts[0][1]))
    for rr, a in pts[1:] + pts[:1]:
        ctx.line_to(cx + rr * math.cos(a), cy + rr * 0.75 * math.sin(a))
    ctx.close_path(); ctx.set_source_rgba(*col, alpha); ctx.fill()


def arm_card(ctx, t, tl, a):
    """A forearm with a bruise cycling purple -> green -> yellow."""
    if a < 0.03:
        return
    st = _stage(t, tl)
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (1.0, 0.97, 0.95), lw=8)
    D.rrect(ctx, -400, -110, 800, 220, 110); D.fill_stroke(ctx, SKIN, lw=8)     # the forearm
    ctx.arc(390, 0, 120, -1.2, 1.2); D.fill_stroke(ctx, SKIN, lw=8)
    for k, al in ((1.25, 0.25), (1.0, 0.55), (0.7, 0.85)):
        _blob(ctx, -40, 0, 120 * k, _bcol(st), al)
    names = ["PURPLE", "GREEN", "YELLOW"]
    D.label(ctx, names[min(int(st + 0.5), 2)], 0, -260, size=46, fg=WHITE if st < 1.5 else INK,
            bg=_bcol(min(st, 2.0)))
    ctx.restore()


def skin_card(ctx, t, tl, a):
    """Cross-section: a vessel breaks, red cells leak out under the skin."""
    if a < 0.03:
        return
    s = tl.s
    kb = ease(prog(t, s("test") + 0.8, s("test") + 1.6))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (1.0, 0.97, 0.95), lw=8)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    ctx.rectangle(-440, -200, 880, 90); ctx.set_source_rgb(*SKIN); ctx.fill()       # skin
    ctx.rectangle(-440, -110, 880, 470); ctx.set_source_rgb(0.99, 0.88, 0.80); ctx.fill()
    D.text(ctx, "SKIN", -330, -160, 34, (0.55, 0.35, 0.30))
    ctx.rectangle(-440, 80, 880, 60); ctx.set_source_rgb(0.85, 0.20, 0.25); ctx.fill()  # vessel
    gap = 70 * kb
    ctx.rectangle(-gap / 2, 76, gap, 68); ctx.set_source_rgb(0.99, 0.88, 0.80); ctx.fill()
    rng = __import__("random").Random(102)
    for j in range(40):
        x = rng.uniform(-260, 260); y = rng.uniform(-90, 60); d = rng.random()
        k = clamp((kb - d * 0.6) / 0.4, 0, 1)
        if k > 0:
            ctx.arc(lerp(0, x, k), lerp(110, y, k), 13, 0, 2 * math.pi); ctx.set_source_rgb(0.72, 0.12, 0.22); ctx.fill()
    ctx.restore()
    D.label(ctx, "BLOOD LEAKS OUT", 0, -290, size=42, fg=WHITE, bg=(0.72, 0.12, 0.22), alpha=kb)
    D.label(ctx, "BROKEN VESSEL", 0, 220, size=36, fg=INK, bg=YELLOW, alpha=kb)
    ctx.restore()


def steps_card(ctx, t, tl, a):
    """The recycling line: hemoglobin (purple) -> biliverdin (green) -> bilirubin (yellow) -> gone."""
    if a < 0.03:
        return
    s = tl.s
    g = _wt(("build", "green"), s("build") + 4.0); y = _wt(("slam", "bilirubin"), s("slam") + 3.0)
    ks = [1.0, ease(prog(t, g - 0.3, g + 0.2)), ease(prog(t, y - 0.3, y + 0.2))]
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (1.0, 0.97, 0.95), lw=8)
    rows = [("hemoglobin", "day 1-2", PURPLE), ("biliverdin", "about day 5", GREENB), ("bilirubin", "about day 7-10", YELLOWB)]
    for j, (nm, day, col) in enumerate(rows):
        k = ks[j]
        if k < 0.02:
            continue
        y0 = -220 + 200 * j
        ctx.save(); ctx.translate(0, y0); ctx.scale(lerp(0.6, 1, k), lerp(0.6, 1, k))
        _blob(ctx, -260, 0, 80, col, k, seed=j + 5)
        D.text(ctx, nm, 40, -6, 56, INK, alpha=k, align="left") if False else D.text(ctx, nm, 120, 4, 56, INK, alpha=k)
        D.text(ctx, day, 120, 54, 32, (0.40, 0.40, 0.48), alpha=k)
        ctx.restore()
        if j < 2 and ks[j + 1] > 0.05:
            ctx.move_to(-260, y0 + 85); ctx.line_to(-260, y0 + 115); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
            ctx.move_to(-276, y0 + 108); ctx.line_to(-260, y0 + 128); ctx.line_to(-244, y0 + 108); ctx.stroke()
    D.label(ctx, "BLOOD BEING RECYCLED", 0, -320, size=38, fg=WHITE, bg=TEAL)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    arm_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))))
    skin_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    steps_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("wow") - 0.1, s("wow") + 0.2))))
    arm_card(ctx, t, tl, ease_out_back(prog(t, s("wow"), s("wow") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.4, s("loop") + 0.7))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
