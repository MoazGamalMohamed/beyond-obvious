# -*- coding: utf-8 -*-
"""FS-T131 — The Carrington Event (1-2 Sep 1859): Carrington saw a white-light flare; the CME arrived in <2 days; aurorae reached the tropics; telegraph lines sparked and some operators sent messages on auroral current alone. Source: NASA Science (2008); Carrington MNRAS 1859. Scene: solar."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T131", "Carrington Event", {
    "A": {"scene": "solar", "audio": "hook", "mode": "wires", "cam": (CX, 1000), "z0": 1.05, "zk": 0.08},
    "B": {"scene": "solar", "audio": "calm", "mode": "sun", "cam": (CX, 960), "z0": 1.0},
    "C": {"scene": "solar", "audio": "strike", "mode": "sun", "flare": 1.0, "cam": (CX, 880), "z0": 1.2},
    "D": {"scene": "solar", "audio": "build", "mode": "sun", "flare": 1.0, "cam": (CX - 60, 840), "z0": 1.7},
    "E": {"scene": "solar", "audio": "rise", "mode": "aurora", "tropic": True, "cam": (CX, 960), "z0": 1.0},
    "F": {"scene": "solar", "audio": "warm", "mode": "aurora", "cam": (CX, 1000), "z0": 1.05,
          "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "RED", "arms_up": 0.3}},
    "G": {"scene": "solar", "audio": "strike", "mode": "wires", "desk": True, "paper": True, "cam": (CX, 1100), "z0": 1.2},
    "H": {"scene": "solar", "audio": "build", "mode": "wires", "desk": True, "nobattery": True, "cam": (650, 1150), "z0": 1.35},
    "I": {"scene": "solar", "audio": "peak", "mode": "aurora", "cam": (CX, 1000), "z0": 1.0},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
