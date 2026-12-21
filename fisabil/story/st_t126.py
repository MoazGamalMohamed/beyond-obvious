# -*- coding: utf-8 -*-
"""FS-T126 — Jean-Dominique Bauby (stroke Dec 1995, locked-in) dictated a whole book by blinking his left eyelid letter by letter (~200,000 blinks); published Mar 1997, he died days later. Source: Bauby (1997); Guardian obituary. Scene: blink."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T126", "Jean-Dominique Bauby", {
    "A": {"scene": "blink", "audio": "hook", "mode": "eye", "period": 1.6, "cam": (CX, 1000), "z0": 1.0, "zk": 0.06},
    "B": {"scene": "crowd", "audio": "calm", "cam": (CX, 1200), "z0": 1.3, "sky": "DUSK", "n": 9,
          "actor": {"pose": "stand", "x": 0.5, "y": 1380, "s": 0.7, "rim": "GOLD"}},
    "C": {"scene": "stand_look", "audio": "fall", "cam": (CX, 1150), "z0": 1.2, "sky": "STORM", "ground": 1380, "shake": 12, "shake_at": 1.0,
          "actor": {"pose": "fall", "x": 0.5, "y": 1250, "s": 0.8, "rot": 60, "rim": "RED"}},
    "D": {"scene": "blink", "audio": "quiet", "mode": "bed", "cam": (CX, 1150), "z0": 1.2},
    "E": {"scene": "blink", "audio": "quiet", "mode": "eye", "period": 3.0, "cam": (CX, 760), "z0": 1.35},
    "F": {"scene": "blink", "audio": "build", "mode": "bed", "cam": (650, 1150), "z0": 1.35},
    "G": {"scene": "blink", "audio": "rise", "mode": "eye", "period": 0.9, "cam": (CX, 1000), "z0": 1.0},
    "H": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1150), "z0": 1.3},
    "I": {"scene": "blink", "audio": "peak", "mode": "eye", "period": 1.2, "cam": (CX, 1100), "z0": 1.0},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
