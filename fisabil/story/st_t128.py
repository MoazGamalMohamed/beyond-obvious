# -*- coding: utf-8 -*-
"""FS-T128 — Terracotta Army (Mar 1974): farmers digging a well near Xi'an struck a clay head; thousands of life-size soldiers, horses and chariots guarding Qin Shi Huang's tomb (~210 BC). Source: UNESCO WHC 441. Scene: terracotta."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T128", "Terracotta Army", {
    "A": {"scene": "terracotta", "audio": "hook", "mode": "pit", "reveal": 1.0, "cam": (CX, 1150), "z0": 1.1, "zk": 0.1},
    "B": {"scene": "terracotta", "audio": "calm", "mode": "well", "cam": (CX, 1150), "z0": 1.15},
    "C": {"scene": "terracotta", "audio": "strike", "mode": "well", "strike": 1.0, "cam": (CX + 40, 1350), "z0": 1.6},
    "D": {"scene": "terracotta", "audio": "build", "mode": "pit", "reveal": 0.15, "cam": (CX, 1250), "z0": 1.2},
    "E": {"scene": "terracotta", "audio": "rise", "mode": "pit", "reveal": 0.5, "cam": (CX, 1150), "z0": 1.1},
    "F": {"scene": "terracotta", "audio": "peak", "mode": "pit", "reveal": 1.0, "cam": (CX, 1000), "z0": 1.0},
    "G": {"scene": "terracotta", "audio": "quiet", "mode": "mound", "cam": (CX, 1100), "z0": 1.1},
    "H": {"scene": "terracotta", "audio": "quiet", "mode": "pit", "reveal": 1.0, "cam": (CX, 800), "z0": 1.4},
    "I": {"scene": "terracotta", "audio": "peak", "mode": "pit", "reveal": 1.0, "cam": (CX, 1100), "z0": 1.0},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
