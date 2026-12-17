# -*- coding: utf-8 -*-
"""FS-T053 — فال بلاموود: survived three crocodile "death rolls" in Kakadu, 1985. Verified. Library crocodile +
sea_raft (canoe) + stand_look. `python st_t053.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

VAL = {"pose": "stand", "x": 0.42, "y": 1270, "s": 0.48, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T053", "title": "Val Plumwood — 1985", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "تمساح مسك ست وعملها لفّة الموت تحت المية ٣ مرات... وطلعت تحكي",
        "١٩٨٥ — فال، باحثة أسترالية، كانت بتجدّف في قارب صغير في محمية",
        "فكرت إن الحاجة اللي عايمة قدامها خشبة... وطلعت تمساح ضخم",
        "التمساح ضرب القارب، وشدّها تحت المية فجأة",
        "لفّها تحت المية بعنف، لفّة الموت اللي بيخلّص بيها على فريسته",
        "سابها لحظة، فحاولت تطلع على الطين اللي بيزحلق",
        "مسكها تاني، ولفّها، وعملها تلات مرات ورا بعض",
        "في الآخر قدرت تتعلّق وتزحف بعيد بجروح رهيبة",
        "ست خرجت من بقّ تمساح بعد ٣ لفّات موت... وعاشت تحكي",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "crocodile", "audio": "hook", "cam": (CX, 1080), "cx": 0.5, "roll": 0.8, "actor": None},
        "B": {"scene": "sea_raft", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "glow": (120, 140, 110), "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "rim": "AMBER"}},
        "C": {"scene": "crocodile", "audio": "strike", "cam": (CX, 1060), "cx": 0.58, "shake": 18, "shake_at": 0.4,
              "flash": [0.1], "actor": dict(VAL, fear=0.6)},
        "D": {"scene": "crocodile", "audio": "strike", "cam": (CX, 1080), "cx": 0.5, "roll": 1.0, "shake": 20, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.44, "y": 1290, "s": 0.46, "fear": 0.8, "rim": "RED"}},
        "E": {"scene": "crocodile", "audio": "fall", "cam": (CX, 1100), "cx": 0.6,
              "actor": {"pose": "reach", "x": 0.42, "y": 1280, "s": 0.46, "reach": 0.5, "fear": 0.6, "rim": "AMBER"}},
        "F": {"scene": "crocodile", "audio": "strike", "cam": (CX, 1080), "cx": 0.5, "roll": 1.0, "shake": 16, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.46, "y": 1290, "s": 0.46, "fear": 0.7, "rim": "RED"}},
        "G": {"scene": "crocodile", "audio": "build", "cam": (CX, 1100), "cx": 0.62,
              "actor": {"pose": "curl", "x": 0.4, "y": 1300, "s": 0.48, "reach": 0.4, "rim": "AMBER"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1100), "sky": "DAWN", "ground": 1380, "gcol": (14, 18, 12),
              "actor": {"pose": "curl", "x": 0.5, "y": 1368, "s": 0.5, "reach": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: رائد فضا كان هيموت في أول مشي بره المركبة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
