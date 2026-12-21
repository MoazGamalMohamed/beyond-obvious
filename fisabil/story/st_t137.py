# -*- coding: utf-8 -*-
"""FS-T137 — The Mary Celeste (Dec 1872): found drifting off the Azores by the Dei Gratia, nobody aboard, lifeboat gone, cargo and ~6 months of provisions intact; last log entry 9 days earlier; the captain, his wife and daughter and 7 crew never seen again. Source: Smithsonian (2007); Gibraltar salvage hearing 1873. Scene: ghost_ship."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T137", "Mary Celeste", {
    "A": {"scene": "ghost_ship", "audio": "hook", "cam": (CX, 900), "z0": 1.05, "zk": 0.08},
    "B": {"scene": "ghost_ship", "audio": "calm", "sx": 0.5, "cam": (CX, 960), "z0": 1.0},
    "C": {"scene": "ship_deck", "audio": "warm", "cam": (CX, 1000), "sky": "DAWN",
          "actor": {"pose": "stand", "x": 0.4, "y": 1340, "s": 0.6, "rim": "GOLD"}},
    "D": {"scene": "ghost_ship", "audio": "build", "ship2": True, "approach": True, "cam": (CX, 960), "z0": 1.0},
    "E": {"scene": "ghost_ship", "audio": "strike", "mode": "deck", "cam": (CX, 1150), "z0": 1.1},
    "F": {"scene": "ghost_ship", "audio": "quiet", "mode": "deck", "cam": (300, 1250), "z0": 1.4},
    "G": {"scene": "ghost_ship", "audio": "build", "mode": "log", "cam": (CX, 1150), "z0": 1.15},
    "H": {"scene": "ghost_ship", "audio": "quiet", "cam": (CX, 900), "z0": 1.15},
    "I": {"scene": "ghost_ship", "audio": "peak", "mode": "deck", "cam": (760, 1100), "z0": 1.3},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
