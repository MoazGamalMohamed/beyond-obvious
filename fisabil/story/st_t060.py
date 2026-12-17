# -*- coding: utf-8 -*-
"""FS-T060 — أنيت هيرفكينز: survived 8 days alone in the Vietnamese jungle after a 1992 plane crash. Verified.
Library plane_air + jungle + stand_look. `python st_t060.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

AH = {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T060", "title": "Annette Herfkens — 1992", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيارتها اتحطمت في غابة بعيدة، ومات كل اللي فيها... وهي عاشت ٨ أيام لوحدها",
        "١٩٩٢ — أنيت كانت مسافرة مع خطيبها في طيارة صغيرة فوق فيتنام",
        "الطيارة ضربت جبل مغطّى بالضباب، واتحطمت في قلب الغابة",
        "أنيت فاقت لقت نفسها مجروحة جامد، وخطيبها مات",
        "فضلت جنب الحطام أيام، بتسمع صوت الحشرات والمطر",
        "شربت مية المطر من على ورق الشجر، وزحفت تدوّر على حد يساعدها",
        "كل يوم كانت بتحارب اليأس، وتقول لازم أعيش",
        "بعد ٨ أيام، فريق إنقاذ وصل للحطام ولقاها عايشة",
        "ست مجروحة عاشت ٨ أيام لوحدها في قلب غابة... وطلعت",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 1000), "broken": True, "clouds": True,
              "shake": 16, "shake_at": 0.5, "flash": [0.3]},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 1040), "sky": "DUSK", "clouds": True,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.44, "rim": "AMBER"}},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1020), "broken": True, "clouds": True,
              "shake": 22, "shake_at": 0.3, "flash": [0.1]},
        "D": {"scene": "jungle", "audio": "strike", "cam": (CX, 1120), "shake": 10, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "fear": 0.6, "rim": "AMBER"}},
        "E": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120), "actor": AH},
        "F": {"scene": "jungle", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "kneel", "x": 0.5, "y": 1350, "s": 0.52, "reach": 0.3, "rim": "AMBER"}},
        "G": {"scene": "jungle", "audio": "build", "cam": (CX, 1080),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "H": {"scene": "jungle", "audio": "rise", "cam": (CX, 1080),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست خدعت أخطر جيش في العالم، وأنقذت ميّات"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
