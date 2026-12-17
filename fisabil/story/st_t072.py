# -*- coding: utf-8 -*-
"""FS-T072 — إيفان مونسِناك: pulled alive from the rubble ~27 days after the 2010 Haiti earthquake. Verified.
Library rubble + crowd + stand_look. `python st_t072.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

EM = {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.54, "rim": "COLD"}
SPEC = {
    "pre": "FS-T072", "title": "Evan Muncie — 2010", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "زلزال ضرب مدينة كاملة... وبعد حوالي شهر طلّعوا راجل عايش من تحت الأنقاض",
        "٢٠١٠ — زلزال مدمّر ضرب هايتي، ووقّع آلاف المباني في لحظات",
        "إيفان، بيّاع بسيط في السوق، اتحبس تحت ركام ضخم",
        "فضل في حتة ضيقة تحت الخرسانة، في ضلمة كحل",
        "عاش على شوية مية وسخة كانت بتنقّط جنبه، ومافيش أكل تقريبا",
        "فوق، المدينة كانت في فوضى، ومحدش عارف إنه لسه عايش",
        "جسمه ضعف أوي، بس قلبه فضل شغّال بمعجزة",
        "بعد أسابيع طويلة، لقيوه عايش، وطلّعوه والكل مش مصدق",
        "راجل عاش أسابيع تحت مدينة منهارة... وطلع عشان كان عايز يعيش",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "rubble", "audio": "hook", "cam": (CX, 1040), "shake": 20, "shake_at": 0.4, "flash": [0.15],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "fear": 0.4, "rim": "COLD"}},
        "B": {"scene": "rubble", "audio": "strike", "cam": (CX, 1020), "shake": 24, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "curl", "x": 0.5, "y": 1340, "s": 0.5, "fear": 0.7, "rim": "RED"}},
        "C": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1120), "actor": EM},
        "D": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.54, "rim": "COLD"}},
        "E": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1140),
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.54, "reach": 0.2, "rim": "COLD"}},
        "F": {"scene": "crowd", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "n": 14, "seed": 8, "jig": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "rubble", "audio": "build", "cam": (CX, 1120),
              "actor": {"pose": "reach", "x": 0.5, "y": 1320, "s": 0.54, "reach": 0.4, "rim": "AMBER"}},
        "H": {"scene": "crowd", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "n": 16, "seed": 3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل طلع عايش من انفجار بركان قتل مدينة كاملة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
