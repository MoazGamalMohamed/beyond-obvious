# -*- coding: utf-8 -*-
"""FS-T065 — تيللي سميث: 10-year-old who recognised the tsunami warning signs in 2004 and got a beach cleared.
Verified. Library flood (wave) + crowd + stand_look. `python st_t065.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

GIRL = {"pose": "stand", "x": 0.5, "y": 1430, "s": 0.44, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T065", "title": "Tilly Smith — 2004", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "G",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "بنت عندها ١٠ سنين أنقذت ناس كتير على الشط... بدرس اتعلّمته قبلها بأسابيع",
        "٢٠٠٤ — تيللي كانت في إجازة مع عيلتها على شط في تايلاند",
        "لاحظت المية بترجع لورا من على الشط بشكل غريب، والسمك بيتنطّط",
        "افتكرت درس في المدرسة عن علامة بتسبق موجة عملاقة... تسونامي",
        "قالت لأهلها على طول: لازم نمشي من على الشط حالا",
        "أهلها صدّقوها، ونبّهوا اللي حواليهم، والناس ابتدت تجري",
        "بعد دقايق، موجة تسونامي هايلة ضربت الشط",
        "الشط ده بقى من الأماكن القليلة اللي محدش مات فيها",
        "بنت صغيرة بدرس مدرسة أنقذت أرواح كتير",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "flood", "audio": "hook", "cam": (CX, 1080), "sky": "STORM", "fluid": (40, 70, 95), "hit": 2.4,
              "shake": 16, "shake_at": 0.55, "actor": {"pose": "stand", "x": 0.72, "y": 1430, "s": 0.42, "fear": 0.4, "rim": "COLD"}},
        "B": {"scene": "stand_look", "audio": "calm", "cam": (CX, 1120), "sky": "DAWN", "ground": 1440, "gcol": (40, 46, 54),
              "actor": GIRL},
        "C": {"scene": "stand_look", "audio": "build", "cam": (CX, 1120), "sky": "DUSK", "ground": 1440, "gcol": (40, 46, 54),
              "actor": {"pose": "stand", "x": 0.5, "y": 1430, "s": 0.44, "head": 0.4, "rim": "AMBER"}},
        "D": {"scene": "stand_look", "audio": "build", "cam": (CX, 1100), "sky": "DUSK", "ground": 1440, "gcol": (40, 46, 54),
              "actor": {"pose": "stand", "x": 0.5, "y": 1430, "s": 0.44, "fear": 0.3, "rim": "AMBER"}},
        "E": {"scene": "crowd", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "n": 16, "seed": 5, "jig": 0.3,
              "actor": {"pose": "reach", "x": 0.5, "y": 1360, "s": 0.46, "reach": 0.5, "arms_up": 0.4, "rim": "AMBER"}},
        "F": {"scene": "crowd", "audio": "build", "cam": (CX, 1060), "sky": "STORM", "n": 18, "seed": 7, "jig": 0.6,
              "actor": {"pose": "walk", "walk_in": [0.5, 0.3], "y": 1360, "s": 0.46, "rim": "AMBER"}},
        "G": {"scene": "flood", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "fluid": (30, 60, 90), "hit": 1.6,
              "shake": 24, "shake_at": 0.4, "flash": [0.1], "actor": None},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "ground": 1440, "gcol": (40, 46, 54),
              "actor": {"pose": "stand", "x": 0.5, "y": 1430, "s": 0.44, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1440,
              "gcol": (40, 46, 54), "actor": {"pose": "stand", "x": 0.5, "y": 1420, "s": 0.5, "arms_up": 0.3, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست ماتت من زمان... بس خلاياها لسه بتنقذ العالم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
