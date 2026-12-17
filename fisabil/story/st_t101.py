# -*- coding: utf-8 -*-
"""FS-T101 — روي بينافيدز: fought ~6 hours under heavy fire to save his comrades in Vietnam (1968). Verified.
Library crowd + walk_land + interior + stand_look. `python st_t101.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T101", "title": "Roy Benavidez — 1968", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "جندي رمى نفسه في قلب المعركة، وفضل ٦ ساعات تحت النار... عشان ينقذ صحابه",
        "في حرب فيتنام، روي سمع في الراديو إن مجموعة جنود محاصرين ومحدش يقدر يوصلهم",
        "من غير ما يفكر، نط من هليكوبتر في قلب نار العدو",
        "جري بين الطلقات، وبدأ يشيل المتعورين واحد واحد",
        "اتجرح في وشّه وجسمه كذا مرة، بس ماوقفش",
        "لمّ الورق المهم، ورتّب خروج اللي فضلوا عايشين",
        "فضل ٦ ساعات كاملة تحت نار مابتهداش، بيحمي صحابه",
        "طلّع عدد كبير منهم، وهو نفسه كان على وش موت",
        "جندي واحد استحمل ٦ ساعات نار... عشان صحابه يعيشوا",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "crowd", "audio": "hook", "cam": (CX, 1120), "sky": "STORM", "n": 14, "seed": 2,
              "shake": 14, "shake_at": 0.35, "flash": [0.2],
              "actor": {"pose": "reach", "x": 0.5, "y": 1350, "s": 0.5, "reach": 0.7, "rim": "RED"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "crowd", "audio": "strike", "cam": (CX, 1120), "sky": "STORM", "n": 12, "seed": 6,
              "shake": 16, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 1350, "s": 0.5, "rot": 0.3, "fear": 0.4, "rim": "RED"}},
        "D": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "STORM", "n": 14, "seed": 9,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1350, "s": 0.5, "head": 0.3, "rim": "AMBER"}},
        "E": {"scene": "crowd", "audio": "quiet", "cam": (CX, 1120), "sky": "VOID", "n": 10, "seed": 3,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1350, "s": 0.5, "fear": 0.4, "rim": "RED"}},
        "F": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "STORM", "n": 12, "seed": 7,
              "actor": {"pose": "reach", "x": 0.5, "y": 1350, "s": 0.5, "reach": 0.6, "rim": "AMBER"}},
        "G": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "STORM", "n": 14, "seed": 1,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.5, "rim": "RED"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1080), "sky": "DUSK", "ground": 1370,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.54, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: شاب دراعاته الاتنين اتقطعوا، والدكاترة رجّعوهم بعملية جريئة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
