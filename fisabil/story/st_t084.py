# -*- coding: utf-8 -*-
"""FS-T084 — راؤول والنبرج: a Swedish diplomat who issued protective passes and sheltered buildings to save tens
of thousands in Budapest (1944–45). Verified. Library crowd + interior + bignum + stand_look. `python st_t084.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T084", "title": "Raoul Wallenberg", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "دبلوماسي واحد أنقذ عشرات الآلاف من الموت... بورق حماية وجرأة ماتتصدقش",
        "في آخر الحرب العالمية، راؤول، دبلوماسي سويدي، راح مدينة تحت خطر رهيب",
        "آلاف الناس كانوا بيتساقوا للموت كل يوم قدام عينيه",
        "عمل ورق حماية رسمي، ووزّعه على أكبر عدد يقدر عليه",
        "أجّر بيوت كتير ورفع عليها علم بلده المحايدة عشان يحمي الناس",
        "وقف بنفسه قدام القطرات، وطلّع ناس منها بالورق ده",
        "وقف قدام الضباط بجرأة، وهدّد واتفاوض عشان ينقذ أرواح",
        "وهو مخاطر بحياته، أنقذ عشرات الآلاف من موت أكيد",
        "دبلوماسي واحد وقف قدام آلة الموت... وغلبها بالورق والشجاعة",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.6, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "crowd", "audio": "hook", "cam": (CX, 1120), "sky": "DUSK", "n": 16, "seed": 4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.5, "rim": "GOLD"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "crowd", "audio": "strike", "cam": (CX, 1120), "sky": "STORM", "n": 22, "seed": 7,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.46, "fear": 0.3, "rim": "COLD"}},
        "D": {"scene": "interior", "audio": "build", "cam": (CX, 1080), "win": 0.3,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.5, "reach": 0.6, "rim": "AMBER"}},
        "E": {"scene": "crowd", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "n": 14, "seed": 9,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.5, "rim": "AMBER"}},
        "F": {"scene": "crowd", "audio": "build", "cam": (CX, 1100), "sky": "DUSK", "n": 18, "seed": 2,
              "actor": {"pose": "reach", "x": 0.5, "y": 1350, "s": 0.5, "reach": 0.7, "rim": "GOLD"}},
        "G": {"scene": "crowd", "audio": "build", "cam": (CX, 1120), "sky": "STORM", "n": 16, "seed": 5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.5, "rim": "GOLD"}},
        "H": {"scene": "bignum", "audio": "peak", "cam": (CX, 980), "num": "عشرات الآلاف",
              "label": "أنقذهم من موت محقق", "lit": (214, 176, 94)},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: غطّاس لقى نفسه جوه بقّ حوت ضخم... وطلع عايش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
