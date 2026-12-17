# -*- coding: utf-8 -*-
"""FS-T086 — جينا جيزي: the first person known to survive symptomatic rabies without vaccination (2004,
the Milwaukee protocol). Verified. Library interior + hospital + stand_look. `python st_t086.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

CHILD = {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.46, "rim": "COLD"}
SPEC = {
    "pre": "FS-T086", "title": "Jeanna Giese — 2004", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "بنت جالها مرض كان بيموّت كل اللي بيجيله... وبقت أول واحدة تعيش بعده في التاريخ",
        "٢٠٠٤ — بنت صغيرة، اتعضّت من وطواط في الكنيسة",
        "ماخدتش العلاج في وقته، والمرض وصل مخها بعد أسابيع",
        "المرض ده لما أعراضه تبان، بيموّت كل اللي بيجيلهم تقريبا",
        "الدكاترة قدامهم حل واحد: تجربة جديدة محدش عملها قبل كده",
        "نوّموها نوم عميق أوي عشان يحموا مخها، وادّوها أدوية",
        "فضلوا أيام رعب، وجسمها بيحارب المرض وهي نايمة",
        "بمعجزة، البنت فاقت، وغلبت المرض، وبقت أول واحدة تعيش بعده",
        "بنت غلبت مرض محدش كان بيعيش منه... وفتحت أمل لغيرها",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "hospital", "audio": "hook", "cam": (CX, 1080),
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.46, "fear": 0.4, "rim": "COLD"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.44, "rim": "AMBER"}},
        "C": {"scene": "hospital", "audio": "strike", "cam": (CX, 1080), "shake": 8, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.46, "fear": 0.6, "rim": "RED"}},
        "D": {"scene": "hospital", "audio": "build", "cam": (CX, 1100), "actor": dict(CHILD, fear=0.3)},
        "E": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120), "actor": CHILD},
        "F": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1100), "actor": CHILD},
        "G": {"scene": "hospital", "audio": "rise", "cam": (CX, 1080),
              "actor": {"pose": "stand", "x": 0.5, "y": 1310, "s": 0.44, "rim": "AMBER"}},
        "H": {"scene": "hospital", "audio": "rise", "cam": (CX, 1060),
              "actor": {"pose": "stand", "x": 0.5, "y": 1310, "s": 0.46, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل عادي رمى نفسه تحت القطر عشان ينقذ غريب"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
