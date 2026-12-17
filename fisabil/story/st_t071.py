# -*- coding: utf-8 -*-
"""FS-T071 — أوتَم فيتش: at 16, survived a 2015 plane crash that killed her grandparents, then hiked out to a road.
Verified. Library plane_air + jungle/walk_land + stand_look. `python st_t071.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

AV = {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1350, "s": 0.5, "rim": "COLD"}
SPEC = {
    "pre": "FS-T071", "title": "Autumn Veatch — 2015", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيارة صغيرة اتحطمت في جبل، ومات اللي فيها... وبنت مراهقة مشيت أيام وطلعت منها عايشة",
        "٢٠١٥ — أوتَم، بنت عندها ١٦ سنة، كانت في طيارة صغيرة مع جدّها وجدّتها",
        "الطيارة ضربت ضباب كتيف، وخبطت في جبل وولّعت",
        "أوتَم طلعت من النار بمعجزة، بس جدّها وجدّتها ماتوا",
        "لقت نفسها لوحدها في غابة جبلية، مجروحة ومصدومة",
        "قررت ماتستناش، ومشيت تدوّر على طريق أو مية",
        "مشيت ورا مجرى مية نازل، لأنه بيودّي للناس",
        "بعد يومين من المشي، وصلت طريق، وعربية وقفتلها",
        "بنت مراهقة خرجت من حطام والع، ومشيت لحد ما وصلت بنفسها",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 1000), "broken": True, "clouds": True,
              "shake": 16, "shake_at": 0.5, "flash": [0.35]},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 1040), "sky": "DUSK", "clouds": True,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.42, "rim": "AMBER"}},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1020), "broken": True, "clouds": True,
              "shake": 22, "shake_at": 0.3, "flash": [0.1]},
        "D": {"scene": "jungle", "audio": "strike", "cam": (CX, 1120), "shake": 10, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.52, "fear": 0.6, "rim": "RED"}},
        "E": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "fear": 0.4, "rim": "AMBER"}},
        "F": {"scene": "jungle", "audio": "build", "cam": (CX, 1100), "pan": 0.02, "actor": AV},
        "G": {"scene": "walk_land", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "ground": 1380, "gcol": (14, 18, 14),
              "actor": {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1350, "s": 0.5, "rim": "AMBER"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "ground": 1380, "rays": True,
              "actor": {"pose": "walk", "walk_in": [0.35, 0.55], "y": 1350, "s": 0.5, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل طلعوه من تحت أنقاض زلزال بعد حوالي شهر"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
