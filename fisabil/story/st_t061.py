# -*- coding: utf-8 -*-
"""FS-T061 — نانسي ويك: WWII resistance heroine, the "White Mouse," top of the Gestapo's wanted list, never caught.
Verified. Library crowd/walk_land/stand_look. `python st_t061.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

NW = {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.56, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T061", "title": "Nancy Wake — White Mouse", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ست كانت على راس قايمة المطلوبين لأخطر جيش... ومحدش قدر يمسكها",
        "في الحرب العالمية، نانسي، ست أسترالية، دخلت المقاومة ضد الاحتلال",
        "ساعدت ميّات الجنود والهربانين يعدّوا الحدود لبر الأمان",
        "العدو سمّاها الفأر الأبيض، لأنها دايما بتفلت من كل فخ",
        "حطّ على راسها أكبر مكافأة، بس محدش قدر يمسكها",
        "قادت رجالة في عمليات خطيرة ورا خطوط العدو",
        "مرة قطعت مسافة طويلة بالعجلة في أيام عشان توصّل رسالة",
        "فضلت تحارب لآخر الحرب، وأنقذت أرواح كتير",
        "ست واحدة بقت كابوس لأقوى جيش، وأسطورة في المقاومة",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "stand_look", "audio": "hook", "cam": (CX, 1100), "sky": "DUSK", "ground": 1380, "actor": NW},
        "B": {"scene": "crowd", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "n": 18, "seed": 5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "walk_land", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "ground": 1380,
              "actor": {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1350, "s": 0.52, "rim": "AMBER"}},
        "D": {"scene": "stand_look", "audio": "build", "cam": (CX, 1080), "sky": "STORM", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.54, "rim": "COLD"}},
        "E": {"scene": "walk_land", "audio": "build", "cam": (CX, 1100), "sky": "STORM", "ground": 1380,
              "actor": {"pose": "walk", "walk_in": [0.6, 0.35], "y": 1350, "s": 0.5, "rim": "COLD"}},
        "F": {"scene": "crowd", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "n": 14, "seed": 8,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "arms_up": 0.4, "rim": "AMBER"}},
        "G": {"scene": "walk_land", "audio": "build", "cam": (CX, 1100), "sky": "DUSK", "ground": 1380,
              "actor": {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1350, "s": 0.5, "cadence": 1.4, "rim": "AMBER"}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.56, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "arms_up": 0.3, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: شاب تاه ٧ أيام في جبال تلج، وخسر رجليه عشان يعيش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
