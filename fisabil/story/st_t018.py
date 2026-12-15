# -*- coding: utf-8 -*-
"""FS-T018 — بيك ويذرز: declared dead in the 1996 Everest disaster, he regained consciousness hours later and
walked to camp; lost a hand and his nose to frostbite but lived. Verified. Library snow + walk_land + stand_look.
`python st_t018.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T018", "title": "Beck Weathers — Everest, 1996", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "متسلق قالوا إنه مات فوق قمة إيفرست... وبعد ساعات، قام ومشي لوحده",
        "١٩٩٦ — في أسوأ كارثة في تاريخ جبل إيفرست، عاصفة تلجية ضربت المتسلقين",
        "بيك، دكتور أمريكي، اتاه في العاصفة، وعينيه عميت من البرد",
        "وقع في التلج، ودرجة الحرارة نزلت تحت الصفر بكتير",
        "فريق الإنقاذ لقاه متجمد، وقالوا إنه ميّت، وسابوه عشان ينقذوا غيره",
        "فضل مرمي في العاصفة ساعات، ومحدش متوقع إنه يصحى",
        "بس فجأة، بيك فتح عينيه، وقام لوحده في نص اللا شيء الأبيض",
        "مشي بإحساسه بس، لحد ما وصل الخيمة قدام أصحابه المصدومين",
        "خسر إيده وأنفه من الصقيع، بس عاش، بعد ما كان ميّت ساعات",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.0, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1000), "sky": "STORM",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD", "fear": 0.4}},
        "B": {"scene": "snow", "audio": "build", "cam": (CX, 1000), "sky": "STORM",
              "actor": {"pose": "walk", "walk_in": [0.4, 0.56], "y": 1360, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "snow", "audio": "strike", "cam": (CX, 1040), "sky": "STORM", "shake": 10, "shake_at": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD", "fear": 0.8}},
        "D": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM",
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.54, "rim": "COLD"}},
        "E": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM",
              "actor": {"pose": "curl", "x": 0.4, "y": 1370, "s": 0.5, "rim": "COLD"}},
        "F": {"scene": "snow", "audio": "quiet", "cam": (CX, 1140), "sky": "DUSK",
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.54, "rim": "COLD"}},
        "G": {"scene": "snow", "audio": "build", "cam": (CX, 1080), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390, "gcol": (24, 30, 48),
              "actor": {"pose": "walk", "walk_in": [0.32, 0.56], "y": 1360, "s": 0.54, "rim": "COLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: طيارة وقعت في جبال الأنديز، والناجين عاشوا ٧٢ يوم في التلج"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
