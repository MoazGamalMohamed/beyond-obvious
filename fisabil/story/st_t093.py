# -*- coding: utf-8 -*-
"""FS-T093 — فرجينيا هول: an American spy with a prosthetic leg who ran resistance networks behind enemy lines and
evaded the Gestapo (WWII). Verified. Library walk_land + interior + crevasse + stand_look. `python st_t093.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T093", "title": "Virginia Hall", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ست برجل خشب خدعت أخطر جهاز مخابرات في الحرب... ومحدش عرف شكلها الحقيقي",
        "في الحرب العالمية، فرجينيا، ست أمريكية، كانت فقدت رجلها في حادثة",
        "رغم كده، قررت تشتغل جاسوسة ورا خطوط العدو",
        "نظّمت شبكات مقاومة، ودرّبت رجالة، ونقلت أسرار خطيرة",
        "العدو عرف إن في جاسوسة خطيرة، وحطّ على راسها مكافأة كبيرة",
        "دوّروا عليها في كل حتة، وسمّوها أخطر جاسوسة عندهم",
        "غيّرت شكلها، ومشيت جبال على رجل خشب عشان تهرب منهم",
        "فضلت تحارب لآخر الحرب، وأنقذت عمليات وأرواح كتير",
        "ست برجل واحدة بقت كابوس لأقوى مخابرات... ومحدش مسكها",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "walk_land", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "ground": 1370,
              "actor": {"pose": "walk", "x": 0.46, "y": 1350, "s": 0.52, "rim": "AMBER"}},
        "B": {"scene": "walk_land", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "ground": 1370,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.52, "rim": "AMBER"}},
        "C": {"scene": "interior", "audio": "build", "cam": (CX, 1080), "win": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "D": {"scene": "interior", "audio": "build", "cam": (CX, 1080), "win": 0.3,
              "actors": [{"pose": "reach", "x": 0.4, "y": 1330, "s": 0.46, "reach": 0.5, "rim": "AMBER"},
                         {"pose": "stand", "x": 0.6, "y": 1330, "s": 0.46, "rim": "AMBER"}], "actor": None},
        "E": {"scene": "interior", "audio": "quiet", "cam": (CX, 1100), "win": 0.2,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "fear": 0.3, "rim": "COLD"}},
        "F": {"scene": "crevasse", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "walk", "x": 0.48, "y": 1300, "s": 0.46, "rim": "COLD"}},
        "G": {"scene": "interior", "audio": "build", "cam": (CX, 1080), "win": 0.35,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.5, "reach": 0.6, "rim": "GOLD"}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.56, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: طفلة عندها ٤ سنين كانت الناجية الوحيدة من تحطم طيارة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
