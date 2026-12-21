# -*- coding: utf-8 -*-
"""FS-T108 — British Airways 5390 (10 Jun 1990): the captain's windscreen blew out at ~5 km, he was sucked
half out and held by the legs ~20 min; all survived. Source: AAIB report 1/1992. Scenes: nose_out, cockpit."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T108", "British Airways 5390", {
    "A": {"scene": "nose_out", "audio": "hook", "cam": (CX, 1000), "z0": 1.0, "zk": 0.1, "shake": 10, "shake_at": 0.0, },
    "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 900), "sky": "DAWN", "clouds": True},
    "C": {"scene": "cockpit", "audio": "strike", "cam": (CX, 900), "blown": 1.0, "flash_a": 1.0, "shake": 26, "shake_at": 0.2},
    "D": {"scene": "cockpit", "audio": "fall", "cam": (CX, 860), "blown": 1.0, "out": 0.9, "alarm": True, "shake": 14, "shake_at": 1.0},
    "E": {"scene": "cockpit", "audio": "build", "cam": (500, 1000), "z0": 1.12, "blown": 1.0, "out": 1.0, "hold": 1.0, "alarm": True},
    "F": {"scene": "cockpit", "audio": "build", "cam": (600, 1000), "z0": 1.12, "blown": 1.0, "out": 1.0, "hold": 1.0, "alarm": True, "co_rim": "GOLD"},
    "G": {"scene": "nose_out", "audio": "quiet", "cam": (CX, 1000), "frost": 1.0, },
    "H": {"scene": "plane_air", "audio": "rise", "cam": (CX, 1000), "sky": "DAWN", "py": 1100, "bank": 0.05},
    "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1100), "sky": "DAWN", "rays": True, "ground": 1380,
          "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.62, "rim": "GOLD"}},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
