# -*- coding: utf-8 -*-
"""FS-T092 — لويس واشكانسكي: the recipient of the first human-to-human heart transplant (1967, Barnard).
Verified. Library hospital + interior + stand_look. `python st_t092.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

DYING = {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.48, "rim": "COLD"}
SPEC = {
    "pre": "FS-T092", "title": "First heart transplant — 1967", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل قلبه كان بيموت... فعاش بقلب إنسان تاني، في أول عملية زرع قلب في التاريخ",
        "١٩٦٧ — لويس كان قلبه تعبان جدا، والموت قرّب منه",
        "دكتور جريء قرر يجرّب حاجة محدش عملها: يزرع له قلب جديد",
        "القلب جه من شابة ماتت في حادثة، وأهلها وافقوا يتبرّعوا",
        "العملية كانت مغامرة، محدش يعرف هتنجح ولا لأ",
        "الدكتور شال قلب لويس التعبان، وحطّ القلب الجديد مكانه",
        "اللحظة اللي القلب الجديد دقّ فيها، التاريخ اتغيّر",
        "لويس صحي وعاش بقلب غيره، وفتح باب أنقذ ملايين بعده",
        "أول قلب يدقّ في صدر إنسان تاني... بدأ عصر جديد في الطب",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "hospital", "audio": "hook", "cam": (CX, 1080),
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.48, "fear": 0.4, "rim": "COLD"}},
        "B": {"scene": "hospital", "audio": "calm", "cam": (CX, 1100), "actor": DYING},
        "C": {"scene": "hospital", "audio": "build", "cam": (CX, 1060),
              "actor": {"pose": "stand", "x": 0.5, "y": 1310, "s": 0.5, "rim": "AMBER"}},
        "D": {"scene": "interior", "audio": "quiet", "cam": (CX, 1080), "win": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.46, "rim": "COLD"}},
        "E": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120), "actor": dict(DYING, fear=0.3)},
        "F": {"scene": "hospital", "audio": "build", "cam": (CX, 1080), "actor": DYING},
        "G": {"scene": "hospital", "audio": "rise", "cam": (CX, 1060), "glow": (255, 150, 140),
              "actor": {"pose": "stand", "x": 0.5, "y": 1310, "s": 0.5, "rim": "GOLD"}},
        "H": {"scene": "hospital", "audio": "rise", "cam": (CX, 1040),
              "actor": {"pose": "stand", "x": 0.5, "y": 1310, "s": 0.5, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست برجل واحدة خدعت أخطر جهاز مخابرات في الحرب"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
