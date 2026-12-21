# -*- coding: utf-8 -*-
"""FS-T121 — Tunguska (30 Jun 1908): an airburst flattened ~80 million trees over ~2,150 km²; a man ~65 km away was thrown from his chair; no crater was ever found. Source: NASA (2008). Scene: tunguska."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T121", "Tunguska event", {
    "A": {"scene": "tunguska", "audio": "hook", "blast": 1.0, "cam": (CX, 1250), "z0": 1.2, "zk": 0.06, "shake": 20, "shake_at": 0.3},
    "B": {"scene": "tunguska", "audio": "build", "ball": 1.0, "cam": (CX, 900), "z0": 1.0},
    "C": {"scene": "tunguska", "audio": "strike", "ball": 1.0, "blast": 0.4, "cam": (CX, 1000), "z0": 1.05, "shake": 14, "shake_at": 0.3},
    "D": {"scene": "stand_look", "audio": "fall", "cam": (CX, 1150), "z0": 1.2, "sky": "DAWN", "ground": 1380, "shake": 18, "shake_at": 0.4,
          "actor": {"pose": "fall", "x": 0.45, "y": 1250, "s": 0.8, "rot": 40, "rim": "GOLD"}},
    "E": {"scene": "tunguska", "audio": "quiet", "aerial": True, "cam": (CX, 960), "z0": 1.0, "zk": 0.15},
    "F": {"scene": "tunguska", "audio": "build", "blast": 1.0, "cam": (CX, 1350), "z0": 1.35},
    "G": {"scene": "tunguska", "audio": "quiet", "aerial": True, "cam": (CX, 960), "z0": 1.6,
          "actor": {"pose": "stand", "x": 0.5, "y": 1000, "s": 0.3, "rim": "GOLD"}},
    "H": {"scene": "tunguska", "audio": "rise", "ball": 1.0, "cam": (CX, 800), "z0": 1.2},
    "I": {"scene": "tunguska", "audio": "peak", "aerial": True, "cam": (CX, 960), "z0": 1.0},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
