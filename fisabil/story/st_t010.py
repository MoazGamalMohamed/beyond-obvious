# -*- coding: utf-8 -*-
"""FS-T010 — سلفادور ألفارينغا: 438 days adrift across the Pacific (2012–14), his companion died; washed up in
the Marshall Islands. Verified. Library sea_raft + walk/stand. `python st_t010.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T010", "title": "Alvarenga — 438 days adrift", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "I",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل تاه في المحيط الهادي ٤٣٨ يوم... ولما رجع، ولا حد صدّقه",
        "٢٠١٢ — سلفادور خرج بمركبه يجيب سمك من بحر المكسيك، رحلة يوم واحد",
        "عاصفة كسرت الموتور، وشدّت مركبه بعيد في المحيط المفتوح",
        "هو وشاب معاه عاشوا على السمك النيّ، ودم السلاحف، ومية المطر",
        "بعد شهرين، الشاب مات من الجوع، وسلفادور فضل لوحده تماما",
        "مراكب وجزر عدّت من بعيد، بس محدش شافه ولا وقف له",
        "طاف مع التيار آلاف الكيلومترات، من المكسيك لحد جزر مارشال",
        "بعد أكتر من سنة، مركبه رسى على جزيرة صغيرة، ونزل يدوّر على ناس",
        "٤٣٨ يوم في البحر، وطاف مسافة أطول من نص عرض المحيط الهادي كله",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.4, "E": 4.2, "F": 4.2, "G": 4.4, "H": 4.2, "I": 4.4, "Z": 5.6},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1100), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "sea_raft", "audio": "calm", "cam": (CX, 1100), "sky": "DAWN", "raft_x": 0.46,
              "actor": {"pose": "stand", "s": 0.5}},
        "C": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5, "shake": 14, "shake_at": 1.0,
              "actor": {"pose": "stand", "s": 0.5, "fear": 0.6}},
        "D": {"scene": "sea_raft", "audio": "calm", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.52,
              "actor": {"pose": "kneel", "s": 0.52}},
        "E": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "VOID", "raft_x": 0.5,
              "actor": {"pose": "curl", "s": 0.5}},
        "F": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "raft_x": 0.48,
              "actor": {"pose": "stand", "s": 0.5}},
        "G": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1100), "sky": "DAWN", "raft_x": 0.5,
              "actor": {"pose": "stand", "s": 0.5, "rim": "GOLD"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1120), "sky": "DAWN", "ground": 1380, "gcol": (16, 20, 24),
              "actor": {"pose": "walk", "walk_in": [0.3, 0.55], "y": 1350, "s": 0.54, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.62, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ٣ رواد فضا انفجر صاروخهم وهما رايحين القمر"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
