# -*- coding: utf-8 -*-
"""FS-T028 — لينكولن هول: declared dead near Everest's summit (2006), found alive the next morning and rescued.
Verified. Library snow + walk_land + stand_look. `python st_t028.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T028", "title": "Lincoln Hall — Everest, 2006", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "متسلّق بلّغوا أهله إنه مات فوق إيفرست وسابوه ليلة كاملة في البرد... فلقاه فريق تاني الصبح قاعد وبيتكلم",
        "٢٠٠٦ — لينكولن، متسلّق مخضرم، وصل قمة إيفرست وبدأ ينزل",
        "فجأة، مخه بدأ يتوّه من قلّة الأكسجين، ووقع ماقدرش يتحرك",
        "فريقه حاول ينزّله ساعات، وفي الآخر بلّغوا إنه مات",
        "سابوه فوق على ارتفاع ٨٧٠٠ متر، في برد قاتل وضلمة",
        "قضى الليل كله لوحده، من غير خيمة ولا أكسجين، والحرارة تحت الصفر بكتير",
        "الصبح، فريق تاني كان طالع لقاه قاعد... عايش، وبيتكلم",
        "ساعدوه ينزل خطوة خطوة، وأنقذوا حياته في آخر لحظة",
        "اللي أعلنوا موته بالليل، لقوه عايش الصبح على سطح العالم",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.0, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1000), "sky": "STORM",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD", "fear": 0.4}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 980), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.4, 0.56], "y": 1360, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "snow", "audio": "strike", "cam": (CX, 1040), "sky": "STORM", "shake": 12, "shake_at": 0.4,
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.52, "rim": "COLD"}},
        "D": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM",
              "actor": {"pose": "curl", "x": 0.44, "y": 1370, "s": 0.52, "rim": "COLD"}},
        "E": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "VOID",
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.52, "rim": "COLD"}},
        "F": {"scene": "snow", "audio": "quiet", "cam": (CX, 1140), "sky": "STORM",
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.52, "rim": "COLD"}},
        "G": {"scene": "snow", "audio": "build", "cam": (CX, 1080), "sky": "DAWN",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "GOLD"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1120), "sky": "DAWN", "ground": 1390, "gcol": (28, 34, 52),
              "actor": {"pose": "walk", "walk_in": [0.34, 0.56], "y": 1360, "s": 0.54, "rim": "COLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست فضلت ٤١ يوم لوحدها في المحيط بعد إعصار"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
