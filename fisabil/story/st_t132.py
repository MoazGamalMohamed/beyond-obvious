# -*- coding: utf-8 -*-
"""FS-T132 — Terry Fox (1980): after losing a leg to osteosarcoma at 18, ran ~42 km a day for 143 days (5,373 km) across Canada on a prosthesis; cancer returned and he died in 1981 aged 22; the annual Terry Fox Run has raised hundreds of millions. Source: Terry Fox Foundation; Library and Archives Canada. Scene: road_run."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T132", "Terry Fox", {
    "A": {"scene": "road_run", "audio": "hook", "weather": "rain", "van": True, "cam": (CX, 1150), "z0": 1.15, "zk": 0.06},
    "B": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1150), "z0": 1.35,
          "actor": {"pose": "stand", "x": 0.45, "y": 1340, "s": 0.6, "rim": "COLD"}},
    "C": {"scene": "hospital", "audio": "build", "cam": (CX, 1150), "z0": 1.3,
          "actor": {"pose": "kneel", "x": 0.5, "y": 1340, "s": 0.6, "rim": "GOLD"}},
    "D": {"scene": "road_run", "audio": "rise", "weather": "sun", "cam": (CX, 1150), "z0": 1.15},
    "E": {"scene": "road_run", "audio": "build", "mode": "map", "prog": 0.6, "cam": (CX, 960), "z0": 1.0},
    "F": {"scene": "road_run", "audio": "peak", "weather": "snow", "cheer": True, "van": True, "cam": (CX, 1150), "z0": 1.15},
    "G": {"scene": "road_run", "audio": "fall", "mode": "map", "prog": 0.62, "stop": True, "cam": (CX, 960), "z0": 1.05},
    "H": {"scene": "stand_look", "audio": "quiet", "cam": (CX, 1150), "z0": 1.15, "sky": "DUSK", "ground": 1380,
          "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "COLD"}},
    "I": {"scene": "road_run", "audio": "peak", "mode": "crowd", "cam": (CX, 1150), "z0": 1.1},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
