# -*- coding: utf-8 -*-
"""FS-T079 — كارثة كارلوك: the ship was crushed in Arctic ice (1914); Captain Bartlett trekked hundreds of km
to bring rescue for the crew. Verified. Library ship_deck + snow + crevasse + stand_look. `python st_t079.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T079", "title": "The Karluk — 1914", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "سفينة اتحبست في تلج القطب واتهرست... فمشي قبطانها ميّات الكيلومترات على التلج عشان ينقذ طاقمه",
        "١٩١٤ — سفينة استكشاف اسمها كارلوك اتحبست في تلج القطب الشمالي",
        "التلج ضغط على السفينة شهور، لحد ما هرسها وغرّقها",
        "الطاقم طلع على التلج العايم، في برد يموّت وضلمة طويلة",
        "وصلوا جزيرة صغيرة، بس مافيش أكل ولا حد يساعدهم هناك",
        "القبطان قرر يمشي هو وواحد صاحبه لوحدهم عشان يجيبوا المساعدة",
        "مشيوا ميّات الكيلومترات على تلج بيتحرك وممكن يتكسر في أي لحظة",
        "وصلوا بر بعيد، ورتّبوا رحلة رجعت طلّعت باقي الطاقم",
        "قبطان مشي القطب لوحده عشان ينقذ كل رجاله",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "ship_deck", "audio": "hook", "cam": (CX, 1040), "sky": "STORM", "tilt": 18, "ship_x": 0.5,
              "shake": 10, "shake_at": 0.4, "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.44, "fear": 0.3, "rim": "COLD"}},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1060), "sky": "DUSK", "tilt": 8, "ship_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "rim": "AMBER"}},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1040), "sky": "STORM", "tilt": 34, "ship_x": 0.5,
              "shake": 24, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 1320, "s": 0.44, "rot": 0.4, "fear": 0.7, "rim": "COLD"}},
        "D": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "VOID",
              "actor": {"pose": "walk", "x": 0.46, "y": 1340, "s": 0.46, "rim": "COLD"}},
        "E": {"scene": "snow", "audio": "quiet", "cam": (CX, 1140), "sky": "DUSK",
              "actor": {"pose": "curl", "x": 0.5, "y": 1340, "s": 0.48, "rim": "COLD"}},
        "F": {"scene": "crevasse", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "walk", "x": 0.48, "y": 1300, "s": 0.44, "rim": "COLD"}},
        "G": {"scene": "snow", "audio": "rise", "cam": (CX, 1080), "sky": "VOID",
              "actor": {"pose": "walk", "x": 0.5, "y": 1340, "s": 0.42, "rim": "COLD"}},
        "H": {"scene": "snow", "audio": "rise", "cam": (CX, 1060), "sky": "DAWN",
              "actor": {"pose": "reach", "x": 0.5, "y": 1340, "s": 0.46, "reach": 0.6, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: بحّارة غرق مركبهم، والقروش حاوطتهم في البحر ٥ أيام"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
