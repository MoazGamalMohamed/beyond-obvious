# -*- coding: utf-8 -*-
"""FS-T088 — ناجو جزيرة غرافتون: five castaways wrecked on Auckland Island (1864) built a cooperative community
and all survived ~20 months. Verified. Library ship_deck + jungle + crowd + interior + sea_raft + stand_look.
`python st_t088.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T088", "title": "The Grafton — 1864", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "مركبهم غرق على جزيرة مهجورة في آخر الأرض... فعاشوا سنة ونص وبنوا مجتمع صغير",
        "١٨٦٤ — ٥ بحّارة غرق مركبهم على جزيرة بعيدة في جنوب العالم",
        "الجزيرة باردة وقاسية، ومحدش بيعدّي عليها أبدا",
        "بدل ما يتخانقوا، اتفقوا على قوانين واختاروا واحد منهم يكون كبيرهم",
        "بنوا بيت من حطام المركب، وقسّموا الشغل بينهم",
        "اصطادوا فقمة وسمك، واتعلّموا يعملوا كل حاجة بإيدهم",
        "حتى عملوا مدرسة صغيرة، وفضلوا إيد واحدة من غير خناق",
        "بعد سنة ونص، عدّوا بحر خطير بقارب عملوه بإيدهم، وجابوا مساعدة",
        "٥ بحّارة عملوا مجتمع ناجح على أقسى جزيرة... وخرجوا كلهم عايشين",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "ship_deck", "audio": "hook", "cam": (CX, 1060), "sky": "STORM", "tilt": 30, "ship_x": 0.5,
              "shake": 16, "shake_at": 0.35, "flash": [0.2],
              "actor": {"pose": "fall", "x": 0.5, "y": 1320, "s": 0.44, "rot": 0.4, "fear": 0.6, "rim": "COLD"}},
        "B": {"scene": "jungle", "audio": "calm", "cam": (CX, 1120), "pan": 0.2,
              "actor": {"pose": "stand", "x": 0.5, "y": 1310, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "DUSK", "n": 5, "seed": 3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.5, "rim": "AMBER"}},
        "D": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.4,
              "actors": [{"pose": "stand", "x": 0.4, "y": 1330, "s": 0.46, "rim": "AMBER"},
                         {"pose": "reach", "x": 0.6, "y": 1330, "s": 0.46, "reach": 0.5, "rim": "AMBER"}], "actor": None},
        "E": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120), "pan": 0.15,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1310, "s": 0.5, "head": 0.3, "rim": "AMBER"}},
        "F": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "DUSK", "n": 5, "seed": 6,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.5, "rim": "AMBER"}},
        "G": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.48, "reach": 0.6, "rim": "AMBER"}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.36, "y": 1360, "s": 0.5, "rim": "AMBER"},
                         {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.64, "y": 1360, "s": 0.5, "rim": "AMBER"}], "actor": None},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.34, "y": 1360, "s": 0.5, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.46, "y": 1360, "s": 0.54, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.58, "y": 1360, "s": 0.54, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.68, "y": 1360, "s": 0.5, "rim": "GOLD"}], "actor": None},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: رائد فضا المية بدأت تملا خوذته وهو بره المحطة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
