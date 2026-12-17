# -*- coding: utf-8 -*-
"""FS-T090 — ليو ميجور: a one-eyed Canadian soldier who, largely alone, forced the enemy out of Zwolle in a
single night (1945). Verified. Library walk_land + crowd + interior + stand_look. `python st_t090.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T090", "title": "Léo Major — 1945", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "جندي بعين واحدة حرّر مدينة كاملة من العدو... لوحده في ليلة واحدة",
        "في آخر الحرب العالمية، ليو، جندي كندي، كان خسر عينه في معركة قبلها",
        "رفض يرجع بيته، وقال هكمّل الحرب بعين واحدة",
        "ليلة، اتطوّع يروح يشوف مدينة محتلة قبل هجوم كبير عليها",
        "دخل المدينة لوحده في الضلمة، وزميله اتقتل جنبه",
        "من زعله وغضبه، قرر يحرّر المدينة بنفسه",
        "جري في الشوارع، يضرب نار ويرمي قنابل من كل ناحية",
        "خلّى العدو يفتكر إن جيش كامل داخل، فهربوا من المدينة",
        "جندي بعين واحدة خدع جيش، وحرّر مدينة بالكامل لوحده",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "walk_land", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "ground": 1370,
              "actor": {"pose": "walk", "x": 0.46, "y": 1350, "s": 0.52, "rim": "AMBER"}},
        "B": {"scene": "walk_land", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "ground": 1370,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.52, "rim": "AMBER"}},
        "C": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "D": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "VOID", "n": 10, "seed": 8,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "walk_land", "audio": "quiet", "cam": (CX, 1120), "sky": "VOID", "ground": 1370,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1350, "s": 0.5, "head": 0.4, "fear": 0.3, "rim": "COLD"}},
        "F": {"scene": "walk_land", "audio": "build", "cam": (CX, 1060), "sky": "STORM", "ground": 1370,
              "actor": {"pose": "reach", "x": 0.5, "y": 1350, "s": 0.52, "reach": 0.8, "rim": "RED"}},
        "G": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "STORM", "n": 14, "seed": 1,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.46, "rim": "GOLD"}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.56, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: إعصار شال شاب من الأرض وطيّره مسافة... ونزّله عايش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
