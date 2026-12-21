# -*- coding: utf-8 -*-
"""FS-T114 — John Paul Stapp (10 Dec 1954): rocket sled to ~1,017 km/h, stopped in ~1.4 s, ~46 g. Source: USAF Museum. Scene: rocket_sled."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T114", "John Paul Stapp", {
    "A": {"scene": "rocket_sled", "audio": "hook", "cam": (CX, 1250), "z0": 1.25, "zk": 0.1, "fire": 1.0, "speed": 1.0, "shake": 10, "shake_at": 1.0},
    "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 900), "sky": "DUSK", "broken": 0.6},
    "C": {"scene": "rocket_sled", "audio": "build", "cam": (CX, 1200), "z0": 1.2},
    "D": {"scene": "rocket_sled", "audio": "build", "cam": (CX, 1300), "z0": 1.4},
    "E": {"scene": "rocket_sled", "audio": "strike", "cam": (CX, 1250), "z0": 1.2, "fire": 1.0, "speed": 1.0, "shake": 16, "shake_at": 0.3},
    "F": {"scene": "rocket_sled", "audio": "fall", "cam": (CX, 1250), "z0": 1.25, "brake": 1.0, "speed": 0.4, "shake": 30, "shake_at": 0.15},
    "G": {"scene": "rocket_sled", "audio": "strike", "mode": "face", "press": 1.0, "cam": (CX, 960), "z0": 1.0, "shake": 14, "shake_at": 0.5},
    "H": {"scene": "rocket_sled", "audio": "quiet", "mode": "face", "press": 0.0, "red": 1.0, "cam": (CX, 960), "z0": 1.05},
    "I": {"scene": "interior", "audio": "peak", "cam": (CX, 1150), "z0": 1.3, "win": True,
          "actors": [{"pose": "stand", "x": 0.38, "y": 1340, "s": 0.8, "rim": "GOLD"}, {"pose": "stand", "x": 0.62, "y": 1340, "s": 0.6, "rim": "GOLD", "facing": -1}]},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
