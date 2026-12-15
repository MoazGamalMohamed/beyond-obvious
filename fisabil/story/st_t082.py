# -*- coding: utf-8 -*-
"""FS-T082 — لورين إلدر: sole survivor of a 1976 small-plane crash on a Sierra peak; climbed down alone. Verified.
Library plane_air + crevasse + snow + walk_land + stand_look. `python st_t082.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T082", "title": "Lauren Elder — 1976", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيارة صغيرة اتحطمت فوق جبل عالي، ومات اللي فيها... وست نزلت الجبل لوحدها",
        "١٩٧٦ — لورين كانت في طيارة صغيرة عدّت فوق جبال عالية",
        "الطيارة فقدت ارتفاعها، واصطدمت بقمة صخرية متجمدة",
        "لورين عاشت، بس الراكبين التانين راحوا في الحادثة",
        "لقت نفسها فوق جبل، في برد وتلج، ومجروحة",
        "عرفت إن محدش هيوصلها فوق، فقررت تنزل بنفسها",
        "نزلت منحدرات صخرية خطيرة، وهي حافية وبتتألم",
        "بعد نزول طويل مرعب، وصلت لناس أنقذوها",
        "ست خرجت من حطام فوق قمة جبل، ونزلت للحياة بإرادتها",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 980), "sky": "STORM", "broken": 0.5, "bank": 0.4,
              "shake": 16, "shake_at": 0.35, "flash": [0.2], "actor": None},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 960), "sky": "DUSK", "bank": 0.15, "actor": None},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1000), "sky": "STORM", "broken": 1.0, "ps": 0.9,
              "shake": 24, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 980, "s": 0.42, "rot": 0.5, "fear": 0.7, "rim": "COLD"}},
        "D": {"scene": "crevasse", "audio": "strike", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1260, "s": 0.5, "fear": 0.6, "rim": "RED"}},
        "E": {"scene": "snow", "audio": "quiet", "cam": (CX, 1140), "sky": "DUSK",
              "actor": {"pose": "kneel", "x": 0.5, "y": 1340, "s": 0.5, "head": 0.3, "rim": "COLD"}},
        "F": {"scene": "crevasse", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "reach", "x": 0.5, "y": 1240, "s": 0.5, "reach": 0.7, "rim": "AMBER"}},
        "G": {"scene": "crevasse", "audio": "build", "cam": (CX, 1120),
              "actor": {"pose": "walk", "x": 0.48, "y": 1260, "s": 0.46, "rim": "AMBER"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "rays": True, "ground": 1370,
              "actor": {"pose": "walk", "x": 0.46, "y": 1350, "s": 0.5, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: صاروخ انفجر على منصة الإطلاق، ورواد الفضا هربوا في ثواني"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
