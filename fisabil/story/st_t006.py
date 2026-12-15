# -*- coding: utf-8 -*-
"""FS-T006 — فيضان العسل الأسود في بوسطن ١٩١٩: a storage tank burst and sent a ~8 m wave of molasses through
the streets at ~60 km/h, killing 21 and injuring ~150. Verified. Library flood + a custom tank scene.
Captions use «٢١ شخص» (people-count rule). `python st_t006.py sheet OUT.png`.
"""
import math, skia
import story_engine as E
import story_scenes            # noqa: F401
from story_engine import S, W, H, CX, col, seg, eout, GOLD, INK, INK2


@E.scene("tank")
def tank(c, t, u, p):
    E.stage(c, p.get("sky", "DUSK"), ground_y=1460, ground_col=(14, 13, 11), t=t)
    for x in (W * 0.14, W * 0.86):                                      # city behind
        S.soft_rect(c, x - 110, 1460 - 480, x + 110, 1460, (10, 11, 17), 0.95)
    burst = p.get("burst", 0.0)
    cx, top, bot = CX, 560, 1460
    def draw(cc):                                                       # the giant tank (dark cylinder)
        cc.drawPath(skia.Path().addRoundRect(skia.Rect.MakeLTRB(cx - 300, top, cx + 300, bot), 40, 40) or skia.Path(),
                    skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
    S.silo(c, draw, rim=(180, 120, 70), rim_a=0.45, tint=INK2)
    for ry in range(int(top) + 60, int(bot), 150):                     # rivet highlights
        for rx in (cx - 280, cx + 280):
            S.glow(c, rx, ry, 10, (150, 110, 70), 0.4)
    if burst > 0.02:                                                   # cracks + a dark gush
        r = __import__("numpy").random.RandomState(3)
        for i in range(6):
            cpth = skia.Path(); x0 = cx + r.uniform(-260, 260); cpth.moveTo(x0, top + 200)
            for k in range(4):
                cpth.lineTo(x0 + r.uniform(-50, 50), top + 200 + k * 120 * burst)
            c.drawPath(cpth, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6,
                                        Color=col((40, 22, 10), 0.9 * burst)))
        gush = skia.Path(); gush.moveTo(cx - 200 * burst, bot - 40)
        gush.lineTo(cx + 200 * burst, bot - 40); gush.lineTo(cx + 420 * burst, H); gush.lineTo(cx - 420 * burst, H); gush.close()
        c.drawPath(gush, skia.Paint(AntiAlias=True, Color=col((50, 30, 14), 0.95 * burst)))
        if u < 0.5: S.flash(c, (1 - u / 0.5) * burst, (255, 220, 170))


SPEC = {
    "pre": "FS-T006", "title": "The Great Molasses Flood, 1919",
    "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "G",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "١٩١٩ — موجة عسل أسود طولها ٨ متر جرت في شوارع بوسطن وقتلت ٢١ شخص",
        "خزان عملاق مليان ملايين اللترات من العسل الأسود في قلب المدينة",
        "في يوم دافي، الخزان اتفرقع فجأة بصوت زي الرصاص",
        "موجة لزجة بسرعة ٦٠ كيلومتر في الساعة اكتسحت كل حاجة",
        "البيوت اتهدت، والعربيات اترمت، والناس غرقت في العسل",
        "العسل اللزج خلى الإنقاذ صعب — كل ما تتحرك تغرق أكتر",
        "٢١ شخص ماتوا، وأكتر من ١٥٠ اتجرحوا",
        "الناس قالت إن ريحة العسل فضلت في الحي عشرات السنين",
        "ولحد دلوقتي، الحادثة بتتدرس في كتب الهندسة",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.0, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.0, "H": 4.2, "I": 4.2, "Z": 5.6},
    "beats": {
        "A": {"scene": "flood", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "hit": 2.0, "fluid": (60, 36, 16),
              "actor": {"pose": "stand", "x": 0.72, "y": 1450, "s": 0.5, "fear": 0.6}},
        "B": {"scene": "tank", "audio": "calm", "cam": (CX, 1000), "sky": "DUSK"},
        "C": {"scene": "tank", "audio": "strike", "cam": (CX, 1000), "sky": "STORM", "burst": 1.0, "shake": 22, "shake_at": 0.4},
        "D": {"scene": "flood", "audio": "strike", "cam": (CX, 1040), "sky": "STORM", "hit": 1.6, "shake": 16, "shake_at": 1.0},
        "E": {"scene": "flood", "audio": "fall", "cam": (CX, 1080), "sky": "STORM", "hit": 0.6,
              "actor": {"pose": "reach", "x": 0.4, "y": 1440, "s": 0.52, "fear": 0.7}},
        "F": {"scene": "flood", "audio": "quiet", "cam": (CX, 1100), "sky": "STORM", "hit": 0.3,
              "actor": {"pose": "reach", "x": 0.5, "y": 1450, "s": 0.5}},
        "G": {"scene": "flood", "audio": "quiet", "cam": (CX, 1100), "sky": "STORM", "hit": 0.2},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1400, "gcol": (16, 14, 12),
              "actor": {"pose": "walk", "walk_in": [0.3, 0.55], "y": 1370, "s": 0.56}},
        "I": {"scene": "interior", "audio": "rise", "cam": (CX, 1000), "win": 0.74, "glows": [[0.3, 1200, 60, GOLD]],
              "actor": {"pose": "stand", "x": 0.42, "y": 1410, "s": 0.54}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: غلطة صغيرة في معمل أنقذت ملايين البشر"},
    },
}

if __name__ == "__main__":
    E.run(SPEC)
