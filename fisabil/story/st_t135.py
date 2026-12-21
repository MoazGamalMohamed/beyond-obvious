# -*- coding: utf-8 -*-
"""FS-T135 — John Snow (Soho, 1854): mapped cholera deaths, found them clustered round the Broad Street pump, had the handle removed; the well was later found beside a cesspit. Source: UCLA Epidemiology John Snow site; Snow (1855). Scene: cholera_map."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T135", "John Snow", {
    "A": {"scene": "cholera_map", "audio": "hook", "mode": "map", "full": True, "dots": 1.0, "reveal": 1.0, "cam": (CX, 960), "z0": 1.0, "zk": 0.1},
    "B": {"scene": "cholera_map", "audio": "quiet", "mode": "street", "queue": True, "cam": (CX, 1100), "z0": 1.05},
    "C": {"scene": "cholera_map", "audio": "build", "mode": "street", "miasma": True, "cam": (CX, 1100), "z0": 1.1},
    "D": {"scene": "cholera_map", "audio": "build", "mode": "street", "cam": (CX, 1150), "z0": 1.15,
          "actor": {"pose": "stand", "x": 0.3, "y": 1330, "s": 0.7, "rim": "GOLD"}},
    "E": {"scene": "cholera_map", "audio": "rise", "mode": "map", "dots": 0.6, "cam": (CX, 960), "z0": 1.0},
    "F": {"scene": "cholera_map", "audio": "peak", "mode": "map", "dots": 1.0, "reveal": 1.0, "cam": (560, 900), "z0": 1.4},
    "G": {"scene": "cholera_map", "audio": "strike", "mode": "street", "handle_off": True, "cam": (CX, 1100), "z0": 1.15,
          "actor": {"pose": "stand", "x": 0.3, "y": 1330, "s": 0.7, "rim": "GOLD"}},
    "H": {"scene": "cholera_map", "audio": "build", "mode": "map", "dots": 1.0, "reveal": 1.0, "sewer": True, "cam": (CX, 1150), "z0": 1.1},
    "I": {"scene": "cholera_map", "audio": "peak", "mode": "map", "dots": 1.0, "reveal": 1.0, "cam": (CX, 960), "z0": 1.0},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
