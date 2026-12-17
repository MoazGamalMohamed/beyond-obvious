# -*- coding: utf-8 -*-
"""FS-T057 — رودني فوكس: survived a great white attack in 1963, needed hundreds of stitches, later became a shark
conservationist. Verified. Library sea_raft (fins) + underwater + hospital + stand_look. `python st_t057.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T057", "title": "Rodney Fox — 1963", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "قرش أبيض ضخم عضّ غطّاس وفتح جنبه كله... واتخيّط بميّات الغرز وعاش",
        "١٩٦٣ — رودني كان بطل صيد تحت المية في مسابقة",
        "وهو تحت المية، حاجة ضخمة ضربته بقوة رهيبة من الجنب",
        "كان قرش أبيض عملاق، مسك نص جسمه في بقّه",
        "رودني ضربه في عينه، فسابه، بس جنبه كان مفتوح والمية بقت حمرا",
        "طلع فوق، وهو ماسك بطنه بإيده، والدم في كل حتة",
        "وصّلوه المستشفى في آخر لحظة، وقلبه كان هيقف",
        "اتخيّط بميّات الغرز، وعاش، ورجع يغوص تاني بعدها",
        "راجل خرج من بين سنان أخطر قرش... وبقى أسطورة",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5,
              "glow": (210, 70, 60), "fins": [0.45], "actor": None},
        "B": {"scene": "underwater", "audio": "calm", "cam": (CX, 1080), "glow": (30, 80, 110),
              "actor": {"pose": "stand", "x": 0.5, "y": 1160, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "underwater", "audio": "strike", "cam": (CX, 1060), "glow": (40, 70, 100), "shake": 18, "shake_at": 0.4,
              "flash": [0.1], "actor": {"pose": "curl", "x": 0.5, "y": 1160, "s": 0.5, "fear": 0.7, "rim": "RED"}},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5,
              "glow": (200, 60, 54), "fins": [0.5], "shake": 14, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "fear": 0.8, "rim": "RED"}},
        "E": {"scene": "underwater", "audio": "fall", "cam": (CX, 1100), "glow": (120, 50, 50),
              "actor": {"pose": "reach", "x": 0.5, "y": 1160, "s": 0.5, "reach": 0.4, "fear": 0.5, "rim": "AMBER"}},
        "F": {"scene": "hospital", "audio": "strike", "cam": (CX, 1120), "shake": 6, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "fear": 0.4, "rim": "RED"}},
        "G": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "COLD"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: طفل عمره ٧ سنين عدّى شلالات نياجارا... وعاش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
