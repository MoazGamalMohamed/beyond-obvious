# -*- coding: utf-8 -*-
"""FS-T005 — طاعون الرقص في ستراسبورج ١٥١٨: a real mania in which hundreds danced for days, some to death;
cause still debated. Verified historical event. Pure library (crowd/stand). `python st_t005.py sheet OUT.png`.
Captions use «ستراسبورج» (ج) and «٣٤ شخص» to match the Egyptian voice + the people-count rule.
"""
import story_engine as E
import story_scenes            # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T005", "title": "The Dancing Plague of 1518",
    "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "I",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "١٥١٨ — مدينة كاملة فضلت ترقص أيام من غير ما تقدر تبطّل... لحد الموت",
        "في ستراسبورج، ست نزلت الشارع وبدأت ترقص لوحدها من غير موسيقى",
        "رقصت يوم، وتاني يوم، وتالت يوم... من غير ما تقف",
        "بعد أسبوع، بقوا ٣٤ شخص بيرقصوا معاها",
        "بعد شهر، العدد وصل ٤٠٠ شخص",
        "رقصوا لحد ما وقعوا من التعب... وبعضهم مات",
        "المسؤولين فكروا إن العلاج يرقصوا أكتر، فجابولهم عازفين",
        "ده خلى الموضوع أوحش، وناس تانية ماتت وهي بترقص",
        "لحد دلوقتي، العلماء مش متأكدين من السبب الحقيقي",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.4, "C": 4.0, "D": 4.0, "E": 3.8, "F": 4.2, "G": 4.4, "H": 4.0, "I": 4.4, "Z": 5.6},
    "beats": {
        "A": {"scene": "crowd", "audio": "hook", "cam": (CX, 1120), "sky": "DUSK", "n": 20, "jig": 1.0, "seed": 2,
              "actor": {"pose": "walk", "x": 0.5, "y": 1410, "s": 0.6, "cadence": 5.0}},
        "B": {"scene": "crowd", "audio": "calm", "cam": (CX, 1120), "sky": "DUSK", "n": 0,
              "actor": {"pose": "walk", "x": 0.5, "y": 1410, "s": 0.62, "cadence": 4.6, "rim": "AMBER"}},
        "C": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "STORM", "n": 4, "jig": 0.7, "seed": 3,
              "actor": {"pose": "walk", "x": 0.5, "y": 1410, "s": 0.6, "cadence": 4.8}},
        "D": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "STORM", "n": 16, "jig": 0.8, "seed": 5},
        "E": {"scene": "crowd", "audio": "peak", "cam": (CX, 1120), "sky": "STORM", "n": 22, "jig": 1.0, "seed": 7},
        "F": {"scene": "crowd", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "n": 18, "jig": 0.5, "seed": 9},
        "G": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "DUSK", "n": 18, "jig": 0.9, "seed": 11},
        "H": {"scene": "crowd", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "n": 12, "jig": 0.4, "seed": 13},
        "I": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1120), "sky": "VOID", "ground": 1440, "gcol": (10, 11, 17),
              "actor": {"pose": "stand", "x": 0.5, "y": 1410, "s": 0.62, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: موجة من العسل الأسود طولها ٨ متر غرقت حي كامل"},
    },
}

if __name__ == "__main__":
    E.run(SPEC)
