# -*- coding: utf-8 -*-
"""FS-T123 — Clive Wearing: after herpes encephalitis (1985) he cannot hold new memories for more than seconds, yet greets his wife with joy each time and still plays music. Source: D. Wearing, Forever Today (2005); O. Sacks (2007). Scene: memory."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T123", "Clive Wearing", {
    "A": {"scene": "memory", "audio": "hook", "mode": "hug", "hug": 1.0, "cam": (CX, 1150), "z0": 1.2, "zk": 0.06},
    "B": {"scene": "memory", "audio": "warm", "mode": "piano", "cam": (CX, 1050), "z0": 1.1},
    "C": {"scene": "memory", "audio": "fall", "mode": "fade", "cam": (CX, 1000), "z0": 1.05},
    "D": {"scene": "memory", "audio": "quiet", "mode": "fade", "cam": (CX, 1000), "z0": 1.15},
    "E": {"scene": "memory", "audio": "build", "mode": "diary", "period": 0.6, "cam": (CX, 1000), "z0": 1.0, "zk": 0.1},
    "F": {"scene": "memory", "audio": "rise", "mode": "hug", "hug": 1.0, "cam": (CX, 1150), "z0": 1.25},
    "G": {"scene": "memory", "audio": "warm", "mode": "fade", "cam": (CX, 1000), "z0": 1.1},
    "H": {"scene": "memory", "audio": "peak", "mode": "piano", "cam": (420, 1150), "z0": 1.35},
    "I": {"scene": "memory", "audio": "warm", "mode": "piano", "cam": (CX, 1000), "z0": 1.0},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
