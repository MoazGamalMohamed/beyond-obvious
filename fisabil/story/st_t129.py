# -*- coding: utf-8 -*-
"""FS-T129 — Mary Mallon ('Typhoid Mary'), a healthy carrier who spread typhoid as a cook; traced by George Soper (1907), isolated on North Brother Island, returned to cooking under another name, re-isolated from 1915 for life (~26 years in all). Source: CDC / NYC DOHMH history; Soper (1907, 1939). Scene: kitchen."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T129", "Typhoid Mary", {
    "A": {"scene": "kitchen", "audio": "hook", "sick": 1.0, "cam": (CX, 1100), "z0": 1.15, "zk": 0.06,
          "actor": {"pose": "stand", "x": 0.42, "y": 1320, "s": 0.8, "rim": "AMBER"}},
    "B": {"scene": "kitchen", "audio": "calm", "cam": (CX, 1050), "z0": 1.05,
          "actor": {"pose": "stand", "x": 0.42, "y": 1320, "s": 0.8, "rim": "GOLD"}},
    "C": {"scene": "kitchen", "audio": "build", "sick": 0.7, "cam": (CX, 1050), "z0": 1.05,
          "actor": {"pose": "stand", "x": 0.42, "y": 1320, "s": 0.8, "rim": "AMBER"}},
    "D": {"scene": "interior", "audio": "build", "cam": (CX, 1150), "z0": 1.35, "win": True,
          "actor": {"pose": "walk", "walk_in": [0.2, 0.55], "y": 1340, "s": 0.8, "rim": "COLD"}},
    "E": {"scene": "bacteria", "audio": "quiet", "mode": "micro", "inflame": 0.0, "cam": (CX, 960), "z0": 1.0},
    "F": {"scene": "kitchen", "audio": "build", "cam": (CX, 1100), "z0": 1.15,
          "actor": {"pose": "stand", "x": 0.42, "y": 1320, "s": 0.8, "rim": "RED", "arms_up": 0.3}},
    "G": {"scene": "kitchen", "audio": "quiet", "mode": "island", "cam": (CX, 1150), "z0": 1.15},
    "H": {"scene": "hospital", "audio": "fall", "cam": (CX, 1150), "z0": 1.3},
    "I": {"scene": "kitchen", "audio": "quiet", "mode": "island", "sky": "STORM", "cam": (CX, 1150), "z0": 1.3,
          "actor": {"pose": "stand", "x": 0.42, "y": 1330, "s": 0.35, "rim": "COLD"}},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
