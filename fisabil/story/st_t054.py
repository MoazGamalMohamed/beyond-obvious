# -*- coding: utf-8 -*-
"""FS-T054 — أليكسي ليونوف: first spacewalk (1965); his suit ballooned and he barely re-entered the airlock.
Verified. Library space (craft + earth) + stand_look. `python st_t054.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

FLOAT = {"pose": "reach", "x": 0.4, "y": 720, "s": 0.4, "reach": 0.4, "rim": "COLD"}
SPEC = {
    "pre": "FS-T054", "title": "Alexei Leonov — 1965", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "أول راجل يمشي في الفضا كان قرّب مايرجعش... بدلته اتنفخت وحبسته بره",
        "١٩٦٥ — أليكسي كان أول إنسان يخرج من مركبة فضا للفضا المفتوح",
        "طلع برّه بحبل، وعام فوق الأرض الزرقا، لحظة تاريخية",
        "بس في الفراغ، بدلته اتنفخت زي البالون من غير ضغط حواليها",
        "البدلة كبرت لدرجة إنه مش قادر يدخل من باب المركبة",
        "الأكسجين بيقل، وجسمه بيسخن، والوقت بيخلص",
        "أخد قرار جريء: طلّع شوية هوا من بدلته عشان تصغّر",
        "دخل بالعافية، وهو تعبان أوي، بس وصل سالم",
        "أول مشية في الفضا كانت كمان أول مرة حد يفلت من الموت في الفراغ",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "space", "audio": "hook", "cam": (CX, 760), "craft": (0.62, 0.42, 0.7), "earth": (0.5, 1.3, 1.35),
              "actor": dict(FLOAT, fear=0.4)},
        "B": {"scene": "space", "audio": "calm", "cam": (CX, 760), "craft": (0.64, 0.4, 0.7), "earth": (0.5, 1.3, 1.4),
              "actor": {"pose": "stand", "x": 0.4, "y": 760, "s": 0.4, "arms_up": 0.4, "rim": "AMBER"}},
        "C": {"scene": "space", "audio": "build", "cam": (CX, 760), "craft": (0.64, 0.4, 0.7), "earth": (0.5, 1.33, 1.35),
              "actor": dict(FLOAT, fear=0.3)},
        "D": {"scene": "space", "audio": "strike", "cam": (CX, 760), "craft": (0.62, 0.42, 0.72), "earth": (0.5, 1.33, 1.35),
              "actor": dict(FLOAT, fear=0.6)},
        "E": {"scene": "space", "audio": "strike", "cam": (CX, 760), "craft": (0.6, 0.44, 0.74), "earth": (0.5, 1.33, 1.35),
              "actor": {"pose": "curl", "x": 0.42, "y": 760, "s": 0.42, "fear": 0.8, "rim": "RED"}},
        "F": {"scene": "space", "audio": "build", "cam": (CX, 760), "craft": (0.6, 0.44, 0.74), "earth": (0.5, 1.33, 1.35),
              "actor": {"pose": "reach", "x": 0.46, "y": 740, "s": 0.4, "reach": 0.5, "rim": "COLD"}},
        "G": {"scene": "space", "audio": "rise", "cam": (CX, 760), "craft": (0.58, 0.46, 0.76), "earth": (0.5, 1.33, 1.35),
              "actor": {"pose": "reach", "x": 0.5, "y": 740, "s": 0.4, "reach": 0.6, "rim": "AMBER"}},
        "H": {"scene": "space", "audio": "warm", "cam": (CX, 760), "craft": (0.5, 0.46, 0.82), "earth": (0.5, 1.33, 1.4),
              "moon": (0.2, 0.2, 0.08)},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "arms_up": 0.4, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "flash",
              "tease": "بكرة: طفلة عاشت لوحدها عايمة في المحيط بعد تحطم طيارة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
