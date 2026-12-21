# -*- coding: utf-8 -*-
"""FS-T122 — The Christmas truce (24-25 Dec 1914): German and British soldiers sang, met in No Man's Land, swapped gifts and in places played football. Source: Imperial War Museums. Scene: trenches."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T122", "Christmas truce", {
    "A": {"scene": "trenches", "audio": "hook", "dawn": 1.0, "ball": True, "cam": (CX, 1250), "z0": 1.2, "zk": 0.06},
    "B": {"scene": "trenches", "audio": "quiet", "cam": (CX, 1100), "z0": 1.05},
    "C": {"scene": "trenches", "audio": "build", "cam": (CX, 1200), "z0": 1.25},
    "D": {"scene": "trenches", "audio": "warm", "candles": True, "cam": (CX, 1000), "z0": 1.3},
    "E": {"scene": "trenches", "audio": "warm", "candles": True, "sing": True, "cam": (CX, 1100), "z0": 1.1},
    "F": {"scene": "trenches", "audio": "build", "dawn": 1.0, "cam": (CX, 1250), "z0": 1.2,
          "actor": {"pose": "walk", "walk_in": [0.1, 0.35], "y": 1300, "s": 0.7, "rim": "GOLD", "arms_up": 0.3}},
    "G": {"scene": "trenches", "audio": "rise", "dawn": 1.0, "meet": 1.0, "cam": (CX, 1200), "z0": 1.15},
    "H": {"scene": "trenches", "audio": "peak", "dawn": 1.0, "ball": True, "cam": (CX, 1250), "z0": 1.15},
    "I": {"scene": "trenches", "audio": "warm", "candles": True, "sing": True, "meet": 1.0, "cam": (CX, 1150), "z0": 1.05},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
