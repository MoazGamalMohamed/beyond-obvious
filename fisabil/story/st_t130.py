# -*- coding: utf-8 -*-
"""FS-T130 — Ernest Hemingway (Jan 1954, Uganda): his plane clipped a wire and crashed near Murchison Falls; the rescue plane next day caught fire on take-off and he butted the jammed door open; papers worldwide printed his obituary. Source: JFK Library Hemingway Collection; AP/NYT Jan 1954. Scene: bush_crash."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T130", "Hemingway", {
    "A": {"scene": "bush_crash", "audio": "hook", "fire": 1.0, "door": True, "cam": (CX, 1150), "z0": 1.2, "zk": 0.06},
    "B": {"scene": "bush_crash", "audio": "calm", "crash": 0.0, "cam": (CX, 900), "z0": 1.0},
    "C": {"scene": "bush_crash", "audio": "strike", "crash": 1.0, "wire": True, "cam": (CX, 1000), "z0": 1.05, "shake": 18, "shake_at": 2.5},
    "D": {"scene": "bush_crash", "audio": "quiet", "night": 1.0, "cam": (CX, 1150), "z0": 1.15,
          "actor": {"pose": "kneel", "x": 0.25, "y": 1330, "s": 0.6, "rim": "AMBER"}},
    "E": {"scene": "crowd", "audio": "build", "cam": (CX, 1200), "z0": 1.3, "sky": "VOID", "n": 9},
    "F": {"scene": "bush_crash", "audio": "strike", "fire": 1.0, "cam": (CX, 1150), "z0": 1.15, "shake": 12, "shake_at": 0.8},
    "G": {"scene": "bush_crash", "audio": "fall", "fire": 1.0, "door": True, "cam": (700, 1200), "z0": 1.35},
    "H": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1150), "z0": 1.3,
          "actor": {"pose": "stand", "x": 0.45, "y": 1340, "s": 0.6, "rim": "GOLD"}},
    "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1150), "z0": 1.1, "sky": "DUSK", "rays": True, "ground": 1380,
          "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.7, "rim": "GOLD"}},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
