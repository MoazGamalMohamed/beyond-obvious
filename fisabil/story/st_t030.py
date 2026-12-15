# -*- coding: utf-8 -*-
"""FS-T030 — آنا باغنهولم: survived the lowest recorded accidental hypothermia (~13.7°C), her heart stopped for
hours under ice (1999), and she recovered. Verified. Library snow + underwater(under-ice) + hospital + stand_look.
`python st_t030.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T030", "title": "Anna Bagenholm — 1999", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ست وقعت تحت التلج، وقلبها وقف أكتر من ساعتين... ورجعت تعيش من تاني",
        "١٩٩٩ — آنا، دكتورة شابة، كانت بتتزحلق على التلج في النرويج",
        "وقعت في جدول متجمد، وجسمها دخل تحت طبقة تلج سميكة",
        "فضلت تحت المية المتجمدة أكتر من ساعة، لقيت فتحة صغيرة تتنفس منها",
        "في الآخر غابت عن الوعي، وحرارة جسمها نزلت ل١٣ درجة",
        "لما طلّعوها، كانت زي الميتة: مافيش نبض، ولا نفس، ولا حركة",
        "الدكاترة فضلوا على قاعدة مشهورة: محدش بيموت لحد ما يدفا ويفضل ميت",
        "دفّوا دمها بالأجهزة بالساعات، وفجأة... قلبها دقّ من تاني",
        "حرارة ١٣ درجة كانت المفروض تقتلها، هي اللي أنقذت مخها وخلّتها تعيش",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.4, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.4, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "underwater", "audio": "hook", "cam": (CX, 900), "torches": [[0.5, 0.6]],
              "actor": {"pose": "curl", "x": 0.5, "y": 820, "s": 0.5, "rim": "COLD"}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 1000), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.4, 0.56], "y": 1360, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "snow", "audio": "strike", "cam": (CX, 1080), "sky": "STORM", "shake": 16, "shake_at": 0.4, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 1340, "s": 0.5, "rim": "COLD", "rot": 20}},
        "D": {"scene": "underwater", "audio": "quiet", "cam": (CX, 900), "torches": [[0.5, 0.5]],
              "actor": {"pose": "curl", "x": 0.5, "y": 820, "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "underwater", "audio": "quiet", "cam": (CX, 920), "torches": [[0.5, 0.35]],
              "actor": {"pose": "curl", "x": 0.5, "y": 860, "s": 0.5, "rim": "COLD"}},
        "F": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "COLD"}},
        "G": {"scene": "hospital", "audio": "build", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "COLD"}},
        "H": {"scene": "hospital", "audio": "rise", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل ضربته الصاعقة ٧ مرات في حياته... وعاش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
