"""Remakes of lab episodes that under-performed. Same topic, study and music theme; a NEW opening
(first two seconds, first frame = cover) and a NEW title, under their own code FS-L9nn (nn = original; digits only, release scripts need that),
so they never collide with the dated FS-L codes. The air day is set later by the release owner.
"""
from lab_kit import *

S = []
C = W / 2

def striped_cow(x, y, size, t0=0.0):
    """The experiment itself: a BLACK cow (Japanese Black, as in the study) with WHITE stripes painted on.
    Twemoji cow darkened to black, then white stripes clipped to the cow's own shape (SrcATop)."""
    dark = skia.ColorFilters.Matrix([0.16, 0, 0, 0, 0.02,  0, 0.16, 0, 0, 0.02,  0, 0, 0.16, 0, 0.03,  0, 0, 0, 1, 0])
    def fn(c, u, d):
        k = back(lin(u, 0, 0.4))
        bob = math.sin(u * 3.2) * 10
        sweep = eout(lin(u, 0.1, 0.7))          # stripes are painted on, finished before 0.8 s
        img = emoji_img("🐄", 640)
        sc = size * k / 640
        c.saveLayer(None, None)
        c.save(); c.translate(x, y + bob); c.scale(sc, sc)
        c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear),
                    skia.Paint(AntiAlias=True, ColorFilter=dark))
        c.restore()
        p = skia.Paint(AntiAlias=True, Color=rgb(WHITE, 255), BlendMode=skia.BlendMode.kSrcATop,
                       StrokeWidth=size * 0.032, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
        x0, x1 = x - size * 0.55, x + size * 0.55
        xs = x0 + (x1 - x0) * sweep
        for i in range(7):
            sx = x0 + (i + 0.5) * (x1 - x0) / 7
            if sx > xs: break
            path = skia.Path()
            path.moveTo(sx - size * 0.04, y + bob - size * 0.5)
            path.cubicTo(sx + size * 0.05, y + bob - size * 0.2, sx - size * 0.05, y + bob + size * 0.15,
                         sx + size * 0.03, y + bob + size * 0.5)
            c.drawPath(path, p)
        c.restore()
    return FN(fn, t0)

def fly_veer(sx, sy, tx, ty, ex, ey, size=170, t0=0.0, period=1.5, start=0.9):
    """A fly heads for the cow (target tx,ty), then turns away (exit ex,ey) - on a loop.
    start = scene time of the first pass (scene 0 is shown from scene time 0.9)."""
    def fn(c, u, d):
        if u < start: return
        q = ((u - start) % period) / period
        if q < 0.5:
            f = eout(q / 0.5); x, y = lerp(sx, tx, f), lerp(sy, ty, f); hx, hy = tx - sx, ty - sy
        else:
            f = ease((q - 0.5) / 0.5); x, y = lerp(tx, ex, f), lerp(ty, ey, f); hx, hy = ex - tx, ey - ty
        a = 255 if q < 0.85 else int(255 * (1 - (q - 0.85) / 0.15))
        emo(c, "🪰", x, y, size, rot=math.degrees(math.atan2(hy, hx)) + 90, a=a)
        if 0.45 < q < 0.7: text(c, "!", tx + 70, ty - 90, 130, TOMATO, "Black", stroke=6, scol=WHITE)
    return FN(fn, t0)

def cut(scene, seconds):
    scene.dur = seconds
    return scene

# ------------------------------------------------ FS-L903 (was FS-LR003) = remake of FS-L003 (Kojima et al., zebra-striped cows)
E(S, "remake", "mon", [
    ("الدبان بيهرب من البقرة دي!", cut(cast(
        striped_cow(C, 980, 864),
        fly_veer(1020, 640, 760, 800, 1140, 560, period=1.5, start=0.9),
        fly_veer(60, 700, 330, 860, -80, 620, period=1.5, start=1.5),
        L("بقرة حقيقية!", C, 1480, 80, TOMATO, 0.3, "pill")), 3.0)),
    ("الهدف؟ الدبان اللي بيقرص البقر ويجننه", cast(
        A("🐄", C, 950, 360, "shake", amp=14),
        A("🪰", C, 950, 110, "orbit", 0.2, r=300, speed=3.0), A("🪰", C, 950, 100, "orbit", 0.4, r=260, speed=-2.4, phase=2),
        A("🪰", C, 950, 90, "orbit", 0.6, r=330, speed=2.0, phase=4), A("💢", 850, 640, 140, "pop", 0.8))),
    ("دهنوا بقر أسود بخطوط بيضا… وعدوا الدبان", cast(
        striped_cow(C, 950, 700, 0.2), A("🖌️", 880, 560, 170, "wobble", 0.2), A("🔢", 200, 560, 150, "pop", 0.8))),
    ("الدبان على الرجلين قل لأقل من النص", bars([("عادي", 87, "🐄", TOMATO), ("مخطط", 40, "🦓", MINT)], "",
        items=[L("كام دبانة على الرجلين؟", C, 330, 58, INK, 0, "card")])),
    ("بحث في PLOS ONE سنة ٢٠١٩… وكسب إيج نوبل ٢٠٢٥", cut(proof("PLOS ONE", 2019, "🇯🇵", "معهد أبحاث الزراعة - أيتشي",
        items=[A("🏆", 860, 420, 150, "wobble", 0.6)]), 2.6)),
    ("وكمان هزت راسها وديلها أقل… بحوالي ٢٠٪", cast(
        striped_cow(C, 960, 700), A("🌿", 840, 1360, 150, "pop", 0.4), A("🪰", 160, 520, 90, "run", 0.3, to=(-120, 300), dur=1.5))),
    ("ونفس الفكرة نجحت على الخيل بغطا مخطط", cast(
        A("🐴", C, 950, 360, "bounce"), A("🦓", 230, 620, 150, "pop", 0.5), A("✅", 840, 620, 150, "zoom", 1.0))),
    ("بس البوية بتروح بعد كام يوم… ومحتاجة تتعاد", catch("هنلون كل أسبوع؟", "متأكد")),
], title="الدبان بيهرب من البقرة دي… ليه؟ 🐄",
   hook="الدبان بيهرب من البقرة دي… والسر في الخطوط!",
   pin="لو عندك حل للدبان من غير رش… هتعمل إيه؟ 👇",
   src=("Kojima et al., PLOS ONE (2019); Ig Nobel Biology 2025", "https://doi.org/10.1371/journal.pone.0223447"),
   badge="متأكد", tease=("🦓", ""), promise=False, code="FS-L903", n=134)
