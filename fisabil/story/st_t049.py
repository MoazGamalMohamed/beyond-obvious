# -*- coding: utf-8 -*-
"""FS-T049 — أوسكار شيندلر: German industrialist who spent his fortune to save ~1200 people during WWII. Verified.
Library interior/crowd/ship_deck + bignum. `python st_t049.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

BOSS = {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T049", "title": "Oskar Schindler — 1200", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "G",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل صرف كل فلوسه عشان يشتري أرواح... وأنقذ حوالي ١٢٠٠ إنسان من الموت",
        "في الحرب العالمية، أوسكار كان صاحب مصنع، وبيحب الفلوس والحياة الحلوة",
        "شغّل عمال من المظلومين في مصنعه، في الأول عشان رخاص",
        "بس كل يوم كان بيشوف بعينه حجم الجريمة اللي بتحصل حواليه",
        "حاجة في جوّه اتغيّرت، وقرر ينقذ أكبر عدد يقدر عليه",
        "كتب ليستة بأسامي عماله، وقال إنهم ضروريين للمصنع",
        "دفع رشاوي بكل فلوسه عشان يطلّعهم من قوايم الموت",
        "لما خلصت فلوسه، كان أنقذ حوالي ١٢٠٠ راجل وست وطفل",
        "راجل كان بيحب الفلوس، بس صرفها كلها عشان ينقذ ناس، وقال: كان ممكن أنقذ أكتر",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.2, "Z": 5.8},
    "beats": {
        "A": {"scene": "crowd", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "n": 20, "seed": 9,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.76, 780, 120, (120, 150, 200)]], "actor": BOSS},
        "C": {"scene": "crowd", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "n": 20, "seed": 11, "jig": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "COLD"}},
        "D": {"scene": "crowd", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "n": 18, "seed": 12, "jig": 0.4,
              "shake": 10, "shake_at": 0.4, "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "fear": 0.3, "rim": "RED"}},
        "E": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 90, (255, 160, 70)]], "actor": dict(BOSS, pose="kneel")},
        "F": {"scene": "interior", "audio": "build", "cam": (CX, 1100), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 80, (255, 160, 70)], [0.7, 1180, 60, (214, 176, 94)]], "actor": BOSS},
        "G": {"scene": "interior", "audio": "quiet", "cam": (CX, 1140), "win": 0.76, "floor": 1440,
              "glows": [[0.5, 1180, 70, (214, 176, 94)]], "actor": dict(BOSS, pose="kneel")},
        "H": {"scene": "crowd", "audio": "warm", "cam": (CX, 1080), "sky": "DAWN", "n": 22, "seed": 3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "bignum", "audio": "peak", "cam": (CX, 1080), "num": "١٢٠٠"},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست وقعت من طيارة اتحطمت في الجو... وعاشت"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
