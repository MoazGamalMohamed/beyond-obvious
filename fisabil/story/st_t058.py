# -*- coding: utf-8 -*-
"""FS-T058 — روجر وودوارد: at 7, swept over Niagara Falls in 1960 wearing only a life jacket, and survived.
Verified. Library waterfall + sea_raft + stand_look. `python st_t058.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

BOY = {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.4, "rim": "COLD"}
SPEC = {
    "pre": "FS-T058", "title": "Roger Woodward — 1960", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طفل عمره ٧ سنين اتشد مع المية وطار من فوق شلالات نياجارا... وعاش",
        "١٩٦٠ — روجر، طفل عنده ٧ سنين، كان في قارب صغير مع ناس كبار",
        "القارب اتعطل، والتيار بدأ يشدّهم ناحية حافة الشلالات",
        "القارب اتقلب، وروجر اترمي جوه المية الهايجة من غير حيلة",
        "التيار شدّه بسرعة رهيبة ناحية أعلى شلال في المنطقة",
        "طار من فوق الحافة، والمية الغزيرة بتنزل معاه على الصخر",
        "بأعجوبة، نزل في البركة تحت، وطفا فوق المية حي",
        "مركب سياحي قريب لمحه، ورموله طوق نجاة وطلّعوه",
        "طفل عدّى أعتى شلال من غير حتى سترة نجاة... وعاش",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "waterfall", "audio": "hook", "cam": (CX, 760),
              "actor": {"pose": "fall", "x": 0.5, "y": 620, "s": 0.4, "rot": 0.6, "fear": 0.7, "rim": "COLD"}},
        "B": {"scene": "sea_raft", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "glow": (150, 180, 210), "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.4, "rim": "AMBER"}},
        "C": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "shake": 10, "shake_at": 0.4, "actor": dict(BOY, fear=0.5)},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "shake": 18, "shake_at": 0.3, "flash": [0.1], "actor": dict(BOY, fear=0.8)},
        "E": {"scene": "waterfall", "audio": "strike", "cam": (CX, 760), "shake": 22, "shake_at": 0.3, "flash": [0.12],
              "actor": {"pose": "fall", "x": 0.5, "y": 560, "s": 0.4, "rot": 0.9, "fear": 0.8, "rim": "COLD"}},
        "F": {"scene": "waterfall", "audio": "strike", "cam": (CX, 900), "shake": 14, "shake_at": 0.25,
              "actor": {"pose": "fall", "x": 0.5, "y": 980, "s": 0.4, "rot": 0.6, "rim": "COLD"}},
        "G": {"scene": "sea_raft", "audio": "fall", "cam": (CX, 1100), "sky": "DUSK", "raft_x": 0.5, "glow": (160, 190, 215),
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.4, "reach": 0.3, "rim": "AMBER"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.4, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل تاه ٦٦ يوم في المحيط على مركب مكسورة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
