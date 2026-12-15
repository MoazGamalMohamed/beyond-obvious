# -*- coding: utf-8 -*-
"""FS-T015 — هيرو أونودا: a Japanese soldier who hid in the Philippine jungle for 29 years, believing WWII was
still on; surrendered only in 1974 when his former commander relieved him. Verified. Library jungle + stand_look.
`python st_t015.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T015", "title": "Hiroo Onoda — 29 years, 1945-1974", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "جندي فضل مختبي في الغابة ٢٩ سنة... وهو فاكر إن الحرب العالمية لسه شغالة",
        "١٩٤٥ — الحرب خلصت، لكن هيرو، جندي ياباني في جزيرة بالفلبين، مسمعش الخبر",
        "أمروه إنه يحارب لحد ما يرجعوله، فأخد الأمر على محمل الجد",
        "فضل مختبي في الغابة، بيزرع ويصطاد، لابس يونيفورمه وشايل سلاحه",
        "رموله مناشير وجرايد بتقول إن الحرب خلصت... بس افتكرها خدعة من العدو",
        "عدّت سنين، وأصحابه ماتوا واحد ورا التاني، وفضل هو لوحده",
        "١٩٧٤ — شاب ياباني لقاه بالصدفة في الغابة",
        "بس هيرو رفض يسلّم، لحد ما جابوله قائده القديم بنفسه عشان يلغي الأمر",
        "٢٩ سنة في الغابة، عشان أمر عسكري محدش لغاه",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.0, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.0, "H": 4.4, "I": 4.8, "Z": 5.6},
    "beats": {
        "A": {"scene": "jungle", "audio": "hook", "cam": (CX, 1120), "pan": 0.02,
              "actor": {"pose": "stand", "x": 0.5, "y": 1340, "s": 0.56, "rim": "AMBER", "fear": 0.3}},
        "B": {"scene": "jungle", "audio": "calm", "cam": (CX, 1120),
              "actor": {"pose": "stand", "x": 0.5, "y": 1340, "s": 0.54}},
        "C": {"scene": "jungle", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "stand", "x": 0.5, "y": 1340, "s": 0.54, "head": 0.3}},
        "D": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "kneel", "x": 0.5, "y": 1350, "s": 0.58}},
        "E": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "reach", "x": 0.48, "y": 1340, "s": 0.56, "reach": 0.6}},
        "F": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1140),
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.58}},
        "G": {"scene": "jungle", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "stand", "x": 0.42, "y": 1340, "s": 0.54, "head": 0.4}},
        "H": {"scene": "jungle", "audio": "rise", "cam": (CX, 1100),
              "actor": {"pose": "stand", "x": 0.5, "y": 1340, "s": 0.56, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: متسلق كسرت رجله فوق الجبل، وزحف ٣ أيام عشان يعيش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
