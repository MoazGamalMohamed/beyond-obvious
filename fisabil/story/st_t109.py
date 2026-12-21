# -*- coding: utf-8 -*-
"""FS-T109 — Lake Nyos (21 Aug 1986): a limnic eruption released a CO2 cloud that killed ~1,746 people and
livestock in the valleys below. Source: USGS; Kling et al. Science 1987. Scenes: lake_valley, lake_xsec."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T109", "Lake Nyos", {
    "A": {"scene": "lake_valley", "audio": "hook", "cam": (CX, 1250), "z0": 1.25, "zk": 0.06, "gas": 0.75, "cows": True},
    "B": {"scene": "lake_valley", "audio": "calm", "cam": (CX, 1050), "gas": 0.0, "cows": True},
    "C": {"scene": "lake_xsec", "audio": "build", "cam": (CX, 1100), "rise": 0.0},
    "D": {"scene": "lake_xsec", "audio": "strike", "cam": (CX, 1000), "rise": 1.0, "shake": 12, "shake_at": 0.6},
    "E": {"scene": "lake_valley", "audio": "fall", "cam": (CX, 1000), "gas": 0.35, "burst": 1.0, "cows": True},
    "F": {"scene": "lake_valley", "audio": "build", "cam": (CX, 1300), "z0": 1.2, "gas": 0.6, "cows": True},
    "G": {"scene": "lake_valley", "audio": "quiet", "cam": (CX, 1450), "z0": 1.25, "gas": 1.0, "cows": True},
    "H": {"scene": "lake_valley", "audio": "quiet", "cam": (CX, 1250), "dawn": 1.0, "gas": 1.0, "cows": True,
          "actor": {"pose": "stand", "x": 0.18, "y": 1560, "s": 0.5, "rim": "COLD", "fear": 0.4}},
    "I": {"scene": "bignum", "audio": "peak", "cam": (CX, 900), "num": "١٧٠٠", "lit": (200, 214, 200)},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
