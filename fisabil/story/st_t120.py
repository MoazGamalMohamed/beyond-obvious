# -*- coding: utf-8 -*-
"""FS-T120 — Chernobyl (May 1986): Ananenko, Bespalov and Baranov waded the flooded basement under the burning reactor and opened the drain valves; all three lived for years after. Source: IAEA INSAG-7; Ananenko interviews. Scene: reactor."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T120", "Chernobyl volunteers", {
    "A": {"scene": "reactor", "audio": "hook", "mode": "basement", "n_men": 3, "flicker": 1.0, "cam": (CX, 1150), "z0": 1.15, "zk": 0.08},
    "B": {"scene": "reactor", "audio": "strike", "mode": "outside", "cam": (CX, 1000), "z0": 1.05},
    "C": {"scene": "reactor", "audio": "quiet", "mode": "basement", "n_men": 0, "cam": (CX, 1050), "z0": 1.1},
    "D": {"scene": "reactor", "audio": "build", "mode": "outside", "cam": (CX, 1050), "z0": 1.25, "shake": 10, "shake_at": 2.0},
    "E": {"scene": "reactor", "audio": "build", "mode": "basement", "n_men": 0, "cam": (900, 950), "z0": 1.4},
    "F": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1150), "z0": 1.15, "sky": "STORM", "ground": 1380,
          "actors": [{"pose": "stand", "x": 0.3, "y": 1350, "s": 0.7, "rim": "COLD"}, {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.7, "rim": "COLD"},
                     {"pose": "stand", "x": 0.7, "y": 1350, "s": 0.7, "rim": "COLD"}]},
    "G": {"scene": "reactor", "audio": "fall", "mode": "basement", "n_men": 3, "flicker": 1.0, "cam": (CX, 1150), "z0": 1.2},
    "H": {"scene": "reactor", "audio": "strike", "mode": "basement", "n_men": 2, "turn": 1.0, "drain": 1.0, "cam": (800, 1000), "z0": 1.3},
    "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1150), "z0": 1.1, "sky": "DAWN", "rays": True, "ground": 1380,
          "actors": [{"pose": "stand", "x": 0.3, "y": 1350, "s": 0.7, "rim": "GOLD"}, {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.7, "rim": "GOLD"},
                     {"pose": "stand", "x": 0.7, "y": 1350, "s": 0.7, "rim": "GOLD"}]},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
