# -*- coding: utf-8 -*-
"""FS-T117 — 1925 serum run: ~20 mushers and 100+ dogs relayed diphtheria antitoxin ~1,085 km to Nome in ~5.5 days; Togo ran the longest leg over sea ice. Source: NPS Iditarod NHT. Scene: dogsled."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T117", "Serum run to Nome", {
    "A": {"scene": "dogsled", "audio": "hook", "blizzard": 0.8, "lead": True, "sx": 0.3, "scale": 1.1, "cam": (CX, 1250), "z0": 1.1, "zk": 0.08},
    "B": {"scene": "station", "audio": "quiet", "cam": (CX, 1150), "z0": 1.2, "snow": True, "sky": "STORM",
          "actor": {"pose": "kneel", "x": 0.4, "y": 1360, "s": 0.6, "rim": "COLD"}},
    "C": {"scene": "snow", "audio": "build", "cam": (CX, 960), "sky": "STORM"},
    "D": {"scene": "dogsled", "audio": "build", "blizzard": 0.2, "relay": True, "enter": True, "sx": 0.2, "cam": (CX, 1250), "z0": 1.2},
    "E": {"scene": "dogsled", "audio": "strike", "blizzard": 0.6, "enter": True, "sx": 0.25, "cam": (CX, 1250), "z0": 1.2},
    "F": {"scene": "dogsled", "audio": "fall", "blizzard": 1.0, "night": True, "cam": (CX, 1250), "z0": 1.25},
    "G": {"scene": "dogsled", "audio": "build", "blizzard": 0.7, "ice": True, "lead": True, "sx": 0.3, "scale": 1.1, "cam": (CX, 1250), "z0": 1.1},
    "H": {"scene": "dogsled", "audio": "rise", "blizzard": 0.2, "town": True, "night": True, "cam": (CX, 1200), "z0": 1.15},
    "I": {"scene": "dogsled", "audio": "peak", "blizzard": 0.1, "town": True, "lead": True, "cam": (CX, 1150), "z0": 1.1},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
