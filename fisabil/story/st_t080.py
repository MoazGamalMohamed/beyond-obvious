# -*- coding: utf-8 -*-
"""FS-T080 — ديبورا كايلي: the Trashman sank in a storm (1982); 5 days on a tiny raft as sharks circled, she
survived. Verified. Library ship_deck + sea_raft (fins) + stand_look. `python st_t080.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T080", "title": "Deborah Kiley — 5 days", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "مركبهم غرق في عاصفة، وفضلوا ٥ أيام على طوف صغير والقروش بتلفّ حواليهم",
        "١٩٨٢ — ديبورا وأربع ناس كانوا بينقلوا مركب في المحيط",
        "عاصفة عنيفة ضربتهم، والمركب غرق بسرعة في الليل",
        "طلعوا على طوف نجاة صغير، من غير أكل ولا مية",
        "الشمس بتحرقهم بالنهار، والبرد بيضربهم بالليل",
        "القروش بدأت تلفّ حوالين الطوف، وتقرب أكتر كل يوم",
        "بعض اللي معاها استسلموا للهلوسة والعطش وراحوا",
        "بعد ٥ أيام، ديبورا واللي فضلوا اتنقذوا بأعجوبة",
        "ست خرجت من بحر مليان قروش بعد ٥ أيام رعب... وعاشت",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5, "fins": [0.22, 0.55, 0.82],
              "shake": 12, "shake_at": 0.35,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.6, "rim": "COLD"}},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1060), "sky": "DUSK", "tilt": 6, "ship_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "rim": "AMBER"}},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 34, "ship_x": 0.5,
              "shake": 24, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 1320, "s": 0.46, "rot": 0.5, "fear": 0.7, "rim": "COLD"}},
        "D": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "rim": "AMBER"}},
        "E": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "rim": "COLD"}},
        "F": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5, "fins": [0.18, 0.42, 0.66, 0.88],
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "fear": 0.6, "rim": "RED"}},
        "G": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "raft_x": 0.5, "fins": [0.35, 0.72],
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "rim": "COLD"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: مركبة فضا فضلت تلفّ حوالين نفسها بجنون... والطيّار أنقذها"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
