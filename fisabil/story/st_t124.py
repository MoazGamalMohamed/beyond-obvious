# -*- coding: utf-8 -*-
"""FS-T124 — USS Indianapolis (30 Jul 1945): torpedoed, sank in ~12 min; ~900 men in the water for 4-5 days with sharks; 316 survived of ~1,195. Source: NHHC. Scene: ship_sink."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T124", "USS Indianapolis", {
    "A": {"scene": "ship_sink", "audio": "hook", "men": 40, "fins": 4, "sun": 1.0, "cam": (CX, 1300), "z0": 1.3, "zk": 0.06},
    "B": {"scene": "ship_sink", "audio": "calm", "sink": 0.0, "cam": (CX, 1000), "z0": 1.1},
    "C": {"scene": "ship_sink", "audio": "strike", "sink": 0.0, "hit": 1.0, "cam": (CX, 1000), "z0": 1.1, "shake": 22, "shake_at": 0.3},
    "D": {"scene": "ship_sink", "audio": "fall", "sink": 0.7, "men": 20, "cam": (CX, 1100), "z0": 1.1},
    "E": {"scene": "ship_sink", "audio": "quiet", "men": 30, "cam": (CX, 1200), "z0": 1.15},
    "F": {"scene": "ship_sink", "audio": "quiet", "men": 30, "sun": 1.0, "cam": (CX, 1250), "z0": 1.25},
    "G": {"scene": "ship_sink", "audio": "strike", "men": 30, "fins": 5, "sun": 1.0, "cam": (CX, 1350), "z0": 1.35},
    "H": {"scene": "ship_sink", "audio": "rise", "men": 20, "plane": True, "sun": 1.0, "cam": (CX, 1000), "z0": 1.05},
    "I": {"scene": "bignum", "audio": "peak", "num": "٣١٦", "label": "من حوالي ١٢٠٠ بحّار"},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
