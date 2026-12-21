# -*- coding: utf-8 -*-
"""FS-T134 — Leonid Rogozov (Novolazarevskaya, Antarctica, 30 Apr 1961): the station's only doctor, he removed his own inflamed appendix in ~2 h with colleagues holding the lamp and mirror; back to work in ~2 weeks. Source: Rogozov & Bermel, BMJ 2009. Scene: polar_op."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T134", "Leonid Rogozov", {
    "A": {"scene": "polar_op", "audio": "hook", "mode": "op", "help": True, "cam": (CX, 1050), "z0": 1.15, "zk": 0.06},
    "B": {"scene": "polar_op", "audio": "calm", "mode": "station", "cam": (CX, 1050), "z0": 1.05},
    "C": {"scene": "polar_op", "audio": "quiet", "mode": "station", "ship": True, "cam": (CX, 1050), "z0": 1.05},
    "D": {"scene": "polar_op", "audio": "strike", "mode": "op", "pain": 1.0, "cam": (CX, 1050), "z0": 1.2, "shake": 8, "shake_at": 1.0},
    "E": {"scene": "polar_op", "audio": "build", "mode": "station", "cam": (CX, 1100), "z0": 1.2},
    "F": {"scene": "polar_op", "audio": "build", "mode": "op", "help": True, "cam": (CX, 1000), "z0": 1.1},
    "G": {"scene": "polar_op", "audio": "peak", "mode": "op", "help": True, "cam": (560, 1050), "z0": 1.45},
    "H": {"scene": "polar_op", "audio": "rise", "mode": "op", "done": 1.0, "cam": (CX, 1050), "z0": 1.15},
    "I": {"scene": "polar_op", "audio": "warm", "mode": "station", "cam": (CX, 1100), "z0": 1.1,
          "actor": {"pose": "walk", "walk_in": [0.1, 0.45], "y": 1250, "s": 0.5, "rim": "GOLD"}},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
