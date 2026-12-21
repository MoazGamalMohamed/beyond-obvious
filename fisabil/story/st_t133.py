# -*- coding: utf-8 -*-
"""FS-T133 — Ötzi (found 19 Sep 1991 by hikers in the Ötztal Alps, first taken for a recent accident): ~5,300 years old, with a copper axe and bow; an arrowhead found in his shoulder in 2001 showed he was killed. Source: South Tyrol Museum of Archaeology; Gostner & Vigl (2002). Scene: iceman."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T133", "Ötzi the Iceman", {
    "A": {"scene": "iceman", "audio": "hook", "mode": "glacier", "melt": 1.0, "cam": (CX, 1250), "z0": 1.25, "zk": 0.06,
          "actors": [{"pose": "stand", "x": 0.25, "y": 1330, "s": 0.6, "rim": "COLD"}, {"pose": "stand", "x": 0.78, "y": 1330, "s": 0.58, "rim": "COLD", "facing": -1}]},
    "B": {"scene": "walk_land", "audio": "calm", "cam": (CX, 1000), "sky": "DAWN",
          "actor": {"pose": "walk", "walk_in": [0.2, 0.6], "y": 1340, "s": 0.6, "rim": "GOLD"}},
    "C": {"scene": "iceman", "audio": "build", "mode": "glacier", "melt": 0.6, "cam": (CX, 1300), "z0": 1.45},
    "D": {"scene": "iceman", "audio": "build", "mode": "glacier", "melt": 1.0, "cam": (CX, 1200), "z0": 1.15,
          "actors": [{"pose": "kneel", "x": 0.35, "y": 1330, "s": 0.6, "rim": "COLD"}, {"pose": "stand", "x": 0.7, "y": 1330, "s": 0.6, "rim": "COLD", "facing": -1}]},
    "E": {"scene": "iceman", "audio": "strike", "mode": "tools", "cam": (CX, 1000), "z0": 1.05, "zk": 0.12},
    "F": {"scene": "iceman", "audio": "rise", "mode": "glacier", "melt": 1.0, "cam": (CX, 1350), "z0": 1.7},
    "G": {"scene": "iceman", "audio": "build", "mode": "xray", "cam": (CX, 900), "z0": 1.05, "zk": 0.15},
    "H": {"scene": "iceman", "audio": "strike", "mode": "xray", "cam": (CX - 200, 760), "z0": 1.6},
    "I": {"scene": "iceman", "audio": "peak", "mode": "glacier", "melt": 1.0, "cam": (CX, 1000), "z0": 1.0},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
