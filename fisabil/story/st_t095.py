# -*- coding: utf-8 -*-
"""FS-T095 — ويلز كراوثر: 'the man in the red bandana' who led people down and carried the injured out of the
South Tower on 9/11 before it fell. Verified. TASTEFUL: abstract tower silhouette + smoke + stairwell/evacuation
interiors; NO impact or collapse is ever depicted. Library tower + interior + crowd + rubble + stand_look.
`python st_t095.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T095", "title": "Welles Crowther", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "شاب بشال أحمر على وشّه رجع مرة ورا مرة لمبنى بينهار... وأنقذ ناس كتير قبل ما يروح",
        "ويلز كان شاب بيشتغل في برج عالي، ودايما معاه شال أحمر من صغره",
        "في يوم الكارثة، المبنى اتضرب، والدخان ملا الأدوار",
        "في قلب الفوضى، طلع شاب بيغطّي وشّه بشال أحمر",
        "بهدوء، دلّ الناس على طريق السلالم، وشال المتعورين على ضهره",
        "نزّل مجموعة لبرّ الأمان، وبعدين طلع تاني يجيب غيرهم",
        "رجع أكتر من مرة، ينقذ ناس تانيين من الدخان والنار",
        "المبنى انهار وهو جوّه بيساعد... وراح وهو بطل",
        "ناس كتير عاشوا بسبب شاب محدش كان يعرفه بشال أحمر على وشّه",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.6, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "tower", "audio": "hook", "cam": (CX, 980), "smoke": 0.6,
              "actor": {"pose": "stand", "x": 0.5, "y": 1430, "s": 0.34, "rim": "RED"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "RED"}},
        "C": {"scene": "tower", "audio": "strike", "cam": (CX, 960), "smoke": 0.85, "shake": 8, "shake_at": 0.3,
              "actor": None},
        "D": {"scene": "interior", "audio": "build", "cam": (CX, 1080), "win": 0.2,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "RED"}},
        "E": {"scene": "interior", "audio": "quiet", "cam": (CX, 1080), "win": 0.2,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1330, "s": 0.5, "head": 0.3, "rim": "RED"}},
        "F": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "VOID", "n": 10, "seed": 5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1350, "s": 0.5, "reach": 0.6, "rim": "RED"}},
        "G": {"scene": "rubble", "audio": "build", "cam": (CX, 1120), "beam": 0.3,
              "actor": {"pose": "reach", "x": 0.5, "y": 1320, "s": 0.5, "reach": 0.7, "rim": "RED"}},
        "H": {"scene": "tower", "audio": "rise", "cam": (CX, 980), "smoke": 1.0, "actor": None},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.34, "y": 1360, "s": 0.5, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.46, "y": 1360, "s": 0.54, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.58, "y": 1360, "s": 0.54, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.68, "y": 1360, "s": 0.5, "rim": "GOLD"}], "actor": None},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: دب هاجم راجل مرتين في يوم واحد... وصوّر نفسه بعدها"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
