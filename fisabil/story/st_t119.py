# -*- coding: utf-8 -*-
"""FS-T119 — Antikythera mechanism: sponge divers found the wreck in 1900; a corroded bronze lump hid 30+ gears that modelled the sun, moon and eclipses (~2,000 years old). Source: NAM Athens; Freeth et al. Nature 2006. Scene: antikythera."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T119", "Antikythera mechanism", {
    "A": {"scene": "antikythera", "audio": "hook", "mode": "model", "cam": (CX, 1000), "z0": 1.0, "zk": 0.1, "eclipse": 1.0},
    "B": {"scene": "sea_raft", "audio": "calm", "cam": (CX, 960), "sky": "STORM"},
    "C": {"scene": "antikythera", "audio": "build", "mode": "seabed", "cam": (CX, 1150), "z0": 1.15},
    "D": {"scene": "antikythera", "audio": "quiet", "mode": "seabed", "diver": False, "cam": (CX, 1250), "z0": 1.3},
    "E": {"scene": "antikythera", "audio": "build", "mode": "seabed", "find": True, "cam": (470, 1300), "z0": 1.5},
    "F": {"scene": "antikythera", "audio": "rise", "mode": "lump", "xray": 0.0, "cam": (CX, 960), "z0": 1.0, "zk": 0.15},
    "G": {"scene": "antikythera", "audio": "strike", "mode": "lump", "xray": 1.0, "cam": (CX, 960), "z0": 1.05},
    "H": {"scene": "antikythera", "audio": "peak", "mode": "model", "eclipse": 1.0, "cam": (CX, 900), "z0": 1.1},
    "I": {"scene": "antikythera", "audio": "peak", "mode": "model", "cam": (CX, 1100), "z0": 1.0},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
