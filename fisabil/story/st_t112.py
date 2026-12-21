# -*- coding: utf-8 -*-
"""FS-T112 — William Rankin (26 Jul 1959) ejected at ~14 km over a thunderstorm and was carried up and down
inside it for ~40 minutes before landing in a forest. Source: Rankin (1960); USMC record. Scene: storm_inside."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T112", "William Rankin", {
    "A": {"scene": "storm_inside", "audio": "hook", "mode": "inside", "cam": (CX, 900), "z0": 1.05, "period": 1.2, "toss": 0.4, "chute_s": 1.6},
    "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 900), "sky": "DUSK"},
    "C": {"scene": "storm_inside", "audio": "build", "mode": "eject", "cam": (CX, 960), "z0": 1.0},
    "D": {"scene": "storm_inside", "audio": "strike", "mode": "eject", "cam": (CX, 960), "z0": 1.05, "shake": 14, "shake_at": 0.5},
    "E": {"scene": "storm_inside", "audio": "fall", "mode": "inside", "cam": (CX, 900), "period": 1.5, "toss": 1.0, "lift": 0.6},
    "F": {"scene": "storm_inside", "audio": "strike", "mode": "inside", "cam": (CX, 900), "period": 0.9, "toss": 1.2, "shake": 12, "shake_at": 1.0},
    "G": {"scene": "storm_inside", "audio": "build", "mode": "inside", "cam": (CX, 900), "period": 2.2, "toss": 0.5, "hail_dy": 2.0},
    "H": {"scene": "jungle", "audio": "rise", "cam": (CX, 960),
          "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.7, "rim": "GOLD"}},
    "I": {"scene": "storm_inside", "audio": "peak", "mode": "inside", "cam": (CX, 900), "period": 2.6, "toss": 0.8},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
