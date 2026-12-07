"""WL pilot A v2 (POP style): one sheet of paper, folded 42 times, reaches the Moon.

Facts: thickness = 0.1 mm x 2^n. n=10 -> 10.2 cm; n=20 -> 105 m (~30 storeys);
n=30 -> 107 km (past the 100 km Karman line); n=42 -> 4.4x10^5 km > Moon (3.84x10^5 km).
Real-world record: 13 folds (St Mark's School, 2011; Britney Gallivan did 12 in 2002).
Music: "Voxel Revolution" Kevin MacLeod (incompetech.com), CC BY 4.0.
"""
import json, os, math
import wl_pop as P
import wl_props as R
import wl_kit as K
from core import W, H, prog, ease, ease_out, ease_out_back, clamp, lerp

L = json.load(open(os.path.join(P.ROOT, "lines.json")))
META = dict(id="WL-F01v2", title="Why One Sheet of Paper Could Reach the Moon 🌕",
            music="Voxel_Revolution.mp3", peak="a6",
            credit='Music: "Voxel Revolution" Kevin MacLeod (incompetech.com) Licensed under Creative Commons: By Attribution 4.0')
SCRIPT = [("line", k, L[k]) for k in ("a0", "a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8")]

hit = lambda tl: tl.word_t("a6", "moon")          # the moment the stack touches the Moon


def watt(ctx, tl, t, x, y, s, mood="happy", pose="rest", look=(0, 0), flip=False):
    bounce = -abs(math.sin(t * 5.2)) * 14 * s
    K.watt(ctx, x, y + bounce, s, t, mouth=tl.mouth(t), mood=mood, look=look, pose=pose, flip=flip, lit=1.0)


# ---------------- shots ----------------
def s_flash(ctx, t, lt, tl):                         # 0.55 s flash-forward of the climax
    R.moon(ctx, W / 2, 520, 360, t)
    R.tower(ctx, W / 2, H + 50, lerp(1500, 860, ease_out(prog(lt, 0, 0.3))), w=150)
    P.burst_fx(ctx, W / 2, 860, t, 0.18, dur=0.5, s=1.3)
    P.stamp(ctx, "42 FOLDS?!", t, 0.05, W / 2, 1240, 150, P.YEL, rot=-0.06)


def s_hook(ctx, t, lt, tl):
    P.emoji(ctx, "🌕", 830, 430, 260, t, t0=tl.s(0.62), bob=14)
    watt(ctx, tl, t, 480, 1330, 1.35, "shocked", "point_r", look=(0.5, -0.6))
    R.sheet(ctx, 700, 1040, 170, 220, rot=0.12)
    P.stamp(ctx, "PAPER = MOON?!", t, 0.75, W / 2, 250, 112, P.YEL, box=P.INK)


def s_fold(ctx, t, lt, tl):
    f = 0.5 - 0.5 * math.cos(lt * 5.0)                   # sheet keeps folding/unfolding
    R.sheet(ctx, W / 2, 760, 520, 660, rot=-0.05, fold=f)
    P.stamp(ctx, "x42", t, tl.word_t("a1", "forty"), 820, 420, 200, P.YEL, rot=0.12)
    watt(ctx, tl, t, 210, 1360, 0.75, "happy", "point_r", look=(0.6, -0.3))


def s_layers(ctx, t, lt, tl):
    t1, t2 = tl.word_t("a2", "once"), tl.word_t("a2", "again")
    n = 1 if t < t1 else (2 if t < t2 else 4)
    P.stamp(ctx, "0.1 MM", t, tl.s("a2") + 0.1, W / 2, 330, 120, P.WHITE, box=(0.95, 0.2, 0.45))
    R.slab_stack(ctx, W / 2, 1240, n, w=560, hh=70)
    P.stamp(ctx, f"{n} LAYER" + ("S" if n > 1 else ""), t, {1: tl.s("a2"), 2: t1, 4: t2}[n], W / 2, 640, 130, P.YEL)


def s_hand(ctx, t, lt, tl):
    P.emoji(ctx, "✋", 720, 860, 470, t, t0=tl.s("a3") + 0.15, rot=0.1)
    R.slab_stack(ctx, 300, 1180, 9, w=230, hh=40)
    P.stamp(ctx, "10 FOLDS: ~10 CM", t, tl.word_t("a3", "ten"), W / 2, 330, 104, P.YEL, box=P.INK)


def s_city(ctx, t, lt, tl):
    R.skyline(ctx, 1300, t)
    top = lerp(1300, 330, ease_out(prog(lt, 0.1, 1.4)))
    R.tower(ctx, 540, 1300, top, w=120)
    watt(ctx, tl, t, 410, 1310, 0.42, "shocked", "up", look=(0.4, -0.9))
    P.stamp(ctx, "20 FOLDS: 105 M", t, tl.s("a4") + 0.3, W / 2, 200, 104, P.WHITE, box=(0.1, 0.45, 1.0))


def s_space(ctx, t, lt, tl):
    R.earth_edge(ctx)
    R.tower(ctx, 540, H + 40, lerp(1300, 520, ease_out(prog(lt, 0, 1.2))), w=90)
    k = prog(lt, 0.1, 1.8)
    P.emoji(ctx, "🚀", lerp(120, 980, k), lerp(1150, 280, k), 190, t, t0=tl.s("a5"), rot=0.75)
    P.stamp(ctx, "30 FOLDS: 107 KM", t, tl.s("a5") + 0.2, W / 2, 260, 104, P.YEL, box=P.INK)
    P.stamp(ctx, "SPACE!", t, tl.word_t("a5", "space"), 300, 760, 120, P.WHITE, rot=-0.15)


def s_moon(ctx, t, lt, tl):
    ht = hit(tl)
    R.moon(ctx, W / 2, 470, 330 * (1 + 0.04 * math.sin(t * 3)), t, glow=1.2)
    tip = lerp(1500, 790, ease(prog(t, tl.s("a6"), ht)))
    R.tower(ctx, W / 2, H + 40, tip, w=120)
    P.burst_fx(ctx, W / 2, 790, t, ht, dur=0.8, s=1.4)
    P.stamp(ctx, "440,000 KM!", t, ht, W / 2, 1010, 128, P.YEL, box=(0.95, 0.2, 0.45))
    if t > ht:
        watt(ctx, tl, t, 870, 1430, 0.6, "happy", "up", look=(-0.3, -0.6))


def s_curve(ctx, t, lt, tl):
    R.growth_curve(ctx, t, ease(prog(lt, 0.0, 1.6)))
    P.stamp(ctx, "DOUBLING!", t, tl.s("a7") + 0.1, 560, 300, 130, P.WHITE, box=(0.95, 0.2, 0.45), rot=-0.04)
    P.stamp(ctx, "REAL RECORD: 13", t, tl.word_t("a7", "record"), W / 2, 560, 96, P.YEL, box=P.INK, rot=0.04)


def s_cta(ctx, t, lt, tl):
    P.stamp(ctx, "50 FOLDS = ?", t, tl.s("a8") + 0.05, W / 2, 360, 150, P.YEL, box=P.INK)
    P.emoji(ctx, "🤔", 820, 700, 220, t, t0=tl.s("a8") + 0.3, bob=10)
    watt(ctx, tl, t, 420, 1300, 1.05, "happy", "point_r", look=(0.3, 0.3))
    P.emoji(ctx, "👇", W / 2, 1390, 120, t, t0=tl.word_t("a8", "guess"), bob=18)


SHOTS = [
    dict(at=0.0, pal=5, bg="space", enter="punch", paint=s_flash, z=(1.12, 1.0)),
    dict(at=0.62, pal=0, bg="burst", enter="whip", dir=-1, paint=s_hook, z=(1.0, 1.10), f=(600, 1150)),
    dict(at="a1", pal=1, bg="stripes", enter="wipe", paint=s_fold, z=(1.0, 1.08), f=(520, 860), cu=1.3),
    dict(at="a2", pal=2, bg="dots", enter="punch", paint=s_layers, z=(1.05, 1.0), f=(540, 1080), cu=1.4,
         cuts=[lambda tl: tl.word_t("a2", "once"), lambda tl: tl.word_t("a2", "again")]),
    dict(at="a3", pal=3, bg="burst", enter="whip", dir=-1, paint=s_hand, z=(1.0, 1.1), f=(560, 930)),
    dict(at="a4", pal=4, bg="stripes", enter="wipe", paint=s_city, z=(1.08, 1.0), f=(470, 1120), cu=1.45),
    dict(at="a5", pal=5, bg="space", enter="whip", paint=s_space, z=(1.0, 1.12), f=(560, 820)),
    dict(at="a6", pal=7, bg="burst", enter="flash", paint=s_moon, z=(1.0, 1.06), shake=[(hit, 26)],
         f=(540, 740), cu=1.4, cuts=[hit]),
    dict(at="a7", pal=6, bg="dots", enter="wipe", paint=s_curve, z=(1.0, 1.06), f=(700, 820), cu=1.25),
    dict(at="a8", pal=3, bg="burst", enter="punch", paint=s_cta, z=(1.0, 1.05), f=(500, 1120), cu=1.3),
]

SFX = [
    (0.0, "impact", 1.0), (0.0, "whoosh", 0.7), (0.62, "rewind", 0.9), (0.75, "pop", 0.8),
    ("a1", "whoosh", 0.8), (lambda tl: tl.word_t("a1", "forty"), "impact", 0.6),
    ("a2", "pop", 0.8), (lambda tl: tl.word_t("a2", "once"), "pop", 0.8), (lambda tl: tl.word_t("a2", "again"), "pop", 0.9),
    ("a3", "whoosh", 0.8), ("a4", "whoosh", 0.8), ("a5", "whoosh", 0.8),
    ("a6", "riser", 0.8), ("a6", "impact", 0.8), (hit, "boom", 1.0),
    ("a7", "whoosh", 0.8), (lambda tl: tl.word_t("a7", "record"), "ding", 0.8),
    ("a8", "pop", 0.9), (lambda tl: tl.word_t("a8", "guess"), "ding", 0.7),
]


def cover(ctx):
    P.background(ctx, 0.4, 0, "burst")
    R.moon(ctx, 780, 640, 250, 0.0)
    R.tower(ctx, 780, H + 40, 760, w=110)
    K.watt(ctx, 380, 1540, 1.2, 0.3, mouth=0.6, mood="shocked", look=(0.6, -0.7), pose="point_r", lit=1.0)
    P.stamp(ctx, "1 PAPER", 1.0, 0.0, W / 2, 380, 150, P.YEL, box=P.INK, rot=-0.05)
    P.stamp(ctx, "= THE MOON?!", 1.0, 0.0, W / 2, 940, 120, P.WHITE, box=(0.95, 0.2, 0.45), rot=0.04)
    P.brand_tag(ctx)
