# -*- coding: utf-8 -*-
"""FS-T127 — Halifax (6 Dec 1917): the munitions ship Mont-Blanc collided and burned, then exploded (~2,000 dead); dispatcher Vince Coleman stayed to telegraph a warning that stopped an incoming train, and was killed. Source: Canadian Museum of History; Nova Scotia Archives. Scene: harbour."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T127", "Halifax explosion", {
    "A": {"scene": "harbour", "audio": "hook", "mode": "office", "tap": True, "cam": (CX, 1000), "z0": 1.05, "zk": 0.08},
    "B": {"scene": "harbour", "audio": "calm", "cam": (CX, 1000), "z0": 1.05},
    "C": {"scene": "harbour", "audio": "build", "burn": 0.3, "cam": (650, 980), "z0": 1.3},
    "D": {"scene": "harbour", "audio": "build", "burn": 1.0, "crowd": True, "cam": (CX, 1080), "z0": 1.1},
    "E": {"scene": "harbour", "audio": "strike", "mode": "office", "cam": (CX, 1000), "z0": 1.15},
    "F": {"scene": "station", "audio": "build", "train_in": True, "cam": (CX, 1150), "z0": 1.15, "sky": "DAWN"},
    "G": {"scene": "harbour", "audio": "peak", "mode": "office", "tap": True, "cam": (480, 1100), "z0": 1.35},
    "H": {"scene": "harbour", "audio": "strike", "boom": 1.0, "cam": (CX, 1000), "z0": 1.05, "shake": 30, "shake_at": 0.3},
    "I": {"scene": "stand_look", "audio": "warm", "cam": (CX, 1150), "z0": 1.1, "sky": "DAWN", "rays": True, "ground": 1380,
          "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.7, "rim": "GOLD"}},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
