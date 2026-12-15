# -*- coding: utf-8 -*-
"""FS-T100 — أليكسِس سان مارتان: a stomach wound that never fully closed became a 'window' through which Dr.
Beaumont studied digestion (1822+). Verified. Library hospital + interior + stand_look. `python st_t100.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T100", "title": "Alexis St. Martin — 1822", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل اتجرح في معدته وفضلت فتحة مقفلتش... فبقى شباك عاش بيه العلم إزاي بنهضم",
        "١٨٢٢ — أليكسِس، شاب بيشتغل في التجارة، اتجرح بالغلط جرح خطير في بطنه",
        "دكتور عالجه، وعاش، بس الجرح في معدته فضل فتحة صغيرة مقفلتش",
        "من الفتحة دي، الدكتور كان يقدر يبص جوه المعدة وهي شغّالة",
        "طلب من أليكسِس يساعده في تجارب، مقابل شغل وأكل",
        "الدكتور كان يحطّ أكل مربوط في خيط جوه المعدة، ويشوف بيتهضم إزاي",
        "التجارب دي كشفت أسرار الهضم اللي محدش كان فاهمها",
        "أليكسِس عاش سنين طويلة بالفتحة دي، وعلّم العلم كتير",
        "حادثة مؤلمة بقت أول نافذة حقيقية على جسم الإنسان",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "hospital", "audio": "hook", "cam": (CX, 1080),
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.48, "fear": 0.3, "rim": "COLD"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "hospital", "audio": "build", "cam": (CX, 1080), "shake": 6, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.48, "fear": 0.4, "rim": "RED"}},
        "D": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1100),
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.48, "rim": "AMBER"}},
        "E": {"scene": "interior", "audio": "quiet", "cam": (CX, 1080), "win": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "F": {"scene": "hospital", "audio": "build", "cam": (CX, 1080),
              "actors": [{"pose": "reach", "x": 0.4, "y": 1310, "s": 0.46, "reach": 0.5, "rim": "AMBER"},
                         {"pose": "curl", "x": 0.6, "y": 1300, "s": 0.46, "rim": "AMBER"}], "actor": None},
        "G": {"scene": "hospital", "audio": "rise", "cam": (CX, 1060), "glow": (150, 200, 235),
              "actor": {"pose": "stand", "x": 0.5, "y": 1310, "s": 0.5, "rim": "GOLD"}},
        "H": {"scene": "interior", "audio": "rise", "cam": (CX, 1060), "win": 0.6,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: جندي فضل ٦ ساعات تحت النار عشان ينقذ رفاقه"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
