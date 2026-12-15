# -*- coding: utf-8 -*-
"""FS-T107 — داشرات مانجي: 'the Mountain Man' who carved a road through a ridge by hand over ~22 years to
connect his village (1960–1982). Verified. Inline `mountain_carve` scene + library stand_look. Closes the
Dec 15 → Mar 31 arc. `python st_t107.py sheet OUT.png`."""
import math
import skia
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import S, W, H, CX, col
from story_scenes import _actor


@E.scene("mountain_carve")
def mountain_carve(c, t, u, p):
    """A man cutting a passage through a mountain by hand: two dark cliff masses with a V-notch between them that
    deepens as `cut` in [0,1] grows, a small figure at the rock face (the beat `actor`, a `reach`/`stand` pose),
    and a warm dust puff at the strike when `strike_f` in [0,1] pulses."""
    S.sky(c, [(0.0, (74, 62, 72)), (0.5, (50, 42, 52)), (1.0, (26, 22, 30))])
    cut = p.get("cut", 0.0); notch = 90 + 150 * cut
    mp = skia.Paint(AntiAlias=True, Color=col((18, 16, 20), 0.98))
    left = skia.Path(); left.moveTo(-40, H); left.lineTo(-40, 300); left.quadTo(CX - 360, 180, CX - notch, 540)
    left.lineTo(CX - notch, H); left.close(); c.drawPath(left, mp)
    right = skia.Path(); right.moveTo(W + 40, H); right.lineTo(W + 40, 300); right.quadTo(CX + 360, 180, CX + notch, 540)
    right.lineTo(CX + notch, H); right.close(); c.drawPath(right, mp)
    S.soft_rect(c, CX - notch, 540, CX + notch, H, (32, 27, 33), 0.55)                    # the cut passage floor
    a = p.get("actor"); _actor(c, t, u, a)
    sf = p.get("strike_f", 0.0)                                                           # warm dust puff at the strike
    if a and sf > 0.01:
        ax = a.get("x", 0.42) * W; ay = a.get("y", 1320)
        S.glow(c, ax + 46, ay - 70, 26 + 42 * sf, (205, 182, 150), 0.4 * sf)
        for i in range(int(10 * sf)):
            S.blob(c, ax + 46 + (hash(i) % 44 - 22), ay - 60 + (hash(i * 2) % 44), 4, 6, (184, 162, 142), 0.5 * sf)


SPEC = {
    "pre": "FS-T107", "title": "Dashrath Manjhi", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل كسر جبل كامل بمطرقة وإزميل ٢٢ سنة... عشان يفتح طريق ينقذ أهل قريته",
        "في قرية هندية، جبل ضخم كان بيعزل الناس عن أقرب مستشفى ومدرسة",
        "داشرات شاف غاليين عليه بيتعبوا ويموتوا عشان الطريق طويل حوالين الجبل",
        "قرر قرار جنوني: يكسر الجبل نفسه بإيده عشان يعمل طريق مختصر",
        "اشترى مطرقة وإزميل، وبدأ يدق في الصخر لوحده",
        "الناس ضحكت عليه، وقالوا مجنون، بس هو مافصلش",
        "فضل يدق في الجبل كل يوم، تحت الشمس والمطر، ٢٢ سنة",
        "في الآخر، فتح طريق جوّه الجبل، قصّر المسافة لناسه كتير",
        "راجل واحد بإرادته هزم جبل... وفتح طريق حياة لقرية كاملة",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.8},
    "beats": {
        "A": {"scene": "mountain_carve", "audio": "hook", "cam": (CX, 1080), "cut": 0.1, "strike_f": 0.8,
              "actor": {"pose": "reach", "x": 0.42, "y": 1330, "s": 0.5, "reach": 0.8, "rim": "AMBER"}},
        "B": {"scene": "mountain_carve", "audio": "calm", "cam": (CX, 1040), "cut": 0.05,
              "actor": {"pose": "stand", "x": 0.42, "y": 1330, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "mountain_carve", "audio": "build", "cam": (CX, 1060), "cut": 0.1,
              "actor": {"pose": "stand", "x": 0.42, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "D": {"scene": "mountain_carve", "audio": "build", "cam": (CX, 1080), "cut": 0.2, "strike_f": 0.9,
              "actor": {"pose": "reach", "x": 0.42, "y": 1330, "s": 0.5, "reach": 0.8, "rim": "AMBER"}},
        "E": {"scene": "mountain_carve", "audio": "quiet", "cam": (CX, 1080), "cut": 0.35, "strike_f": 0.7,
              "actor": {"pose": "reach", "x": 0.42, "y": 1330, "s": 0.5, "reach": 0.8, "rim": "AMBER"}},
        "F": {"scene": "mountain_carve", "audio": "build", "cam": (CX, 1080), "cut": 0.6, "strike_f": 0.9,
              "actor": {"pose": "reach", "x": 0.42, "y": 1330, "s": 0.5, "reach": 0.8, "rim": "AMBER"}},
        "G": {"scene": "mountain_carve", "audio": "rise", "cam": (CX, 1060), "cut": 0.85, "strike_f": 0.6,
              "actor": {"pose": "reach", "x": 0.42, "y": 1330, "s": 0.5, "reach": 0.8, "rim": "GOLD"}},
        "H": {"scene": "mountain_carve", "audio": "rise", "cam": (CX, 1040), "cut": 1.0, "sky": "DAWN",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.52, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "وبكرة حكاية جديدة تنقذ أو تبهر... تستناك"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
