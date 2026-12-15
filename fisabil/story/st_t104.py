# -*- coding: utf-8 -*-
"""FS-T104 — كولبي كومبس: survived a 1992 avalanche on Mount Foraker that killed his two climbing partners; woke
buried, then descended alone. Verified. Library snow + crevasse + stand_look. `python st_t104.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T104", "title": "Colby Coombs — 1992", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "متسلّق وقع من فوق جبل متجمد، وخسر رفاقه... وصحي مدفون في التلج لوحده",
        "١٩٩٢ — كولبي ورفيقين كانوا بيتسلقوا جبل عالي في ألاسكا",
        "وهما نازلين، انهيار تلجي هايل شالهم وطيّرهم من فوق",
        "كولبي وقع مسافة رهيبة، وغاب عن الوعي ساعات طويلة",
        "صحي لقى نفسه معلّق في الحبل، مدفون نص جسمه في التلج",
        "رفيقيه الاتنين كانوا راحوا في الانهيار، وفضل لوحده",
        "مكسور ومصاب، نزل الجبل الخطير خطوة خطوة بصبر",
        "بعد أيام من النزول المؤلم، وصل المخيم، ولقى النجدة",
        "متسلّق خرج من انهيار قتل رفاقه، ونزل جبل الموت لوحده",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1080), "sky": "STORM", "shake": 16, "shake_at": 0.35,
              "flash": [0.2], "actor": {"pose": "fall", "x": 0.5, "y": 1300, "s": 0.46, "rot": 0.5, "fear": 0.6, "rim": "COLD"}},
        "B": {"scene": "crevasse", "audio": "calm", "cam": (CX, 1080),
              "actor": {"pose": "walk", "x": 0.48, "y": 1300, "s": 0.46, "rim": "COLD"}},
        "C": {"scene": "snow", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "shake": 24, "shake_at": 0.3,
              "flash": [0.1], "actor": {"pose": "fall", "x": 0.5, "y": 1300, "s": 0.46, "rot": 0.7, "fear": 0.7, "rim": "COLD"}},
        "D": {"scene": "crevasse", "audio": "strike", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1260, "s": 0.5, "fear": 0.5, "rim": "RED"}},
        "E": {"scene": "crevasse", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1260, "s": 0.5, "rim": "COLD"}},
        "F": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK",
              "actor": {"pose": "kneel", "x": 0.5, "y": 1340, "s": 0.5, "head": 0.4, "fear": 0.3, "rim": "COLD"}},
        "G": {"scene": "crevasse", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "walk", "x": 0.48, "y": 1280, "s": 0.44, "rim": "AMBER"}},
        "H": {"scene": "snow", "audio": "rise", "cam": (CX, 1060), "sky": "DAWN",
              "actor": {"pose": "walk", "x": 0.5, "y": 1340, "s": 0.46, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل عبر المحيط لوحده على طوف خشب بسيط"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
