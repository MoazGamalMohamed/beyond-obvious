# -*- coding: utf-8 -*-
"""FS-T007 — فليمنج والبنسلين ١٩٢٨: Alexander Fleming left bacteria dishes out over a holiday, returned to
find a mould (Penicillium) had killed the bacteria around it — the first antibiotic, which went on to save
millions. Verified. Library interior + a custom petri-dish close-up. `python st_t007.py sheet OUT.png`.
"""
import math, skia
import story_engine as E
import story_scenes            # noqa: F401
from story_engine import S, W, H, CX, CY, col, seg, smooth, eout, GOLD, PAPER, INK2, LEAF


@E.scene("petri")
def petri(c, t, u, p):
    S.sky(c, [(0.0, (14, 16, 24)), (1.0, (6, 7, 12))])
    S.soft_rect(c, 0, 1360, W, H, (10, 11, 16), 0.98)                   # bench
    cx, cy, R = CX, CY + 40, 430
    S.glow(c, cx, cy, R * 1.5, (60, 70, 90), 0.22)
    c.drawCircle(cx, cy, R, skia.Paint(AntiAlias=True, Color=col((22, 26, 32), 0.98)))   # dish
    c.drawCircle(cx, cy, R, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8,
                                       Color=col((120, 140, 160), 0.5)))
    r = __import__("numpy").random.RandomState(7)
    halo = p.get("halo", 0.0)                                           # size of the clear kill-zone
    mold = (cx - R * 0.42, cy - R * 0.1)
    for i in range(260):                                               # bacterial speckle (cleared near the mould)
        ang = r.uniform(0, 6.28); rr = R * math.sqrt(r.uniform(0, 1))
        x = cx + rr * math.cos(ang); y = cy + rr * math.sin(ang)
        d = math.hypot(x - mold[0], y - mold[1])
        if d < (120 + 180 * halo):                                     # inhibition zone: no bacteria
            continue
        S.blob(c, x, y, 3.0, 3.0, (150, 160, 170), 0.5)
    g = smooth(seg(u, 0.4, 2.0)) if p.get("grow") else 1.0             # the green mould
    S.glow(c, mold[0], mold[1], (120 + 60 * p.get("hero", 0)) * g, LEAF, 0.4 * g * (1 + p.get("hero", 0)))
    S.blob(c, mold[0], mold[1], 80 * g, 70 * g, (90, 150, 80), 0.9 * g)
    S.blob(c, mold[0], mold[1], 50 * g, 42 * g, (150, 200, 120), 0.8 * g)


SPEC = {
    "pre": "FS-T007", "title": "Fleming & penicillin, 1928",
    "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "I",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "عالم نسي طبق في معمله وسافر إجازة... والغلطة دي أنقذت ملايين البشر",
        "١٩٢٨ — ألكسندر فليمنج بيدرس بكتيريا خطيرة في لندن",
        "قبل الإجازة، ساب أطباق البكتيريا مكشوفة على الترابيزة بالغلط",
        "رجع لقى عفن أخضر نبت في واحد من الأطباق",
        "وحاجة غريبة: البكتيريا حوالين العفن... ماتت كلها",
        "العفن كان بيفرز مادة بتقتل الميكروب — أول مضاد حيوي في التاريخ",
        "سمّوه بنسلين، والدوا ده غيّر وش الطب للأبد",
        "في الحرب العالمية التانية، أنقذ حياة ملايين الجنود",
        "غلطة صغيرة، نسيان طبق، بقت أعظم اكتشاف طبي في القرن",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.0, "E": 4.2, "F": 4.6, "G": 4.0, "H": 4.2, "I": 4.4, "Z": 5.6},
    "beats": {
        "A": {"scene": "petri", "audio": "hook", "cam": (CX, CY), "halo": 0.9, "hero": 0.3},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1000), "win": 0.74, "glows": [[0.5, 1180, 70, GOLD]],
              "actor": {"pose": "stand", "x": 0.42, "y": 1410, "s": 0.54, "facing": 1}},
        "C": {"scene": "interior", "audio": "calm", "cam": (CX, 1000), "win": 0.74,
              "actor": {"pose": "walk", "walk_in": [0.5, 0.78], "y": 1410, "s": 0.52}},
        "D": {"scene": "petri", "audio": "build", "cam": (CX, CY + 40), "halo": 0.0, "grow": True},
        "E": {"scene": "petri", "audio": "build", "cam": (CX - 120, CY), "z0": 1.2, "zk": 0.1, "halo": 0.9},
        "F": {"scene": "petri", "audio": "rise", "cam": (CX, CY + 40), "halo": 1.0, "hero": 0.2},
        "G": {"scene": "interior", "audio": "rise", "cam": (CX, 1000), "win": 0.74, "glows": [[0.5, 1180, 90, GOLD]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1410, "s": 0.56}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "walk", "walk_in": [0.3, 0.55], "y": 1350, "s": 0.54, "rim": "GOLD"}},
        "I": {"scene": "petri", "audio": "peak", "cam": (CX, CY + 40), "halo": 1.0, "hero": 1.0},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ٣٣ عامل اتحبسوا تحت الأرض ٦٩ يوم... وعاشوا"},
    },
}

if __name__ == "__main__":
    E.run(SPEC)
