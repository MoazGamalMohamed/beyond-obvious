# -*- coding: utf-8 -*-
"""FS-T051 — سفينة إسكس: a sperm whale rammed and sank the whaleship Essex in 1820; the crew endured months in
open boats (inspired Moby-Dick). Verified. Library ship_deck + sea_raft + count. `python st_t051.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

CREW = {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T051", "title": "Whaleship Essex — 1820", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "حوت عملاق ضرب سفينة صيد وغرّقها في قلب المحيط... وبدأت أطول رحلة رعب",
        "١٨٢٠ — سفينة صيد حيتان اسمها إسكس كانت في قلب المحيط الهادي",
        "فجأة، حوت ضخم ضرب السفينة مرتين، وفتح فيها خرم كبير",
        "السفينة غرقت، والبحّارة طلعوا على قوارب صغيرة في البحر المفتوح",
        "فضلوا شهور تايهين، الأكل والمية خلصوا، والشمس بتحرقهم",
        "القوارب اتفرقت، والموج بيبعّدهم عن بعض",
        "شافوا جوع وعطش مرعب في البحر",
        "بعد شهور، مراكب لمحت القليلين اللي فضلوا عايشين وطلّعتهم",
        "الحكاية دي بعد كده كانت السبب في أشهر رواية عن حوت في التاريخ",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.2, "Z": 5.8},
    "beats": {
        "A": {"scene": "ship_deck", "audio": "hook", "cam": (CX, 1060), "sky": "STORM", "tilt": 22, "ship_x": 0.5,
              "shake": 16, "shake_at": 0.4, "actor": dict(CREW, fear=0.4)},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 3, "ship_x": 0.5, "actor": CREW},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 28, "ship_x": 0.5,
              "shake": 22, "shake_at": 0.35, "flash": [0.1], "actor": dict(CREW, fear=0.7)},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "shake": 10, "shake_at": 0.3, "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.6, "rim": "COLD"}},
        "E": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.46, "rim": "AMBER"}},
        "F": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1140), "sky": "DUSK", "raft_x": 0.4,
              "actor": {"pose": "stand", "x": 0.4, "y": 1330, "s": 0.44, "rim": "AMBER"}},
        "G": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.4, "rim": "COLD"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 1060), "total": 20, "survived": 8, "name": "من ٢٠"},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل أعمى اتسلّق أعلى جبل في العالم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
