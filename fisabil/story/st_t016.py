# -*- coding: utf-8 -*-
"""FS-T016 — جو سيمبسون (Touching the Void, 1985): broke his leg descending Siula Grande; his partner cut the
rope and he fell into a crevasse, then crawled ~8 km over 3 days back to camp and lived. Verified.
Library snow + crevasse + walk_land + stand_look. `python st_t016.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T016", "title": "Joe Simpson — Touching the Void, 1985", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "G",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "متسلق كسرت رجله فوق جبل عالي، وصاحبه قطع الحبل وسابه يقع... وعاش",
        "١٩٨٥ — جو وصاحبه سايمون طلعوا قمة جبل خطير في جبال الأنديز",
        "وهما نازلين، جو اتزحلق ووقع، ورجله اتكسرت والعضمة دخلت في ركبته",
        "سايمون ربطه بحبل وبدأ ينزّله شوية شوية في العاصفة",
        "بس جو اتعلّق فوق هاوية في الضلمة، وسايمون مكانش شايفه ولا سامعه",
        "بعد ساعات، وسايمون حاسس إنهم هيموتوا الاتنين، قطع الحبل",
        "جو وقع جوه شق تلج عميق، ومحدش يعرف إنه لسه عايش",
        "بدل ما يستسلم، زحف على رجله المكسورة ٣ أيام من غير أكل ولا مية",
        "وصل المعسكر قبل ما أصحابه يمشوا بساعات، بعد ما زحف ٨ كيلومتر على بطنه",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.4, "H": 4.4, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1000), "sky": "STORM",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "COLD", "fear": 0.4}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 980), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.38, 0.56], "y": 1360, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "snow", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "shake": 20, "shake_at": 0.45,
              "flash": [0.1], "actor": {"pose": "fall", "x": 0.5, "y": 1340, "s": 0.54, "rim": "COLD", "rot": 30}},
        "D": {"scene": "snow", "audio": "build", "cam": (CX, 1120), "sky": "STORM",
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}},
        "E": {"scene": "crevasse", "audio": "quiet", "cam": (CX, 980),
              "actor": {"pose": "fall", "x": 0.5, "y": 980, "s": 0.5, "rim": "COLD", "rot": 10}},
        "F": {"scene": "snow", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "shake": 12, "shake_at": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "crevasse", "audio": "quiet", "cam": (CX, 1160),
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.58, "rim": "COLD"}},
        "H": {"scene": "walk_land", "audio": "build", "cam": (CX, 1160), "sky": "STORM", "ground": 1400, "gcol": (24, 30, 48),
              "actor": {"pose": "curl", "x": 0.42, "y": 1380, "s": 0.56, "rim": "COLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: بحّار فضل ١٣٣ يوم لوحده على طوف صغير في المحيط"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
