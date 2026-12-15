# -*- coding: utf-8 -*-
"""FS-T029 — تامي أولدهام: survived 41 days alone on her dismasted yacht after a Pacific hurricane killed her
fiancé (1983); navigated to Hawaii. Verified. Library ship_deck + sea_raft + stand_look. `python st_t029.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T029", "title": "Tami Oldham — 41 days, 1983", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ست فضلت ٤١ يوم لوحدها في مركب مكسورة في قلب المحيط... وعاشت",
        "١٩٨٣ — تامي وخطيبها كانوا بينقلوا مركب شراعية عبر المحيط الهادي",
        "في النص، إعصار عملاق لفّهم، والموج وصل ارتفاع عمارة",
        "المركب اتقلبت، وتامي اتخبطت وغابت عن الوعي ساعات",
        "فاقت لقت المركب مكسورة، ومحدش حواليها... خطيبها راح",
        "فضلت لوحدها، المركب بتغرق ببطء، من غير موتور ولا راديو",
        "ظبّطت شراع صغير، ووجّهت المركب بالنجوم ناحية هاواي",
        "عاشت على معلبات ومية قليلة، ٤١ يوم كاملة في البحر",
        "في الآخر، وصلت ميناء في هاواي لوحدها... بعد ما الكل فقد الأمل",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "ship_deck", "audio": "hook", "cam": (CX, 1080), "sky": "STORM", "tilt": 20, "ship_x": 0.5},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 5, "ship_x": 0.5},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 36, "ship_x": 0.5,
              "shake": 22, "shake_at": 0.45, "flash": [0.1]},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5, "shake": 12, "shake_at": 0.3,
              "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "F": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5, "glow": (150, 170, 220),
              "actor": {"pose": "reach", "s": 0.52, "reach": 0.5, "rim": "AMBER"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.48, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "s": 0.52, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست قلبها وقف من البرد ساعتين... ورجعت تعيش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
