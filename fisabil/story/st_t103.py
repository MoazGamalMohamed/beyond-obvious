# -*- coding: utf-8 -*-
"""FS-T103 — ريتشارد ريسكورلا: drilled his company's staff to evacuate for years and led ~2,700 down the South
Tower on 9/11 before it fell. Verified. TASTEFUL: abstract tower + smoke + stairwell/evacuation interiors; NO
impact or collapse is depicted. Library tower + interior + crowd + bignum + stand_look. `python st_t103.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T103", "title": "Rick Rescorla", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل درّب موظفينه على الهروب لسنين... فأنقذ آلاف قبل ما البرج ينهار عليه",
        "ريتشارد كان مسؤول أمن في شركة كبيرة في برج عالي أوي",
        "كان مقتنع إن البرج في خطر، فخلّى الكل يتدرّبوا على الهروب على طول",
        "الناس اتضايقت من تدريباته اللي مابتخلصش، بس هو صمّم",
        "في يوم الكارثة، لما المبنى اتضرب، ناس قالوا للكل: خليكم مكانكم",
        "بس ريتشارد قال لا، وبدأ ينزّل موظفينه بالآلاف على طول",
        "بصوته الهادي، وبالميكروفون، طمّنهم ووداهم على السلالم",
        "نزّل آلاف من موظفين شركته لبرّ الأمان",
        "رجع يدوّر على الباقيين، وفضل جوّه لما البرج انهار... بطل",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.6, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "tower", "audio": "hook", "cam": (CX, 980), "smoke": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1430, "s": 0.34, "rim": "AMBER"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "crowd", "audio": "calm", "cam": (CX, 1120), "sky": "DUSK", "n": 10, "seed": 4,
              "actor": {"pose": "reach", "x": 0.5, "y": 1350, "s": 0.5, "reach": 0.6, "rim": "AMBER"}},
        "D": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "DUSK", "n": 12, "seed": 8,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.5, "rim": "AMBER"}},
        "E": {"scene": "tower", "audio": "strike", "cam": (CX, 960), "smoke": 0.85, "shake": 8, "shake_at": 0.3,
              "actor": None},
        "F": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "VOID", "n": 14, "seed": 2,
              "actor": {"pose": "reach", "x": 0.5, "y": 1350, "s": 0.5, "reach": 0.7, "rim": "GOLD"}},
        "G": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "VOID", "n": 16, "seed": 5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.5, "rim": "GOLD"}},
        "H": {"scene": "bignum", "audio": "peak", "cam": (CX, 980), "num": "٢٧٠٠",
              "label": "موظف نزّلهم لبرّ الأمان", "lit": (214, 176, 94)},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.34, "y": 1360, "s": 0.5, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.46, "y": 1360, "s": 0.54, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.58, "y": 1360, "s": 0.54, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.68, "y": 1360, "s": 0.5, "rim": "GOLD"}], "actor": None},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: متسلّق اتجرح وخسر صحابه فوق جبل متلج... وطلع منها عايش لوحده"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
