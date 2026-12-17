# -*- coding: utf-8 -*-
"""FS-T078 — سكوت أوجريدي: shot down over Bosnia (1995), evaded capture 6 days, then rescued. Verified.
Library plane_air + jungle + walk_land + stand_look. `python st_t078.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T078", "title": "Scott O'Grady — 6 days", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيّار وقّعوا طيارته فوق أرض العدو، وعاش ٦ أيام مستخبّي ياكل حشرات... لحد ما أنقذوه",
        "١٩٩٥ — سكوت كان بيطير في مهمة فوق منطقة حرب",
        "صاروخ ضرب طيارته فجأة، فنط بالبراشوت في قلب أرض العدو",
        "نزل في منطقة مليانة جنود بيدوّروا عليه",
        "استخبى في الشجر والطين، وفضل ساكت طول النهار",
        "عاش على حشرات وزرع، وشرب مية المطر من شنطته",
        "بالليل بس كان بيتحرك، ويبعت إشارة خفيفة للسما",
        "بعد ٦ أيام، طيارة من جيشه لقطت إشارته، وفريق إنقاذ نزل طلّعه بسرعة",
        "طيّار استخبى ٦ أيام في قلب أرض العدو... وطلع عايش",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 980), "sky": "STORM", "bank": 0.35, "broken": 0.4,
              "shake": 16, "shake_at": 0.35, "flash": [0.2], "actor": None},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 960), "sky": "DUSK", "bank": 0.2, "actor": None},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1000), "sky": "STORM", "broken": 1.0, "ps": 0.9,
              "shake": 22, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 980, "s": 0.44, "rot": 0.6, "fear": 0.7, "rim": "COLD"}},
        "D": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120), "pan": 0.2,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.5, "fear": 0.5, "rim": "COLD"}},
        "E": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1140), "pan": 0.1,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1310, "s": 0.5, "head": 0.3, "rim": "AMBER"}},
        "F": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120), "pan": 0.15,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "jungle", "audio": "build", "cam": (CX, 1080), "pan": 0.1,
              "actor": {"pose": "reach", "x": 0.5, "y": 1300, "s": 0.5, "reach": 0.7, "rim": "AMBER"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "rays": True, "ground": 1370,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.52, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: سفينة اتحبست في تلج القطب، فمشي قبطانها ميّات الكيلومترات يجيب مساعدة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
