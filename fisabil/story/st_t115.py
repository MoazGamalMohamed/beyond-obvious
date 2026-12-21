# -*- coding: utf-8 -*-
"""FS-T115 — Lake Peigneur (20 Nov 1980): a Texaco drill pierced the Diamond Crystal salt mine; the lake drained into it, pulling in the rig and 11 barges; all 55 miners escaped. Source: Louisiana Geological Survey / MSHA. Scene: whirlpool."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T115", "Lake Peigneur", {
    "A": {"scene": "whirlpool", "audio": "hook", "cam": (CX, 1150), "z0": 1.1, "zk": 0.1, "drain": 0.9, "barges": 5, "rig": False},
    "B": {"scene": "whirlpool", "audio": "calm", "cam": (CX, 1000), "drain": 0.0},
    "C": {"scene": "whirlpool", "audio": "build", "cam": (CX, 1100), "z0": 1.2, "drain": 0.05},
    "D": {"scene": "whirlpool", "audio": "strike", "xsec": True, "bit": 1.0, "pour": 0.0, "cam": (CX, 960), "z0": 1.0, "shake": 12, "shake_at": 0.8},
    "E": {"scene": "whirlpool", "audio": "fall", "cam": (CX, 1100), "z0": 1.1, "drain": 0.6, "barges": 2},
    "F": {"scene": "whirlpool", "audio": "strike", "cam": (CX, 1150), "z0": 1.15, "drain": 1.0, "barges": 6, "shake": 10, "shake_at": 1.5},
    "G": {"scene": "whirlpool", "audio": "build", "xsec": True, "bit": 1.0, "pour": 1.0, "cam": (CX, 1250), "z0": 1.3,
          "actor": {"pose": "walk", "walk_in": [0.1, 0.4], "y": 1150, "s": 0.4, "rim": "GOLD"}},
    "H": {"scene": "whirlpool", "audio": "quiet", "cam": (CX, 1100), "empty": 1.0, "rig": False},
    "I": {"scene": "count", "audio": "peak", "total": 55, "survived": 55},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
