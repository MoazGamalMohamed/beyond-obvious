# -*- coding: utf-8 -*-
"""FS-T069 — أوستن هاتش: survived two separate private-plane crashes years apart. Verified. Library plane_air +
hospital + stand_look. `python st_t069.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T069", "title": "Austin Hatch — two crashes", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "شاب نجا من تحطّم طيارة خاصة مرتين... في حادثتين منفصلتين بسنين",
        "أوستن كان طفل لما ركب طيارة عيلته الصغيرة أول مرة",
        "الطيارة اتحطمت، وخسر ناس غاليين عليه، بس هو عاش",
        "كبر، وبقى لاعب موهوب، وحياته بدأت تتعدّل",
        "وبعد سنين، ركب طيارة خاصة تانية مع عيلته",
        "الطيارة دي كمان اتحطمت، في ظروف شبه الأولى",
        "أوستن خسر تاني، واتأذى بشدة، بس نجا من الموت مرة كمان",
        "حارب عشان يمشي ويتكلم تاني، ورفض يستسلم",
        "شاب نجا من اللي بيحصل مرة في العمر... مرتين",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 1000), "broken": True, "shake": 16, "shake_at": 0.5,
              "flash": [0.3]},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 1040), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.42, "rim": "AMBER"}},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1020), "broken": True, "shake": 22, "shake_at": 0.3,
              "flash": [0.1]},
        "D": {"scene": "stand_look", "audio": "build", "cam": (CX, 1080), "sky": "DAWN", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.54, "rim": "AMBER"}},
        "E": {"scene": "plane_air", "audio": "build", "cam": (CX, 1040), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.42, "rim": "AMBER"}},
        "F": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1020), "broken": True, "shake": 22, "shake_at": 0.3,
              "flash": [0.12]},
        "G": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "fear": 0.3, "rim": "COLD"}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.56, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "arms_up": 0.3, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل ادّعى إنه قنصل، وأنقذ آلاف من الموت"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
