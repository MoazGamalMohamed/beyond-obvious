# -*- coding: utf-8 -*-
"""FS-T091 — مات سوتر: a teenager was carried ~400 m by a tornado (2006) and set down alive with minor injuries.
Verified. Inline `tornado` scene + library interior + walk_land + stand_look. `python st_t091.py sheet OUT.png`."""
import math
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, col, lerp
from story_scenes import _actor


@E.scene("tornado")
def tornado(c, t, u, p):
    """A twister on the plains at dusk: a dark wobbling funnel from a heavy wall cloud down to a debris skirt, with
    flying debris. `fury` in [0,1] widens/darkens it. The beat `actor` can be lifted — set `lift` in [0,1] (with a
    `fall` pose) to raise the figure off the ground into the swirl."""
    S.sky(c, [(0.0, (60, 54, 64)), (0.5, (40, 36, 48)), (1.0, (22, 20, 28))])
    fury = p.get("fury", 0.6); gy = 1500; wob = 40 * math.sin(t * 2.2); fx = CX + wob
    S.soft_rect(c, 0, gy, W, H, (20, 18, 22), 0.96)                                       # ground
    S.soft_rect(c, fx - 320, 140, fx + 320, 300, (48, 44, 54), 0.5, blur=40)              # wall cloud
    topw = 210 * (0.6 + 0.6 * fury); botw = 66 * (0.6 + 0.8 * fury)                        # funnel
    fun = skia.Path(); fun.moveTo(fx - topw, 180); fun.quadTo(fx - botw * 2, 820, fx - botw, gy)
    fun.lineTo(fx + botw, gy); fun.quadTo(fx + botw * 2, 820, fx + topw, 180); fun.close()
    c.drawPath(fun, skia.Paint(AntiAlias=True, Color=col((28, 26, 34), 0.92)))
    S.soft_rect(c, fx - topw, 200, fx + topw, gy, (70, 64, 74), 0.12, blur=26)             # swirl haze
    S.glow(c, fx, gy - 20, 220 * fury, (64, 58, 60), 0.4)                                  # debris skirt
    for i in range(int(40 * fury)):                                                        # flying debris
        a = (t * 3 + i) * 0.6; rr = 120 + 90 * math.sin(i * 1.3)
        dx = fx + rr * math.cos(a); dy = gy - 40 - (i * 9 + t * 120) % 440
        S.blob(c, dx, dy, 5, 7, (122, 112, 112), 0.5)
    a = p.get("actor")
    if a and p.get("lift", 0) > 0.01:
        lift = p["lift"]; a = dict(a); a["x"] = (fx / W) + 0.05 * math.sin(t * 3)
        a["y"] = lerp(gy - 60, 520, lift); a["rot"] = 0.9
    _actor(c, t, u, a)


SPEC = {
    "pre": "FS-T091", "title": "Matt Suter — 2006", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "إعصار شال شاب من بيته وطيّره في الهوا مسافة طويلة... ونزّله على الأرض عايش",
        "٢٠٠٦ — شاب عايش في بيت متنقل، سمع صوت إعصار بيقرب بسرعة",
        "قبل ما يلحق يستخبى، الإعصار خطف البيت كله حواليه",
        "حاجة خبطته في راسه وأغمى عليه، والإعصار شاله في الهوا",
        "اتشال من على الأرض، ولفّ جوه دوامة الهوا العملاقة",
        "الإعصار طيّره مسافة بعيدة عن مكان بيته الأصلي",
        "في الآخر، نزّله على الأرض في غيط بعيد",
        "فاق لقى نفسه عايش، بجروح بسيطة، بعيد عن كل حاجة",
        "شاب طار في قلب إعصار مدمّر... ونزل على الأرض عايش",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "tornado", "audio": "hook", "cam": (CX, 1080), "fury": 0.9, "shake": 14, "shake_at": 0.35,
              "actor": {"pose": "fall", "x": 0.5, "y": 980, "s": 0.44, "fear": 0.5, "rim": "COLD"}, "lift": 0.5},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "tornado", "audio": "strike", "cam": (CX, 1080), "fury": 1.0, "shake": 22, "shake_at": 0.3,
              "flash": [0.1], "actor": None},
        "D": {"scene": "tornado", "audio": "build", "cam": (CX, 1040), "fury": 1.0, "shake": 10,
              "actor": {"pose": "fall", "x": 0.5, "y": 980, "s": 0.44, "fear": 0.6, "rim": "RED"}, "lift": 0.35},
        "E": {"scene": "tornado", "audio": "quiet", "cam": (CX, 980), "fury": 0.9,
              "actor": {"pose": "fall", "x": 0.5, "y": 980, "s": 0.44, "fear": 0.5, "rim": "COLD"}, "lift": 0.8},
        "F": {"scene": "tornado", "audio": "build", "cam": (CX, 980), "fury": 0.8,
              "actor": {"pose": "fall", "x": 0.5, "y": 980, "s": 0.44, "rim": "COLD"}, "lift": 0.9},
        "G": {"scene": "walk_land", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "ground": 1370,
              "actor": {"pose": "curl", "x": 0.5, "y": 1350, "s": 0.5, "rim": "AMBER"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "rays": True, "ground": 1370,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.52, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل عاش بقلب غيره بعد أول عملية زرع قلب في التاريخ"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
