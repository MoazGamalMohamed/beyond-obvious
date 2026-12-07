"""WL pilot B v2 (POP style): two islands 3.8 km apart, a whole day apart.

Facts: Little Diomede (USA, Alaska, UTC-9 in winter) and Big Diomede (Russia,
UTC+12) in the Bering Strait, ~3.8 km apart. The International Date Line runs
between them -> Big Diomede is 21 h ahead in winter (20 h when Alaska is on DST).
Mon 06:00 on Little Diomede = Tue 03:00 on Big Diomede. Nicknames: "Yesterday Isle"
(Little) and "Tomorrow Island" (Big).
Music: "Adventures in Adventureland" Kevin MacLeod (incompetech.com), CC BY 4.0.
"""
import json, os, math
import cairo
import wl_pop as P
import wl_props as R
import wl_kit as K
from core import W, H, prog, ease, ease_out, ease_out_back, clamp, lerp

L = json.load(open(os.path.join(P.ROOT, "lines.json")))
META = dict(id="WL-G01v2", title="Why These Two Islands Are a Whole Day Apart ⏰",
            music="Adventures_in_Adventureland.mp3", peak="b4",
            credit='Music: "Adventures in Adventureland" Kevin MacLeod (incompetech.com) Licensed under Creative Commons: By Attribution 4.0')
SCRIPT = [("line", k, L[k]) for k in ("b0", "b1", "b2", "b3", "b4", "b5", "b6")]

BLUE, ORANGE = (0.10, 0.45, 1.0), (1.0, 0.50, 0.12)
t_this = lambda tl: tl.word_t("b1", "this")
t_tue = lambda tl: tl.word_t("b4", "tuesday")


def watt(ctx, tl, t, x, y, s, mood="happy", pose="rest", look=(0, 0)):
    bounce = -abs(math.sin(t * 5.2)) * 14 * s
    K.watt(ctx, x, y + bounce, s, t, mouth=tl.mouth(t), mood=mood, look=look, pose=pose, lit=1.0)


def island(ctx, x, y, rx, ry, t=0.0):
    for k in range(3):                                    # foam rings
        a = 0.5 - 0.15 * k + 0.1 * math.sin(t * 2 + k)
        ctx.save(); ctx.translate(x, y + ry * 0.35); ctx.scale(rx * (1.12 + 0.08 * k), ry * (0.5 + 0.06 * k))
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, a * 0.5); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(x - rx, y + ry * 0.35)
    ctx.curve_to(x - rx * 0.9, y - ry * 0.9, x - rx * 0.2, y - ry * 1.1, x + rx * 0.2, y - ry)
    ctx.curve_to(x + rx * 0.7, y - ry * 0.9, x + rx, y - ry * 0.2, x + rx, y + ry * 0.35)
    ctx.close_path()
    g = cairo.LinearGradient(0, y - ry, 0, y + ry * 0.35)
    g.add_color_stop_rgb(0, 0.55, 0.75, 0.35); g.add_color_stop_rgb(1, 0.40, 0.33, 0.22)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*P.INK); ctx.set_line_width(7); ctx.stroke()
    ctx.save(); ctx.translate(x - rx * 0.05, y - ry * 0.85); ctx.scale(rx * 0.35, ry * 0.18)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(1, 1, 1); ctx.fill()


def sea(ctx, t, y0=900):
    g = cairo.LinearGradient(0, y0, 0, H)
    g.add_color_stop_rgb(0, 0.05, 0.60, 0.85); g.add_color_stop_rgb(1, 0.02, 0.30, 0.60)
    ctx.move_to(0, y0)
    for x in range(0, W + 30, 30):
        ctx.line_to(x, y0 + 10 * math.sin(x / 70 + t * 2.5))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source(g); ctx.fill()


def laser(ctx, t, t0, x=W / 2):
    k = ease_out(prog(t, t0, t0 + 0.35))
    if k <= 0:
        return
    y1 = H * k
    for lw, a in ((46, 0.25), (22, 0.6), (8, 1.0)):
        ctx.move_to(x, 0); ctx.line_to(x, y1)
        ctx.set_source_rgba(1.0, 0.85, 0.2, a); ctx.set_line_width(lw); ctx.stroke()


def flag(ctx, x, y, kind, s, t, t0):
    a = ease_out_back(prog(t, t0, t0 + 0.35), 2.0)
    if a <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    ctx.move_to(-40 * s, 30 * s); ctx.line_to(-40 * s, 150 * s); ctx.set_source_rgb(*P.INK); ctx.set_line_width(8); ctx.stroke()
    K._flag(ctx, 0, 0, kind, s)
    ctx.restore()


# ---------------- shots ----------------
def s_flash(ctx, t, lt, tl):
    R.calendar(ctx, 300, 820, "MON", "6:00", BLUE, t, 0.02, rot=-0.08)
    R.calendar(ctx, 780, 820, "TUE", "3:00", ORANGE, t, 0.12, rot=0.08)
    P.stamp(ctx, "SAME MOMENT?!", t, 0.05, W / 2, 1220, 120, P.YEL, box=P.INK)


def s_hook(ctx, t, lt, tl):
    sea(ctx, t, 1000)
    island(ctx, 250, 1000, 170, 150, t); island(ctx, 830, 1000, 190, 190, t)
    ctx.move_to(420, 1120); ctx.line_to(640, 1120)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(8); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
    P.stamp(ctx, "4 KM APART...", t, 0.72, W / 2, 330, 120, P.WHITE, box=P.INK)
    P.stamp(ctx, "...1 DAY APART!", t, tl.word_t("b0", "whole"), W / 2, 560, 120, P.YEL, box=(0.95, 0.2, 0.45), rot=0.04)


def s_globe(ctx, t, lt, tl):
    r = lerp(330, 470, ease(prog(lt, 0, 1.4)))
    K.globe(ctx, W / 2, 860, r, t, hotspot_ang=0.4)
    P.stamp(ctx, "DIOMEDE ISLANDS", t, tl.s("b1") + 0.15, W / 2, 300, 100, P.YEL, box=P.INK)
    P.emoji(ctx, "📍", W / 2 + r * 0.5, 860 - r * 0.62, 150, t, t0=tl.s("b1") + 0.3, bob=10)


def s_usa(ctx, t, lt, tl):
    sea(ctx, t, 1060)
    island(ctx, W / 2, 1060, 360, 300, t)
    flag(ctx, 380, 700, "US", 2.6, t, t_this(tl) + 0.05)
    watt(ctx, tl, t, 650, 1000, 0.8, "happy", "wave", look=(0.4, -0.2))
    P.stamp(ctx, "USA", t, t_this(tl) + 0.15, W / 2, 300, 170, P.WHITE, box=BLUE)


def s_russia(ctx, t, lt, tl):
    sea(ctx, t, 1060)
    island(ctx, W / 2, 1060, 400, 360, t)
    flag(ctx, 560, 640, "RU", 2.6, t, tl.s("b2") + 0.1)
    P.stamp(ctx, "RUSSIA", t, tl.word_t("b2", "russia"), W / 2, 280, 170, P.WHITE, box=(0.85, 0.1, 0.2))


def s_line(ctx, t, lt, tl):
    ctx.rectangle(0, 0, W / 2, H); ctx.set_source_rgba(*BLUE, 0.55); ctx.fill()
    ctx.rectangle(W / 2, 0, W / 2, H); ctx.set_source_rgba(*ORANGE, 0.55); ctx.fill()
    sea(ctx, t, 1080)
    island(ctx, 250, 1080, 170, 150, t); island(ctx, 830, 1080, 190, 190, t)
    laser(ctx, t, tl.s("b3") + 0.15)
    P.stamp(ctx, "INTERNATIONAL", t, tl.word_t("b3", "international"), W / 2, 300, 84, P.WHITE)
    P.stamp(ctx, "DATE LINE", t, tl.word_t("b3", "date"), W / 2, 420, 150, P.YEL)


def s_days(ctx, t, lt, tl):
    ctx.rectangle(0, 0, W / 2, H); ctx.set_source_rgba(*BLUE, 0.6); ctx.fill()
    ctx.rectangle(W / 2, 0, W / 2, H); ctx.set_source_rgba(*ORANGE, 0.6); ctx.fill()
    laser(ctx, t, tl.s("b4") - 1.0)
    R.calendar(ctx, 280, 640, "MON", "6:00", BLUE, t, tl.word_t("b4", "monday"), rot=-0.06)
    R.calendar(ctx, 800, 640, "TUE", "3:00", ORANGE, t, t_tue(tl), rot=0.06)
    P.burst_fx(ctx, 800, 640, t, t_tue(tl), dur=0.8, s=1.2)
    look = (-0.8 if t < t_tue(tl) else 0.8, -0.2)
    watt(ctx, tl, t, W / 2, 1360, 0.95, "shocked" if t >= t_tue(tl) else "happy", "shrug", look=look)


def s_hours(ctx, t, lt, tl):
    sea(ctx, t, 1080)
    island(ctx, 250, 1080, 170, 150, t); island(ctx, 830, 1080, 190, 190, t)
    P.stamp(ctx, "+21 HOURS!", t, tl.s("b5") + 0.05, W / 2, 400, 170, P.YEL, box=P.INK)
    P.stamp(ctx, "YESTERDAY ISLE", t, tl.word_t("b5", "yesterday"), 300, 790, 50, P.WHITE, box=BLUE, rot=-0.05, scene=True)
    P.stamp(ctx, "TOMORROW ISLAND", t, tl.word_t("b5", "tomorrow"), 745, 700, 50, P.WHITE, box=ORANGE, rot=0.05, scene=True)


def s_cta(ctx, t, lt, tl):
    ctx.rectangle(0, 0, W / 2, H); ctx.set_source_rgba(*BLUE, 0.55); ctx.fill()
    ctx.rectangle(W / 2, 0, W / 2, H); ctx.set_source_rgba(*ORANGE, 0.55); ctx.fill()
    laser(ctx, t, tl.s("b6") - 1.0)
    P.stamp(ctx, "WALK INTO", t, tl.s("b6") + 0.05, W / 2, 300, 120, P.WHITE, box=P.INK)
    P.stamp(ctx, "TOMORROW?", t, tl.word_t("b6", "tomorrow"), W / 2, 470, 150, P.YEL)
    watt(ctx, tl, t, W / 2, 1300, 1.1, "happy", "wave", look=(0.3, 0.2))
    P.emoji(ctx, "👇", 860, 1300, 130, t, t0=tl.word_t("b6", "below"), bob=18)


SHOTS = [
    dict(at=0.0, pal=7, bg="split", enter="punch", paint=s_flash, z=(1.12, 1.0)),
    dict(at=0.62, pal=8, bg="dots", enter="whip", dir=-1, paint=s_hook, z=(1.0, 1.08), f=(540, 1000), cu=1.25),
    dict(at="b1", pal=4, bg="burst", enter="wipe", paint=s_globe, z=(1.0, 1.15)),
    dict(at=t_this, pal=1, bg="stripes", enter="whip", paint=s_usa, z=(1.0, 1.06), f=(620, 1000)),
    dict(at="b2", pal=7, bg="stripes", enter="whip", paint=s_russia, z=(1.06, 1.0), f=(540, 960)),
    dict(at="b3", pal=8, bg="burst", enter="wipe", paint=s_line, z=(1.0, 1.06), f=(540, 1000), cu=1.3),
    dict(at="b4", pal=3, bg="burst", enter="flash", paint=s_days, z=(1.0, 1.06), shake=[(t_tue, 24)],
         f=(540, 900), cu=1.18, cuts=[t_tue]),
    dict(at="b5", pal=6, bg="burst", enter="whip", dir=-1, paint=s_hours, z=(1.0, 1.07), f=(540, 900), cu=1.15),
    dict(at="b6", pal=0, bg="burst", enter="punch", paint=s_cta, z=(1.0, 1.05), f=(540, 1150), cu=1.3),
]

SFX = [
    (0.0, "impact", 1.0), (0.0, "whoosh", 0.7), (0.62, "rewind", 0.9), (0.72, "pop", 0.8),
    (lambda tl: tl.word_t("b0", "whole"), "impact", 0.6),
    ("b1", "whoosh", 0.8), (lambda tl: tl.word_t("b1", "islands"), "pop", 0.6), (t_this, "whoosh", 0.8),
    ("b2", "whoosh", 0.8), ("b3", "zap", 0.9), (lambda tl: tl.word_t("b3", "date"), "impact", 0.5),
    ("b4", "riser", 0.8), ("b4", "impact", 0.8), (lambda tl: tl.word_t("b4", "monday"), "pop", 0.8), (t_tue, "boom", 1.0),
    ("b5", "whoosh", 0.8), (lambda tl: tl.word_t("b5", "tomorrow"), "ding", 0.7),
    ("b6", "pop", 0.9), (lambda tl: tl.word_t("b6", "below"), "ding", 0.7),
]


def cover(ctx):
    P.background(ctx, 0.4, 7, "split")
    R.calendar(ctx, 300, 930, "MON", "6:00", BLUE, 1.0, 0.0, rot=-0.08)
    R.calendar(ctx, 780, 930, "TUE", "3:00", ORANGE, 1.0, 0.0, rot=0.08)
    K.watt(ctx, W / 2, 1575, 1.0, 0.3, mouth=0.6, mood="shocked", look=(0.7, -0.4), pose="shrug", lit=1.0)
    P.stamp(ctx, "4 KM APART", 1.0, 0.0, W / 2, 400, 130, P.WHITE, box=P.INK, rot=-0.04)
    P.stamp(ctx, "1 DAY APART?!", 1.0, 0.0, W / 2, 585, 130, P.YEL, box=(0.95, 0.2, 0.45), rot=0.04)
    P.brand_tag(ctx)
