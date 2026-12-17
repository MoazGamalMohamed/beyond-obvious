# -*- coding: utf-8 -*-
"""FS-T089 — لوكا بارميتانو: water filled his helmet on a 2013 spacewalk; he felt his way back by hand and the
tether. Verified. Library space + interior + stand_look. `python st_t089.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

EARTH = (0.5, 1.28, 1.15)
SPEC = {
    "pre": "FS-T089", "title": "Luca Parmitano — 2013", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "رائد فضا المية بدأت تملا خوذته وهو في الفضا المفتوح... وكان هيغرق في الفراغ",
        "٢٠١٣ — لوكا كان بيمشي بره محطة الفضا في مهمة عادية",
        "فجأة، حسّ بمية بتتجمّع ورا راسه جوه الخوذة",
        "المية زادت، وغطّت ودانه، وبدأت تقرب من عينيه ومناخيره",
        "في الفراغ، مافيش فوق ولا تحت، والمية لازقة في وشّه",
        "الاتصال اتقطع، ومابقاش شايف، وكان هيتخنق بعيد عن الباب",
        "رجع للمحطة بإيده بس، ماشي ورا الحبل اللي ماسكه",
        "زمايله شدّوه جوّه بسرعة، وفتحوا الخوذة في آخر لحظة",
        "رائد فضا كان هيغرق في الفضا، ولقى طريقه بإيده بس",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "space", "audio": "hook", "cam": (CX, 1040), "earth": EARTH, "shake": 8, "shake_at": 0.35,
              "actor": {"pose": "curl", "x": 0.5, "y": 900, "s": 0.46, "fear": 0.5, "rim": "COLD"}},
        "B": {"scene": "space", "audio": "calm", "cam": (CX, 1040), "earth": (0.5, 1.3, 1.1), "craft": (0.78, 0.3, 0.3),
              "actor": {"pose": "reach", "x": 0.42, "y": 900, "s": 0.48, "reach": 0.4, "rim": "CYANW"}},
        "C": {"scene": "space", "audio": "strike", "cam": (CX, 1040), "earth": EARTH, "flash": [0.1],
              "actor": {"pose": "curl", "x": 0.5, "y": 900, "s": 0.46, "fear": 0.5, "rim": "COLD"}},
        "D": {"scene": "space", "audio": "build", "cam": (CX, 1040), "earth": EARTH,
              "actor": {"pose": "curl", "x": 0.5, "y": 900, "s": 0.46, "fear": 0.7, "rim": "RED"}},
        "E": {"scene": "space", "audio": "quiet", "cam": (CX, 1040), "earth": EARTH,
              "actor": {"pose": "curl", "x": 0.5, "y": 900, "s": 0.46, "fear": 0.6, "rim": "COLD"}},
        "F": {"scene": "space", "audio": "build", "cam": (CX, 1040), "earth": EARTH, "craft": (0.76, 0.32, 0.32),
              "actor": {"pose": "reach", "x": 0.5, "y": 900, "s": 0.48, "reach": 0.7, "rim": "AMBER"}},
        "G": {"scene": "space", "audio": "rise", "cam": (CX, 1040), "earth": EARTH, "craft": (0.72, 0.34, 0.34),
              "actor": {"pose": "reach", "x": 0.56, "y": 900, "s": 0.48, "reach": 0.8, "rim": "AMBER"}},
        "H": {"scene": "interior", "audio": "rise", "cam": (CX, 1060), "win": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "space", "audio": "peak", "cam": (CX, 1040), "earth": (0.5, 1.22, 1.35), "glow": (140, 190, 255),
              "actor": {"pose": "stand", "x": 0.5, "y": 920, "s": 0.5, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: جندي بعين واحدة حرّر مدينة كاملة لوحده"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
