# -*- coding: utf-8 -*-
"""FS-T024 — آدا بلاك جاك: the Iñupiaq seamstress who was the sole human survivor of the 1921–23 Wrangel Island
expedition (5 went, she alone returned after ~2 years). Verified. Library snow + stand_look + count(5,1).
`python st_t024.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX, GOLD

SPEC = {
    "pre": "FS-T024", "title": "Ada Blackjack — Wrangel I., 1921-23", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "أربع رجالة وست راحوا جزيرة متجمدة فاضية... رجعت هي بس، بعد سنتين لوحدها",
        "١٩٢١ — بعثة صغيرة راحت جزيرة فاضية في القطب الشمالي",
        "آدا، ست بتخيّط، راحت معاهم عشان تصرف على ابنها",
        "الأكل خلص، والصيد فشل، والبرد كان بياكلهم",
        "تلات رجالة قرروا يمشوا على التلج يدوّروا على نجدة... ومرجعوش أبدا",
        "الراجل الرابع مرض ومات، وفضلت آدا لوحدها في الجزيرة",
        "متعرفش تصطاد، فعلّمت نفسها تضرب بالبندقية وتصيّد عشان تعيش",
        "فضلت صامدة شهور، ومعاها قطة البعثة بس، لحد ما جتلها سفينة إنقاذ",
        "من خمسة راحوا الجزيرة، رجعت واحدة بس... آدا",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.4, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1000), "sky": "STORM",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD", "fear": 0.3}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 1000), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.4, 0.56], "y": 1360, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "snow", "audio": "build", "cam": (CX, 1080), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD"}},
        "D": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM",
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.52, "rim": "COLD"}},
        "E": {"scene": "snow", "audio": "quiet", "cam": (CX, 1000), "sky": "STORM",
              "actor": {"pose": "walk", "walk_in": [0.5, 0.74], "y": 1360, "s": 0.48, "rim": "COLD"}},
        "F": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK",
              "actor": {"pose": "curl", "x": 0.46, "y": 1370, "s": 0.52, "rim": "COLD"}},
        "G": {"scene": "snow", "audio": "build", "cam": (CX, 1080), "sky": "DUSK",
              "actor": {"pose": "reach", "x": 0.5, "y": 1360, "s": 0.52, "reach": 0.5, "rim": "COLD"}},
        "H": {"scene": "snow", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "GOLD"}},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 1000), "total": 5, "survived": 1, "name": "آدا", "lit": GOLD},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: بحّار فضل ٧٦ يوم على طوف نجاة، وعلّم نفسه يعيش من ولا حاجة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
