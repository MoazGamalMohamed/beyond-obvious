# -*- coding: utf-8 -*-
"""FS-T118 — Barry Marshall (1984) drank a culture of H. pylori, developed gastritis, and proved bacteria cause ulcers; Nobel 2005 with Robin Warren. Source: nobelprize.org. Scene: bacteria."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T118", "Barry Marshall", {
    "A": {"scene": "bacteria", "audio": "hook", "mode": "glass", "drink": 1.0, "cam": (600, 1100), "z0": 1.3, "zk": 0.08,
          "actor": {"pose": "stand", "x": 0.45, "y": 1330, "s": 0.9, "rim": "COLD"}},
    "B": {"scene": "crowd", "audio": "calm", "cam": (CX, 1200), "z0": 1.3, "sky": "VOID", "n": 9},
    "C": {"scene": "bacteria", "audio": "build", "mode": "micro", "inflame": 0.2, "cam": (CX, 960), "z0": 1.0},
    "D": {"scene": "crowd", "audio": "quiet", "cam": (CX, 1200), "z0": 1.3, "sky": "VOID", "n": 9, "jig": 1.0,
          "actor": {"pose": "stand", "x": 0.5, "y": 1380, "s": 0.6, "rim": "COLD"}},
    "E": {"scene": "bacteria", "audio": "build", "mode": "glass", "drink": 0.0, "cam": (CX, 1150), "z0": 1.25,
          "actor": {"pose": "stand", "x": 0.4, "y": 1330, "s": 0.9, "rim": "AMBER"}},
    "F": {"scene": "bacteria", "audio": "strike", "mode": "glass", "drink": 1.0, "cam": (600, 1100), "z0": 1.3,
          "actor": {"pose": "stand", "x": 0.45, "y": 1330, "s": 0.9, "rim": "RED", "fear": 0.6}},
    "G": {"scene": "bacteria", "audio": "fall", "mode": "micro", "inflame": 1.0, "cam": (CX, 960), "z0": 1.0, "zk": 0.15},
    "H": {"scene": "bacteria", "audio": "rise", "mode": "cure", "inflame": 0.4, "cam": (CX, 960), "z0": 1.0},
    "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1150), "z0": 1.1, "sky": "DAWN", "rays": True, "ground": 1380,
          "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.7, "rim": "GOLD", "arms_up": 0.4}},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
