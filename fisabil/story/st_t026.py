# -*- coding: utf-8 -*-
"""FS-T026 — دوغلاس موسون: on a 1912-13 Antarctic trek he lost both companions (one down a crevasse with the food,
one to illness) and walked ~160 km back alone, surviving a fall into a crevasse. Verified. Library snow + crevasse
+ walk_land + stand_look. `python st_t026.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T026", "title": "Douglas Mawson — Antarctica, 1912", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "مستكشف في القطب الجنوبي مات رفقاه، ووقع في شقوق التلج... فمشي لوحده شهر ورجع",
        "١٩١٢ — موسون وراجلين معاه طلعوا رحلة استكشاف في جليد أنتاركتيكا",
        "فجأة، واحد منهم وقع مع الكلاب وأغلب الأكل في شق تلج عميق واختفى",
        "فضل موسون وصاحبه بأقل أكل، يمشوا مئات الكيلومترات ورا قاعدتهم",
        "صاحبه التاني مرض وضعف، ومات في الطريق من الجوع والبرد",
        "موسون فضل لوحده، جلده بيتقشّر، ورجليه مليانة جروح",
        "وهو ماشي، وقع هو كمان في شق تلج، واتعلّق من حبل فوق الهاوية",
        "بآخر قوته، طلع نفسه من الحفرة، وكمّل ماشي لوحده",
        "مشي حوالي شهر لوحده في أقسى برية، ووصل قاعدته بأعجوبة",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.4, "H": 4.4, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1000), "sky": "STORM",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD", "fear": 0.3}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 980), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.38, 0.58], "y": 1360, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "crevasse", "audio": "strike", "cam": (CX, 1000), "shake": 18, "shake_at": 0.4, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 980, "s": 0.5, "rim": "COLD", "rot": 20}},
        "D": {"scene": "snow", "audio": "build", "cam": (CX, 980), "sky": "STORM",
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1360, "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM",
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.52, "rim": "COLD"}},
        "F": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.42, 0.56], "y": 1360, "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "crevasse", "audio": "strike", "cam": (CX, 1080), "shake": 12, "shake_at": 0.4,
              "actor": {"pose": "curl", "x": 0.5, "y": 1000, "s": 0.5, "rim": "COLD"}},
        "H": {"scene": "walk_land", "audio": "build", "cam": (CX, 1120), "sky": "STORM", "ground": 1400, "gcol": (24, 30, 48),
              "actor": {"pose": "walk", "walk_in": [0.36, 0.56], "y": 1360, "s": 0.52, "rim": "COLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ضابط واحد منع حرب نووية كانت هتنهي البشرية"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
