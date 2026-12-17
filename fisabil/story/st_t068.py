# -*- coding: utf-8 -*-
"""FS-T068 — رشمة بيجوم: pulled alive from the Rana Plaza collapse after 17 days (2013). Verified. Library rubble +
crowd (rescue) + stand_look. `python st_t068.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

RB = {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.54, "rim": "COLD"}
SPEC = {
    "pre": "FS-T068", "title": "Reshma Begum — 2013", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "مبنى وقع على آلاف العمال... وبعد ١٧ يوم طلّعوا ست عايشة من تحت الأنقاض",
        "٢٠١٣ — مبنى مصانع ضخم في بنجلاديش انهار فجأة على اللي جوّه",
        "رشمة، عاملة شابة، اتحبست تحت الخرسانة والحديد",
        "فضلت في حتة فاضية صغيرة تحت الأنقاض، في الضلمة",
        "عاشت على أكل لقته مع عمال تانيين ماتوا حواليها، ومية قليلة",
        "فوق، فرق الإنقاذ كانت بتدوّر على حد عايش، واليأس بدأ يزيد",
        "بعد ١٧ يوم، عامل سمع صوتها الضعيف تحت الركام",
        "حفروا بالراحة، وطلّعوها عايشة والناس كلها مش مصدقة",
        "١٧ يوم تحت مبنى منهار، وطلعت بمعجزة قدام العالم كله",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "rubble", "audio": "hook", "cam": (CX, 1060), "shake": 14, "shake_at": 0.4, "flash": [0.2],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "fear": 0.4, "rim": "COLD"}},
        "B": {"scene": "rubble", "audio": "strike", "cam": (CX, 1040), "shake": 22, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "curl", "x": 0.5, "y": 1340, "s": 0.5, "fear": 0.7, "rim": "RED"}},
        "C": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1100), "actor": RB},
        "D": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.54, "rim": "COLD"}},
        "E": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1120), "actor": RB},
        "F": {"scene": "crowd", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "n": 14, "seed": 6, "jig": 0.3,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.5, "rim": "AMBER"}},
        "G": {"scene": "rubble", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "reach", "x": 0.5, "y": 1320, "s": 0.54, "reach": 0.5, "rim": "AMBER"}},
        "H": {"scene": "crowd", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "n": 16, "seed": 3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: شاب طلع عايش من تحطّم طيارتين... في حادثتين مختلفتين"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
