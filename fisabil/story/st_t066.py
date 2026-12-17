# -*- coding: utf-8 -*-
"""FS-T066 — هنرييتا لاكس: her cells (HeLa, 1951) became the first immortal human cell line and underpinned decades
of medicine. Verified. Library hospital + interior (lab, cell glows) + bignum. `python st_t066.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

HL = {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.64, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T066", "title": "Henrietta Lacks — 1951", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ست بسيطة ماتت من زمان... بس خلاياها عاشت للأبد وأنقذت ملايين",
        "١٩٥١ — هنرييتا، ست عادية، راحت المستشفى بمرض خطير",
        "الدكاترة أخدوا عيّنة من خلاياها من غير ما تعرف",
        "خلاياها طلعت غريبة: مابتموتش في المعمل، وبتفضل تزيد على طول",
        "هنرييتا ماتت بالمرض، بس خلاياها فضلت عايشة",
        "الخلايا دي اتوزّعت على معامل العالم كله، ولسه بتنمو لحد دلوقتي",
        "استخدموها في اكتشاف تطعيمات، وعلاج السرطان، ورحلات الفضا",
        "عيلتها عرفت القصة بعد سنين، والعالم كرّم اسمها أخيرا",
        "ست ماتت، بس جزء منها لسه بينقذ الناس كل يوم",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.2, "Z": 5.8},
    "beats": {
        "A": {"scene": "interior", "audio": "hook", "cam": (CX, 1080), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1000, 70, (120, 240, 160)], [0.5, 1080, 60, (120, 240, 160)], [0.68, 980, 55, (120, 240, 160)]],
              "actor": None},
        "B": {"scene": "hospital", "audio": "calm", "cam": (CX, 1120), "actor": HL},
        "C": {"scene": "hospital", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.64, "rim": "COLD"}},
        "D": {"scene": "interior", "audio": "build", "cam": (CX, 1080), "win": 0.76, "floor": 1440,
              "glows": [[0.35, 1000, 60, (120, 240, 160)], [0.5, 1060, 70, (120, 240, 160)], [0.65, 1000, 60, (120, 240, 160)]],
              "actor": None},
        "E": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.64, "rim": "COLD"}},
        "F": {"scene": "interior", "audio": "build", "cam": (CX, 1060), "win": 0.76, "floor": 1440,
              "glows": [[0.25, 1000, 60, (120, 240, 160)], [0.45, 1060, 60, (120, 240, 160)],
                        [0.6, 980, 60, (120, 240, 160)], [0.75, 1040, 60, (120, 240, 160)]], "actor": None},
        "G": {"scene": "interior", "audio": "rise", "cam": (CX, 1080), "win": 0.76, "floor": 1440,
              "glows": [[0.5, 1020, 80, (150, 255, 180)]], "actor": None},
        "H": {"scene": "stand_look", "audio": "warm", "cam": (CX, 1080), "sky": "DAWN", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.56, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "bignum", "audio": "peak", "cam": (CX, 1080), "num": "ملايين", "label": "اتنقذوا بخلاياها"},
        "Z": {"scene": "endcard", "audio": "end", "motif": "flash",
              "tease": "بكرة: عيلة غرّق مركبهم قطيع حيتان، وعاشوا ٣٨ يوم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
