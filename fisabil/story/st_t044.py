# -*- coding: utf-8 -*-
"""FS-T044 — نيكولاس وينتون: organised the Kindertransport that saved 669 children from Prague in 1939 and stayed
silent for 50 years. Verified. Library interior/crowd/ship_deck + bignum payoff. `python st_t044.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

DESK = {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T044", "title": "Nicholas Winton — 669", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل أنقذ ٦٦٩ طفل من الموت، ومحدش عرف قصته ٥٠ سنة",
        "قبل الحرب العالمية بشهور، نيكولاس، شاب إنجليزي، سافر براغ في إجازة",
        "لقى عيلات مرعوبة عارفة إن الخطر جاي على عيالها",
        "قرر ينقذ أكبر عدد من الأطفال، ويطلّعهم بالقطر لإنجلترا",
        "رتّب قطرات، ودوّر على عيلات تاخدهم عندها، ولمّ ورق وفلوس",
        "طلّع ٦٦٩ طفل من الخطر، ووصّلهم لبيوت آمنة",
        "بعد الحرب، سكت خالص، وحطّ ورقه في علبة ونسيها ٥٠ سنة",
        "١٩٨٨ — مراته لقت العلبة، وبرنامج في التلفزيون جمعه بالأطفال دول بعد ما كبروا",
        "راجل واحد أنقذ جيل كامل، وفضل ساكت نص قرن",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.4, "I": 5.2, "Z": 5.8},
    "beats": {
        "A": {"scene": "crowd", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "n": 20, "seed": 5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.76, 780, 120, (120, 150, 200)]], "actor": DESK},
        "C": {"scene": "crowd", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "n": 18, "seed": 7, "jig": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "fear": 0.3, "rim": "COLD"}},
        "D": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 80, (255, 160, 70)]], "actor": dict(DESK, pose="reach", reach=0.4)},
        "E": {"scene": "interior", "audio": "build", "cam": (CX, 1100), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 80, (255, 160, 70)], [0.7, 1180, 60, (214, 176, 94)]], "actor": DESK},
        "F": {"scene": "ship_deck", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "tilt": 2, "ship_x": 0.5},
        "G": {"scene": "interior", "audio": "quiet", "cam": (CX, 1140), "win": 0.76, "floor": 1440,
              "glows": [[0.5, 1180, 70, (214, 176, 94)]],
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.52, "rim": "AMBER"}},
        "H": {"scene": "crowd", "audio": "warm", "cam": (CX, 1080), "sky": "DAWN", "n": 20, "seed": 3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "bignum", "audio": "peak", "cam": (CX, 1080), "num": "٦٦٩"},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست هرّبت ٢٥٠٠ طفل من قلب الحي المحاصر"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
