# -*- coding: utf-8 -*-
"""FS-T111 — Hachiko waited at Shibuya station for his owner Prof. Ueno every day for ~9 years after Ueno's
death (1925-1935). Source: Univ. of Tokyo. Scene: station (dog / train / seasons / statue)."""
import story_scenes_apr  # noqa: F401
from april_spec import mk, run
from story_engine import CX

SPEC = mk("T111", "Hachiko", {
    "A": {"scene": "station", "audio": "hook", "cam": (650, 1250), "z0": 1.3, "zk": 0.08, "dog": "sit", "dog_x": 0.55, "dog_s": 1.2, "snow": True, "sky": "STORM", "dog_rim": "GOLD"},
    "B": {"scene": "station", "audio": "calm", "cam": (CX, 1150), "z0": 1.25, "dog": "walk", "dog_x": 0.5, "dog_s": 0.7, "sky": "DAWN",
          "actor": {"pose": "stand", "x": 0.35, "y": 1340, "s": 0.7, "rim": "GOLD"}},
    "C": {"scene": "station", "audio": "warm", "cam": (CX, 1150), "z0": 1.2, "dog": "sit", "dog_x": 0.62, "dog_s": 0.75, "train": 0.35,
          "actor": {"pose": "walk", "walk_in": [0.2, 0.45], "y": 1340, "s": 0.7, "rim": "AMBER"}},
    "D": {"scene": "station", "audio": "quiet", "cam": (CX, 1150), "z0": 1.2, "sky": "STORM", "rain": True, "train": 0.0},
    "E": {"scene": "station", "audio": "build", "cam": (CX, 1200), "z0": 1.25, "dog": "sit", "dog_x": 0.55, "dog_s": 0.9, "train": 0.5},
    "F": {"scene": "station", "audio": "quiet", "cam": (CX, 1200), "z0": 1.25, "dog": "sit", "dog_x": 0.55, "dog_s": 0.9, "leaves": True},
    "G": {"scene": "station", "audio": "warm", "cam": (CX, 1200), "z0": 1.25, "dog": "sit", "dog_x": 0.6, "dog_s": 0.9,
          "actor": {"pose": "kneel", "x": 0.42, "y": 1360, "s": 0.7, "rim": "GOLD", "facing": 1}},
    "H": {"scene": "station", "audio": "quiet", "cam": (CX, 1200), "z0": 1.25, "dog": "sit", "dog_x": 0.55, "dog_s": 0.9, "snow": True, "sky": "STORM"},
    "I": {"scene": "station", "audio": "peak", "cam": (CX, 1150), "z0": 1.15, "statue": True, "sky": "DUSK"},
}, hero=False, floor={"G": 4.4})
if __name__ == "__main__":
    run(SPEC)
