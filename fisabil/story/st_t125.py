# -*- coding: utf-8 -*-
"""FS-T125 — The Radium Girls (c.1917-1928): dial painters told to point their brushes with their lips; radium poisoning; their lawsuits changed worker-safety law. Source: K. Moore (2017); US DoL. Scene: radium."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T125", "The Radium Girls", {
    "A": {"scene": "radium", "audio": "hook", "mode": "brush", "lip": 1.0, "dark": 1.0, "cam": (CX, 900), "z0": 1.0, "zk": 0.08},
    "B": {"scene": "radium", "audio": "calm", "mode": "room", "cam": (CX, 1100), "z0": 1.05},
    "C": {"scene": "radium", "audio": "build", "mode": "brush", "lip": 0.0, "dark": 1.0, "cam": (CX, 1100), "z0": 1.1},
    "D": {"scene": "radium", "audio": "build", "mode": "brush", "lip": 1.0, "dark": 0.0, "cam": (CX, 900), "z0": 1.05},
    "E": {"scene": "radium", "audio": "warm", "mode": "room", "dark": 1.0, "cam": (CX, 1150), "z0": 1.15},
    "F": {"scene": "hospital", "audio": "fall", "cam": (CX, 1150), "z0": 1.35,
          "actor": {"pose": "curl", "x": 0.45, "y": 1300, "s": 0.7, "rim": "COLD"}},
    "G": {"scene": "radium", "audio": "quiet", "mode": "court", "cam": (CX, 1100), "z0": 1.05},
    "H": {"scene": "radium", "audio": "rise", "mode": "court", "cam": (CX, 1200), "z0": 1.2},
    "I": {"scene": "radium", "audio": "peak", "mode": "room", "cam": (CX, 1100), "z0": 1.05},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
