# -*- coding: utf-8 -*-
"""FS-T113 — Lascaux (Sept 1940): four teenagers found the cave and its ~17,000-year-old paintings, then told
their teacher. Source: French Ministry of Culture. Scene: cave_art (hole / crawl / gallery)."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T113", "Lascaux", {
    "A": {"scene": "cave_art", "audio": "hook", "mode": "gallery", "reveal": 0.9, "cam": (CX, 960), "z0": 1.0, "zk": 0.08,
          "actor": {"pose": "stand", "x": 0.6, "y": 1360, "s": 0.8, "arms_up": 0.6, "rim": "AMBER"}},
    "B": {"scene": "cave_art", "audio": "calm", "mode": "hole", "cam": (CX, 1150), "z0": 1.2,
          "actor": {"pose": "kneel", "x": 0.62, "y": 1300, "s": 0.7, "rim": "GOLD", "facing": -1}},
    "C": {"scene": "cave_art", "audio": "build", "mode": "hole", "cam": (CX, 1150), "z0": 1.15,
          "actor": {"pose": "walk", "walk_in": [0.9, 0.7], "y": 1240, "s": 0.6, "rim": "GOLD", "facing": -1}},
    "D": {"scene": "cave_art", "audio": "build", "mode": "crawl", "cam": (CX, 1050), "z0": 1.15, "lamp": (CX, 960), "reveal": 0.2},
    "E": {"scene": "cave_art", "audio": "strike", "mode": "gallery", "reveal": 0.55, "cam": (CX, 900), "z0": 1.0, "zk": 0.15,
          "actor": {"pose": "stand", "x": 0.55, "y": 1380, "s": 0.7, "arms_up": 0.5, "rim": "AMBER"}},
    "F": {"scene": "cave_art", "audio": "peak", "mode": "gallery", "reveal": 1.0, "cam": (CX, 880), "z0": 1.1, "lamp": (CX, 800)},
    "G": {"scene": "cave_art", "audio": "warm", "mode": "hole", "cam": (CX, 1150), "z0": 1.2,
          "actor": {"pose": "stand", "x": 0.3, "y": 1300, "s": 0.6, "rim": "GOLD"}},
    "H": {"scene": "cave_art", "audio": "rise", "mode": "gallery", "reveal": 0.8, "cam": (700, 800), "z0": 1.3, "lamp": (700, 760)},
    "I": {"scene": "cave_art", "audio": "peak", "mode": "gallery", "reveal": 1.0, "cam": (CX, 960), "z0": 1.0, "lamp": (CX, 900),
          "actor": {"pose": "stand", "x": 0.5, "y": 1400, "s": 0.6, "rim": "GOLD"}},
}, hero=False)
if __name__ == "__main__":
    run(SPEC)
