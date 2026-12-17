# -*- coding: utf-8 -*-
"""FS-T040 — بول تيمبلر: survived being taken into a hippopotamus's mouth to the waist on the Zambezi (1996),
lost an arm, lived. Verified. Custom hippo-on-river scene + hospital + stand_look. `python st_t040.py sheet OUT.png`."""
import math
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, INK, col, seg, eout, lerp


@E.scene("hippo")
def hippo(c, t, u, p):
    """A river at dusk with a huge hippo rising, jaws agape. `gape` in [0,1] opens the mouth; `hx` river position."""
    E.stage(c, p.get("sky", "DUSK"), t=t)
    S.glow(c, W * 0.5, 470, 300, p.get("glow", (150, 150, 120)), 0.2)
    for k, (yb, clr, amp, sp) in enumerate([(1180, (20, 36, 34), 22, 0.5), (1360, (10, 24, 22), 36, 0.8),
                                            (1560, (5, 14, 12), 56, 1.1)]):   # river swells
        path = skia.Path(); path.moveTo(-40, H)
        for x in range(-40, W + 60, 36):
            path.lineTo(x, yb + amp * math.sin(x * 0.006 + t * sp + k))
        path.lineTo(W + 40, H); path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=col(clr, 0.97)))
    story_scenes._actor(c, t, u, p.get("actor"))                       # the guide (drawn behind the water line)
    hx = p.get("hx", 0.5) * W; hy = 1200 + 14 * math.sin(t * 0.7); gape = p.get("gape", 0.0)
    def beast(cc):                                                     # hippo head + agape jaw
        cc.drawOval(skia.Rect.MakeLTRB(hx - 230, hy - 70, hx + 150, hy + 150), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        cc.save(); cc.translate(hx - 150, hy - 20); cc.rotate(-34 * gape)   # upper jaw lifts open
        cc.drawOval(skia.Rect.MakeLTRB(-150, -70, 60, 40), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        cc.restore()
        for ex in ((hx + 90, hy - 50), (hx + 120, hy - 10)):          # eyes/nostrils bumps on top
            cc.drawOval(skia.Rect.MakeLTRB(ex[0] - 22, ex[1] - 22, ex[0] + 22, ex[1] + 22), skia.Paint(Color=col(S.N.WHITE)))
    S.silo(c, beast, rim=p.get("brim", (235, 120, 90)), rim_a=0.5, tint=(10, 9, 8))
    if gape > 0.2:                                                     # dark maw
        S.glow(c, hx - 110, hy - 10, 70 * gape, (40, 10, 10), 0.8)
    S.glow(c, hx + 92, hy - 50, 16, (240, 90, 70), 0.5)               # eye-shine
    for i in range(6):                                                # splash
        S.blob(c, hx - 80 + 40 * math.sin(t * 3 + i), hy + 120 + 20 * math.sin(t * 4 + i), 12, 8, (180, 190, 190), 0.3 * gape, add=True)


GUIDE = {"pose": "stand", "x": 0.5, "y": 1240, "s": 0.5, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T040", "title": "Paul Templer — 1996", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "فرس نهر بلع راجل جوه بقّه لحد نص جسمه... وطلع حي يحكي",
        "١٩٩٦ — بول كان مرشد رحلات على نهر الزمبيزي في أفريقيا",
        "وهو بياخد مجموعة في قوارب، فرس نهر ضخم هجم فجأة",
        "الفرس فتح بقّه، وبلع بول لحد نص جسمه في لحظة",
        "سنانه الكبيرة قطّعت ضهره ودراعه جوه الضلمة والمية",
        "الفرس رماه من بقّه، وبول طلع على وش المية، بس رجع تاني وخطفه",
        "زمايله نطّوا عليه، وشدّوه من بقّ الفرس وطلّعوه على البر",
        "اتعالج شهور، وخسر دراعه، بس عاش رغم الإصابات الرهيبة",
        "راجل خرج من جوّ بقّ فرس نهر... وعاش يحكي الحكاية بنفسه",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.8},
    "beats": {
        "A": {"scene": "hippo", "audio": "hook", "cam": (CX, 1080), "hx": 0.5, "gape": 0.9, "actor": None},
        "B": {"scene": "hippo", "audio": "calm", "cam": (CX, 1080), "sky": "DAWN", "hx": 1.3, "actor": GUIDE},
        "C": {"scene": "hippo", "audio": "strike", "cam": (CX, 1060), "hx": 0.62, "gape": 0.5, "shake": 14, "shake_at": 0.5,
              "actor": dict(GUIDE, fear=0.5)},
        "D": {"scene": "hippo", "audio": "strike", "cam": (CX, 1080), "hx": 0.5, "gape": 1.0, "shake": 20, "shake_at": 0.3,
              "flash": [0.12], "actor": dict(GUIDE, pose="curl", x=0.44, fear=0.8)},
        "E": {"scene": "underwater", "audio": "quiet", "cam": (CX, 1120), "glow": (40, 20, 18),
              "actor": {"pose": "curl", "x": 0.5, "y": 1160, "s": 0.6, "fear": 0.7, "rim": "RED"}},
        "F": {"scene": "hippo", "audio": "fall", "cam": (CX, 1100), "hx": 0.58, "gape": 0.6, "shake": 10, "shake_at": 0.4,
              "actor": dict(GUIDE, pose="curl", x=0.46, fear=0.7)},
        "G": {"scene": "hippo", "audio": "build", "cam": (CX, 1060), "sky": "DUSK", "hx": 1.3,
              "actors": None, "actor": {"pose": "reach", "x": 0.5, "y": 1230, "s": 0.52, "reach": 0.5, "rim": "AMBER"}},
        "H": {"scene": "hospital", "audio": "rise", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.68, "rim": "COLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: عيلة عاشت ٤٠ سنة في غابة سيبيريا من غير ما تشوف بني آدم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
