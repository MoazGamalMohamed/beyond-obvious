# -*- coding: utf-8 -*-
"""FS-T110 — Werner Forssmann (1929) pushed a catheter ~65 cm from his arm vein into his own heart and walked
to X-ray to prove it; Nobel 1956. Source: nobelprize.org. Scene: catheter (arm / xray / stairs)."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T110", "Werner Forssmann", {
    "A": {"scene": "catheter", "audio": "hook", "mode": "xray", "ins": 1.0, "cam": (CX, 1000), "z0": 1.0, "zk": 0.1},
    "B": {"scene": "hospital", "audio": "calm", "cam": (400, 1150), "z0": 1.45,
          "actor": {"pose": "stand", "x": 0.35, "y": 1340, "s": 0.6, "rim": "COLD"}},
    "C": {"scene": "interior", "audio": "build", "cam": (CX, 1150), "z0": 1.4, "win": True,
          "actor": {"pose": "stand", "x": 0.5, "y": 1340, "s": 0.8, "rim": "AMBER"}},
    "D": {"scene": "interior", "audio": "build", "cam": (CX, 1150), "z0": 1.35, "win": True,
          "actors": [{"pose": "stand", "x": 0.3, "y": 1340, "s": 0.8, "rim": "COLD"},
                     {"pose": "stand", "x": 0.68, "y": 1340, "s": 0.76, "rim": "AMBER", "facing": -1}]},
    "E": {"scene": "catheter", "audio": "strike", "mode": "arm", "ins": 1.0, "cam": (CX, 1150), "z0": 1.05, "zk": 0.12},
    "F": {"scene": "catheter", "audio": "build", "mode": "stairs", "cam": (CX, 1100), "z0": 1.2,
          "actor": {"pose": "walk", "walk_in": [0.15, 0.55], "y": 1250, "s": 0.8, "rim": "GOLD"}},
    "G": {"scene": "catheter", "audio": "peak", "mode": "xray", "ins": 1.0, "cam": (CX, 1050), "z0": 1.15, "zk": 0.1},
    "H": {"scene": "crowd", "audio": "quiet", "cam": (CX, 1200), "z0": 1.3, "sky": "VOID", "n": 9,
          "actor": {"pose": "stand", "x": 0.5, "y": 1380, "s": 0.6, "rim": "COLD"}},
    "I": {"scene": "catheter", "audio": "rise", "mode": "xray", "ins": 1.0, "cam": (CX, 1000), "z0": 1.0},
})
if __name__ == "__main__":
    run(SPEC)
