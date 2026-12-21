# -*- coding: utf-8 -*-
"""FS-T116 — Ben Underwood (1992-2009) lost both eyes to retinoblastoma at 3 and learned to echolocate with tongue clicks: ran, cycled, played ball. Source: People (2006), CBS (2007). Scene: echo."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T116", "Ben Underwood", {
    "A": {"scene": "echo", "audio": "hook", "ride": True, "period": 0.9, "cam": (CX, 1150), "z0": 1.15, "zk": 0.08},
    "B": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1150), "z0": 1.35,
          "actor": {"pose": "stand", "x": 0.45, "y": 1340, "s": 0.5, "rim": "COLD"}},
    "C": {"scene": "interior", "audio": "warm", "cam": (CX, 1150), "z0": 1.35, "win": True,
          "actors": [{"pose": "kneel", "x": 0.4, "y": 1340, "s": 0.8, "rim": "GOLD"}, {"pose": "stand", "x": 0.6, "y": 1360, "s": 0.5, "rim": "GOLD", "facing": -1}]},
    "D": {"scene": "echo", "audio": "build", "period": 1.6, "bx": 0.4, "cam": (CX, 1100), "z0": 1.2},
    "E": {"scene": "echo", "audio": "build", "period": 1.2, "bx": 0.35, "cam": (CX, 1100), "z0": 1.1},
    "F": {"scene": "echo", "audio": "rise", "period": 0.8, "bx": 0.3, "cam": (CX, 1050), "z0": 1.05},
    "G": {"scene": "echo", "audio": "peak", "ride": True, "ball": True, "period": 0.9, "cam": (CX, 1100), "z0": 1.1},
    "H": {"scene": "crowd", "audio": "warm", "cam": (CX, 1200), "z0": 1.3, "sky": "VOID", "n": 9,
          "actor": {"pose": "stand", "x": 0.5, "y": 1380, "s": 0.6, "rim": "GOLD"}},
    "I": {"scene": "echo", "audio": "peak", "period": 1.4, "bx": 0.5, "cam": (CX, 1000), "z0": 1.0,
          "actor": {"pose": "stand", "s": 0.8, "rim": "GOLD", "arms_up": 0.3}},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
