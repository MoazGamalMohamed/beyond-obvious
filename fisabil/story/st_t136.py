# -*- coding: utf-8 -*-
"""FS-T136 — Dyatlov Pass (Feb 1959): nine experienced hikers cut their tent open from inside and fled into −25..−30 °C without boots; all died; a 2021 model points to a small slab avalanche. Source: Gaume & Puzrin, Commun. Earth Environ. 2021. Scene: dyatlov."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T136", "Dyatlov Pass", {
    "A": {"scene": "dyatlov", "audio": "hook", "cut": 1.0, "flee": 1.0, "cam": (CX, 1150), "z0": 1.15, "zk": 0.06},
    "B": {"scene": "snow", "audio": "calm", "cam": (CX, 960), "sky": "DAWN",
          "actor": {"pose": "walk", "walk_in": [0.2, 0.6], "y": 1340, "s": 0.6, "rim": "GOLD"}},
    "C": {"scene": "dyatlov", "audio": "quiet", "cam": (420, 1000), "z0": 1.35},
    "D": {"scene": "dyatlov", "audio": "strike", "cut": 1.0, "cam": (520, 960), "z0": 1.6, "shake": 8, "shake_at": 0.8},
    "E": {"scene": "dyatlov", "audio": "fall", "flee": 1.0, "cut": 1.0, "cam": (CX, 1200), "z0": 1.1},
    "F": {"scene": "dyatlov", "audio": "quiet", "search": 1.0, "fog": True, "cam": (CX, 1150), "z0": 1.1,
          "actor": {"pose": "stand", "x": 0.75, "y": 1330, "s": 0.5, "rim": "COLD"}},
    "G": {"scene": "crowd", "audio": "build", "cam": (CX, 1200), "z0": 1.3, "sky": "VOID", "n": 9},
    "H": {"scene": "dyatlov", "audio": "rise", "slab": 1.0, "cam": (420, 960), "z0": 1.4},
    "I": {"scene": "dyatlov", "audio": "peak", "slab": 1.0, "cam": (CX, 1000), "z0": 1.0},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
