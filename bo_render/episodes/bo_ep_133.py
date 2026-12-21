"""BO-133 (Tue Apr 6 2027): which paper gives the worst paper cuts.

Claim: in lab tests on gelatin skin, paper about 65 microns thick (close to magazine pages) cut best, at a slant of ~20 degrees; ~30
micron paper buckles, and paper thicker than ~200 microns spreads the load and only dents.
Sources: S. F. Arnbjerg-Nielsen, M. D. Biviano, K. H. Jensen, "Competition between slicing and buckling underlies the erratic
nature of paper cuts", Phys. Rev. E 110, 025003 (2024); Physics World summary. Fingertip nerve density: Purves, Neuroscience.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_stage as S
from bo_stage import Shot, Stage, Actor, D, W, H, TAU, INK, WHITE, GOLD, TEAL, YELLOW, prog, ease, ease_out, ease_out_back, lerp, clamp, lin

META = dict(id="BO-133", hook="WHO MADE\nTHE *CUT?*", hook_out=2.3, hook_y=265, hook_size=120, bpm=104, peak="slam", clean_audio=True,
            next_tease="How can one bowl of water feel hot and cold?")
SCRIPT = [
    ("noodle", "Ow! One of these papers cut me!", {"id": "claim"}),
    ("pip", "Good news. Scientists already questioned the suspects.", {"id": "test"}),
    ("pip", "Suspect one: tissue paper. Too thin. It pushes, buckles, and gives up.", {"id": "thin"}),
    ("pip", "Suspect four: cardboard. Too thick. All it leaves is a dent.", {"id": "thick"}),
    ("noodle", "Then it's you, printer paper!", {"id": "guess"}),
    ("pip", "Close. The worst thickness is about sixty five microns.", {"id": "slam"}),
    ("pip", "That's a magazine page.", {"id": "mag"}),
    ("noodle", "The gossip magazine?!", {"id": "gossip"}),
    ("pip", "Stiff enough to push. Thin enough to slice. Worst of all, at a slant.", {"id": "why"}),
    ("noodle", "But it's tiny! Why does it hurt so much?", {"id": "hurt"}),
    ("pip", "Because your fingertips are packed with nerve endings.", {"id": "nerve"}),
    ("noodle", "Case closed. Hand me that report.", {"id": "loop"}),
]
SFX = [("claim", "ding_hi", 0.0), ("test", "pop"), ("thin", "whoosh", -0.1), ("thick", "whoosh", -0.1), ("guess", "pop"), ("slam", "whoosh", -0.1), ("mag", "ding_hi", 0.2), ("gossip", "pop"),
       ("why", "whoosh", -0.1), ("hurt", "pop"), ("nerve", "pop", 0.4), ("loop", "pop")]
SUS = (("TISSUE", (0.97, 0.98, 1.0)), ("MAGAZINE", (0.98, 0.35, 0.52)), ("PRINTER", (0.96, 0.96, 0.93)), ("CARDBOARD", (0.80, 0.58, 0.36)))


def _wall(ctx):
    ctx.rectangle(0, 0, 1700, 2300); ctx.set_source(lin(0, 0, 0, 1900, (0, (0.16, 0.20, 0.36)), (1, (0.30, 0.38, 0.56)))); ctx.fill()
    for i, y in enumerate(range(300, 1700, 150)):
        ctx.rectangle(0, y, 1700, 8 if i % 2 else 14); ctx.set_source_rgba(1, 1, 1, 0.30); ctx.fill(); D.text(ctx, f"{6.5 - i * 0.5:g}", 350, y - 36, 54, (0.75, 0.82, 0.95)); D.text(ctx, f"{6.5 - i * 0.5:g}", 1350, y - 36, 54, (0.75, 0.82, 0.95))
def _floor(ctx):
    ctx.rectangle(0, 0, 1900, 1100); ctx.set_source(lin(0, 0, 0, 800, (0, (0.36, 0.38, 0.48)), (1, (0.12, 0.13, 0.22)))); ctx.fill(); ctx.rectangle(0, 0, 1900, 10); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill()

def lineup(c, spot=None, blur=5):
    with c.plane(0.7) as ctx:
        S.layer(ctx, f"wall{blur}", _wall, -310, -190, 1700, 2300, blur=blur)
    with c.plane() as ctx:
        S.layer(ctx, "floor", _floor, -410, 1420, 1900, 1100)
        if spot is not None:
            ctx.move_to(spot - 60, -300); ctx.line_to(spot + 60, -300); ctx.line_to(spot + 260, 1540); ctx.line_to(spot - 260, 1540); ctx.close_path(); ctx.set_source(lin(0, -300, 0, 1540, (0, (1, 0.97, 0.8), 0.42), (1, (1, 0.97, 0.8), 0.10))); ctx.fill()
            ctx.save(); ctx.translate(spot, 1540); ctx.scale(270, 46); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.set_source_rgba(1, 0.97, 0.8, 0.30); ctx.fill()

def suspect(ctx, i, x, y, s, t, mood="neutral", look=(0, 0), sign=True):
    """A sheet of paper with a face, holding its name plate."""
    name, col = SUS[i]; w, h = (190, 330) if i != 3 else (230, 330); wob = {0: 0.05, 1: 0.02, 2: 0.02, 3: 0.0}[i] * math.sin(t * 3 + i)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); S.shadow(ctx, 0, 0, 130, 20, 0.4); ctx.rotate(wob)
    for sd in (-1, 1):
        ctx.move_to(sd * 42, -70); ctx.line_to(sd * 42, -6); ctx.line_to(sd * 42 + sd * 22, -6); ctx.set_line_join(1); ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(15); ctx.stroke()
    ctx.translate(0, -70)
    def sheet():
        q = 26 * math.sin(t * 4) if i == 0 else 6
        ctx.move_to(-w / 2, -h); ctx.curve_to(-w / 6, -h - q, w / 6, -h + q, w / 2, -h); ctx.curve_to(w / 2 + q, -h * 0.66, w / 2 - q, -h * 0.33, w / 2, 0); ctx.curve_to(w / 6, q, -w / 6, -q, -w / 2, 0); ctx.curve_to(-w / 2 - q, -h * 0.33, -w / 2 + q, -h * 0.66, -w / 2, -h); ctx.close_path()
    if i == 3:                                                                # corrugated edge gives the thickness away
        ctx.rectangle(w / 2 - 4, -h + 10, 42, h - 6); D.fill_stroke(ctx, (0.62, 0.42, 0.24), lw=8)
        for yy in range(int(-h) + 26, -10, 24):
            ctx.arc(w / 2 + 17, yy, 9, 0, math.pi); ctx.set_source_rgb(0.40, 0.25, 0.13); ctx.set_line_width(5); ctx.stroke()
    sheet(); ctx.set_source(lin(0, -h, 0, 0, (0, [min(1, k + 0.03) for k in col]), (1, [k * 0.82 for k in col]))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    if i == 1:
        D.text(ctx, "WOW!", 0, -h + 42, 62, YELLOW, INK, sw=12)
    if i == 2:
        for yy in range(6):
            ctx.rectangle(-66, -h + 26 + yy * 13, 132 - (yy % 3) * 24, 5); ctx.set_source_rgba(*INK, 0.35); ctx.fill()
    D._eyes(ctx, 36, -h * 0.60, 29, 34, look, D._blink(t, i * 0.9), mood, 1.0)
    if mood in ("worried", "smug", "sad", "angry"):
        D._brows(ctx, 36, -h * 0.60, 29, 34, mood, 0.9)
    D._mouth(ctx, 0, -h * 0.40, 0, mood, 0.9, w=26)
    if sign:
        D.font(ctx, 38); q = D.text_w(ctx, name) + 26; k = min(1, 236 / q); D.rrect(ctx, -q * k / 2, -92, q * k, 60, 8); D.fill_stroke(ctx, WHITE, lw=6); ctx.save(); ctx.translate(0, -62); ctx.scale(k, k); D.text(ctx, name, 0, 0, 38, INK); ctx.restore()
        for sd in (-1, 1):
            ctx.arc(sd * q * k / 2, -62, 13, 0, TAU); D.fill_stroke(ctx, INK, lw=2)
    ctx.restore()

XS = (150, 410, 670, 930)
N1 = Actor("noodle", [(None, dict(x=540, y=1660, s=0.95, mood="shocked", pose="up", look=(0, 0))), (("claim", "one"), dict(mood="angry", pose="hips", look=(0.3, -1), flip=False))])
def row(ctx, t, moods=("worried",) * 4, y=1440, look=(0, 0.8)):
    for i, x in enumerate(XS):
        suspect(ctx, i, x, y, 1.0, t, moods[i], look)
def s_claim(c, t):
    lineup(c)
    with c.plane() as ctx:
        row(ctx, t); N1.draw(c, t); k = 0.55 + 0.45 * math.sin(t * 14); x = 540 + 107 + 0
        if t < c.w("claim", "one"):
            S.glow(ctx, 650, 1455, 90 * (0.6 + 0.4 * k), (1, 0.1, 0.1), 0.95)
P2 = Actor("pip", [(None, dict(x=540, y=1640, s=1.15, mood="smug", pose="hips", look=(0, 0))), (("test", "questioned"), dict(pose="up", mood="deadpan", look=(0, -1)))])
def s_test(c, t):
    lineup(c, 540 + 390 * math.sin((t - c.t0) * 2.2))
    with c.plane() as ctx:
        row(ctx, t, ("worried", "smug", "worried", "deadpan")); P2.draw(c, t)

def _skin(ctx):
    ctx.move_to(0, 210); ctx.curve_to(500, 60, 1200, 60, 1700, 210); ctx.line_to(1700, 1300); ctx.line_to(0, 1300); ctx.close_path(); ctx.set_source(lin(0, 60, 0, 1200, (0, (1, 0.83, 0.36)), (0.25, GOLD), (1, (0.72, 0.38, 0.06)))); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    for i in range(9):
        ctx.move_to(0, 290 + i * 70); ctx.curve_to(500, 150 + i * 72, 1200, 150 + i * 72, 1700, 290 + i * 70); ctx.set_source_rgba(0.70, 0.36, 0.05, 0.30); ctx.set_line_width(9); ctx.stroke()

def press(c, t, i, thick, k, buckle=0.0, dent=0.0, slant=0.0, cut=0.0):
    """Extreme close-up: the edge of a sheet coming down on a fingertip (drawn as Noodle's skin, not to scale)."""
    lineup(c, None, 18)
    with c.plane() as ctx:
        S.layer(ctx, "skin", _skin, -310, 1060, 1700, 1300); x, y = 540, 1172 + 60 * dent
        if dent > 0.01:
            ctx.save(); ctx.translate(540, 1160); ctx.scale(200, 92 * dent); ctx.arc(0, 0, 1, 0, math.pi); ctx.restore(); ctx.set_source_rgb(0.34, 0.40, 0.58); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        ctx.save(); ctx.translate(x + 380 * math.tan(slant) * 0, y - lerp(520, 0, k)); ctx.rotate(slant); L = 900; col = SUS[i][1]
        P = [(buckle * 150 * math.sin(math.pi * q / 20) + buckle * 40 * math.sin(3 * math.pi * q / 20 + t * 5), -L * q / 20 * (1 - 0.14 * buckle) + cut * 120) for q in range(21)]
        for lw, cc in ((thick + 18, INK), (thick, col)):
            ctx.move_to(*P[0]); [ctx.line_to(*p) for p in P[1:]]; ctx.set_line_cap(0); ctx.set_line_join(1); ctx.set_source_rgb(*cc); ctx.set_line_width(lw); ctx.stroke()
        ctx.restore()
        if cut > 0.01:
            a = math.pi / 2 - slant; q = 120 * cut
            for lw, cc in ((26, (0.55, 0.05, 0.10)), (13, (0.95, 0.15, 0.20))):
                ctx.move_to(540, 1172); ctx.line_to(540 - math.cos(a) * q, 1172 + math.sin(a) * q); ctx.set_line_cap(1); ctx.set_source_rgb(*cc); ctx.set_line_width(lw); ctx.stroke()
            S.glow(ctx, 540, 1200, 260, (1, 0.1, 0.1), 0.5 * cut)

def verdict(c, spec, txt, bg, y=560):
    k = c.on(*spec)
    if k > 0.05:
        with c.plane() as ctx:
            ctx.save(); ctx.translate(540, y); ctx.scale(k, k); ctx.rotate(-0.05); D.label(ctx, txt, 0, 0, size=88, fg=WHITE, bg=bg); ctx.restore()

def s_thin(c, t):
    if t < c.w("thin", "too") - 0.05:
        lineup(c, XS[0])
        with c.plane() as ctx:
            row(ctx, t, ("worried", "smug", "worried", "deadpan"))
        return
    k = ease(prog(t, c.w("thin", "too") - 0.05, c.w("thin", "pushes"))); press(c, t, 0, 9, k, buckle=ease_out_back(prog(t, c.w("thin", "buckles") - 0.1, c.w("thin", "buckles") + 0.25)))
    verdict(c, ("thin", "gives"), "too thin", (0.20, 0.50, 0.85))
def s_thick(c, t):
    if t < c.w("thick", "too") - 0.05:
        lineup(c, XS[3])
        with c.plane() as ctx:
            row(ctx, t, ("smug", "smug", "worried", "worried"))
        return
    k = ease(prog(t, c.w("thick", "too") - 0.05, c.w("thick", "thick") + 0.1)); press(c, t, 3, 150, k, dent=ease_out(prog(t, c.w("thick", "thick"), c.w("thick", "dent"))))
    verdict(c, ("thick", "dent"), "too thick", (0.62, 0.38, 0.18), 420)

N5 = Actor("noodle", [(None, dict(x=330, y=1640, s=1.15, mood="angry", pose="point_r", look=(0.9, -0.3), rot=0.06))])
def s_guess(c, t):
    lineup(c, 780)
    with c.plane() as ctx:
        suspect(ctx, 2, 780, 1530, 1.55, t, "shocked", (-0.8, 0)); N5.draw(c, t)

def s_slam(c, t):
    """Real thicknesses side by side, to scale with each other."""
    lineup(c, None, 14); kk = c.w("slam", "worst")
    with c.plane() as ctx:
        ctx.rectangle(-400, -200, 1900, 2400); ctx.set_source_rgba(0.05, 0.06, 0.18, 0.45); ctx.fill()
        for j, (i, um) in enumerate(((0, 30), (1, 65), (2, 100), (3, 200))):
            y = 620 + j * 190; q = ease_out_back(prog(t, c.stage.starts[5] + 0.1 + j * 0.1, c.stage.starts[5] + 0.45 + j * 0.1)); h = um * 0.62; hot = i == 1 and t > kk
            if hot:
                S.glow(ctx, 600, y, 420, (1, 0.25, 0.3), 0.55 + 0.2 * math.sin(t * 10))
            ctx.rectangle(330, y - h / 2, 620 * q, h); D.fill_stroke(ctx, SUS[i][1], lw=6 if not hot else 10)
            D.text(ctx, {0: "tissue", 1: "magazine", 2: "printer", 3: "cardboard"}[i] if i != 1 or c.i == 6 else "?", 300, y, 50, YELLOW if hot else WHITE, INK, sw=13, align="right")
            if hot and c.i != 6:
                a = c.on("slam", "sixty"); ctx.save(); ctx.translate(690, y - 92); ctx.scale(max(0.05, a), max(0.05, a)); D.text(ctx, "65 microns", 0, 0, 84, YELLOW, INK, sw=22); ctx.restore()
        if c.i == 6:
            B.red_circle(ctx, 640, 810, 370, 74, t, 1.0, prog(t, c.t0, c.t0 + 0.35)); D.text(ctx, "65 microns", 690, 718, 84, YELLOW, INK, sw=22)

N8 = Actor("noodle", [(None, dict(x=300, y=1640, s=1.2, mood="shocked", pose="up", look=(0.9, -0.2)))])
def s_gossip(c, t):
    lineup(c, 760)
    with c.plane() as ctx:
        suspect(ctx, 1, 760, 1540, 1.75, t, "smug", (-0.7, 0)); N8.draw(c, t)

def s_why(c, t):
    k = ease(prog(t, c.t0, c.t0 + 0.4)); sl = 0.96 * ease(prog(t, c.w("why", "worst") - 0.1, c.w("why", "slant"))); cut = 0.45 * ease(prog(t, c.w("why", "slice") - 0.1, c.w("why", "slice") + 0.2)) + 0.55 * ease(prog(t, c.w("why", "slant"), c.w("why", "slant") + 0.25))
    press(c, t, 1, 26, k, slant=sl, cut=cut)
    if t > c.w("why", "slant"):
        with c.plane() as ctx:
            q = c.on("why", "slant"); ctx.arc(540, 1172, 250 * min(1, q), -math.pi / 2 + sl, -0.10); ctx.set_source_rgb(*YELLOW); ctx.set_line_width(12); ctx.stroke(); D.text(ctx, "slant", 850, 1010, 72, YELLOW, INK, sw=18)

N10 = Actor("noodle", [(None, dict(x=520, y=1660, s=1.55, mood="sad", pose=((-40, 60), (60, -110)), look=(0.7, -0.6)))])
def s_hurt(c, t):
    lineup(c, None, 12)
    with c.plane() as ctx:
        N10.draw(c, t); S.glow(ctx, 520 + 1.55 * 178, 1660 - 1.55 * 230, 130 * (1 + 0.2 * math.sin(t * 12)), (1, 0.1, 0.1), 0.95)

_r = S.rng(4); _NV = [(-280 + 56 * i + _r.uniform(-16, 16), _r.uniform(0, 1)) for i in range(30)]
def s_nerve(c, t):
    lineup(c, None, 18); k = prog(t, c.t0, c.w("nerve", "nerve"))
    with c.plane() as ctx:
        S.layer(ctx, "skin", _skin, -310, 760, 1700, 1300); ctx.rectangle(-310, 1800, 1700, 600); ctx.set_source_rgb(0.72, 0.38, 0.06); ctx.fill()
        for i, (x, ph) in enumerate(sorted(_NV)):
            top = 900 + 90 * ((x - 540) / 850) ** 2 + 40 * ph; y1 = 2100; q = ease_out(prog(k, i / 45, i / 45 + 0.35)); on = math.sin(t * 9 + ph * 20) > 0.2
            ctx.move_to(x, y1); ctx.curve_to(x + 60 * math.sin(i), 1600, x - 60 * math.sin(i * 2), 1300, x, lerp(y1, top, q)); ctx.set_line_cap(1); ctx.set_source_rgb(0.30, 0.10, 0.36); ctx.set_line_width(17); ctx.stroke_preserve(); ctx.set_source_rgb(*((1, 0.95, 0.5) if on else (0.86, 0.60, 0.95))); ctx.set_line_width(8); ctx.stroke()
            if q > 0.98:
                S.glow(ctx, x, top, 70, (1, 0.9, 0.4), 0.9 if on else 0.2); ctx.arc(x, top, 15, 0, TAU); D.fill_stroke(ctx, (1, 0.95, 0.5) if on else (0.86, 0.60, 0.95), lw=5)
        S.tag(ctx, "nerve endings", 540, 560, 560, 880, c.on("nerve", "nerve"), size=66)

N12 = Actor("noodle", [(None, dict(x=540, y=1660, s=0.95, mood="smug", pose="hips", look=(0, 0))), (("loop", "hand"), dict(pose="point_r", look=(0.9, -0.3)))])
def s_loop(c, t):
    lineup(c)
    with c.plane() as ctx:
        row(ctx, t, ("happy", "worried", "happy", "happy")); k = ease_out_back(prog(t, c.w("loop", "that"), c.w("loop", "that") + 0.4)); N12.draw(c, t)
        ctx.save(); ctx.translate(lerp(1400, 790, k), 1370); ctx.rotate(0.1); D.rrect(ctx, -90, -120, 180, 240, 8); D.fill_stroke(ctx, WHITE, lw=8); D.text(ctx, "REPORT", 0, -80, 38, (0.85, 0.15, 0.2))
        for i in range(6):
            ctx.rectangle(-66, -40 + i * 24, 132 - (i % 3) * 26, 8); ctx.set_source_rgba(*INK, 0.4); ctx.fill()
        ctx.restore()

STAGE = Stage([
    Shot(None, s_claim, ((1.12, 560, 1130), (1.0, 540, 1080)), keys=[(("claim", "one"), (1.05, 540, 1100))]),
    Shot(("test", -0.08), s_test, ((1.0, 540, 1080), (1.06, 540, 1100))),
    Shot(("thin", -0.08), s_thin, ((1.75, 260, 1240), (1.05, 540, 930)), keys=[(("thin", "too", -0.06), (1.85, 240, 1230)), (("thin", "too", -0.05), (1.0, 540, 960))]),
    Shot(("thick", -0.08), s_thick, ((1.75, 820, 1240), (1.05, 540, 930)), keys=[(("thick", "too", -0.06), (1.85, 840, 1230)), (("thick", "too", -0.05), (1.0, 540, 960))]),
    Shot(("guess", -0.06), s_guess, ((1.0, 540, 1100), (1.08, 580, 1120)), "left"),
    Shot(("slam", -0.08), s_slam, ((1.0, 540, 960), (1.06, 560, 930)), "zoom"),
    Shot(("mag", -0.05), s_slam, ((1.02, 520, 940), (1.08, 520, 900))),
    Shot(("gossip", -0.06), s_gossip, ((1.0, 540, 1100), (1.08, 560, 1110)), "right"),
    Shot(("why", -0.08), s_why, ((1.0, 540, 960), (1.12, 540, 1020)), "iris"),
    Shot(("hurt", -0.06), s_hurt, ((1.0, 540, 1120), (1.1, 580, 1160))),
    Shot(("nerve", -0.08), s_nerve, ((1.1, 560, 960), (1.0, 540, 960)), "zoom"),
    Shot(("loop", -0.08), s_loop, ((1.0, 540, 1080), (1.12, 560, 1130)), "left"),
], cap_y=1550, shakes=[(0.05, 0.35, 16), (("thick", "thick"), 0.25, 10), ("gossip", 0.3, 12), (("why", "slant"), 0.3, 12)],
   beats=[("claim", "one"), ("test", "questioned"), ("thin", "too"), ("thin", "buckles"), ("thin", "gives"), ("thick", "too"), ("thick", "dent"), ("slam", "worst"), ("slam", "sixty"), ("why", "slice"), ("why", "slant"), ("nerve", "nerve"), ("loop", "that")])

if __name__ == "__main__":
    B.main(sys.modules[__name__])
