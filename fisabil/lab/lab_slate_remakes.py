"""Remakes of lab episodes that under-performed. Same topic, study and music theme; a NEW opening
(first two seconds, first frame = cover) and a NEW title, under their own code FS-LRnnn (nnn = original),
so they never collide with the dated FS-L codes. The air day is set later by the release owner.
"""
from lab_kit import *

S = []
C = W / 2

def striped_cow(x, y, size, t0=0.0):
    """A cow painted with zebra stripes (the experiment itself), drawn as one sticker:
    the Twemoji cow, then black stripes clipped to the cow's own shape (SrcATop)."""
    def fn(c, u, d):
        k = back(lin(u, 0, 0.4))
        bob = math.sin(u * 3.2) * 10
        sweep = eout(lin(u, 0.1, 0.7))          # stripes are painted on, finished before 0.8 s
        c.saveLayer(None, None)
        emo(c, "🐄", x, y + bob, size * k)
        p = skia.Paint(AntiAlias=True, Color=rgb(INK, 255), BlendMode=skia.BlendMode.kSrcATop,
                       StrokeWidth=size * 0.055, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
        x0, x1 = x - size * 0.55, x + size * 0.55
        xs = x0 + (x1 - x0) * sweep
        for i in range(9):
            sx = x0 + (i + 0.5) * (x1 - x0) / 9
            if sx > xs: break
            path = skia.Path()
            path.moveTo(sx - size * 0.05, y + bob - size * 0.5)
            path.cubicTo(sx + size * 0.06, y + bob - size * 0.2, sx - size * 0.06, y + bob + size * 0.15,
                         sx + size * 0.04, y + bob + size * 0.5)
            c.drawPath(path, p)
        c.restore()
    return FN(fn, t0)

# ------------------------------------------------ FS-LR003 = remake of FS-L003 (Kojima et al., zebra-striped cows)
E(S, "remake", "mon", [
    ("الدبان بيهرب من البقرة دي… والسر في الخطوط!", cast(
        striped_cow(C, 930, 560),
        A("🪰", C, 930, 110, "orbit", 0.0, r=420, speed=2.6), A("🪰", C, 930, 95, "orbit", 0.0, r=470, speed=-2.0, phase=2.5),
        L("بقرة حقيقية!", C, 1400, 80, TOMATO, 0.3, "pill"))),
    ("البحث اتنشر سنة ٢٠١٩… وكسب جايزة إيج نوبل ٢٠٢٥", proof("PLOS ONE", 2019, "🇯🇵", "معهد أبحاث الزراعة - أيتشي",
        items=[A("🏆", 860, 420, 150, "wobble", 1.2)])),
    ("الهدف؟ الدبان اللي بيقرص البقر ويجننه", cast(
        A("🐄", C, 950, 360, "shake", amp=14),
        A("🪰", C, 950, 110, "orbit", 0.2, r=300, speed=3.0), A("🪰", C, 950, 100, "orbit", 0.4, r=260, speed=-2.4, phase=2),
        A("🪰", C, 950, 90, "orbit", 0.6, r=330, speed=2.0, phase=4), A("💢", 850, 640, 140, "pop", 0.8))),
    ("دهنوا البقر خطوط سودا وبيضا… وعدوا الدبان", cast(
        striped_cow(C, 950, 480, 0.2), A("🖌️", 860, 640, 170, "wobble", 0.2), A("🔢", 230, 640, 150, "pop", 0.8))),
    ("الدبان على الرجلين قل لأقل من النص", bars([("عادي", 87, "🐄", TOMATO), ("مخطط", 40, "🦓", MINT)], "",
        items=[L("كام دبانة على الرجلين؟", C, 330, 58, INK, 0, "card")])),
    ("وكمان هزت راسها وديلها أقل… بحوالي ٢٠٪", cast(
        striped_cow(C, 960, 480), A("🌿", 820, 1300, 150, "pop", 0.4), A("🪰", 160, 520, 90, "run", 0.3, to=(-120, 300), dur=1.5))),
    ("ونفس الفكرة نجحت على الخيل بغطا مخطط", cast(
        A("🐴", C, 950, 360, "bounce"), A("🦓", 230, 620, 150, "pop", 0.5), A("✅", 840, 620, 150, "zoom", 1.0))),
    ("بس البوية بتروح بعد كام يوم… ومحتاجة تتعاد", catch("هنلون كل أسبوع؟", "متأكد")),
], title="الدبان بيهرب من البقرة دي… ليه؟ 🐄",
   pin="لو عندك حل للدبان من غير رش… هتعمل إيه؟ 👇",
   src=("Kojima et al., PLOS ONE (2019); Ig Nobel Biology 2025", "https://doi.org/10.1371/journal.pone.0223447"),
   badge="متأكد", tease=("🔬", "بحث جديد طازة"), code="FS-LR003", n=134)
