# -*- coding: utf-8 -*-
"""FS-T098 — ميب جيس: hid Anne Frank's family for two years and saved Anne's diary after their arrest (WWII).
Verified. Library interior + stand_look. `python st_t098.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T098", "title": "Miep Gies", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ست خبّت عيلة كاملة في أوضة سرية سنين... وأنقذت أشهر مذكرات في التاريخ",
        "في الحرب العالمية، ميب، ست بسيطة، اشتغلت عند عيلة مهدّدة بالموت",
        "العيلة قررت تختفي في أوض سرية ورا دولاب كتب في مبنى",
        "ميب خاطرت بحياتها كل يوم، وجابتلهم أكل وأخبار في السر",
        "سنتين كاملين، فضلت تدخل وتطلع من غير ما حد يشكّ",
        "في الآخر، حد بلّغ عنهم، والعدو قبض على العيلة كلها",
        "بعد ما أخدوهم، ميب دخلت الأوضة، ولقت مذكرات بنت صغيرة",
        "خبّت المذكرات، وسلّمتها بعد الحرب للأب، الوحيد اللي عاش منهم",
        "ست أنقذت صوت طفلة، فبقى أشهر كتاب قراه العالم كله",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "interior", "audio": "hook", "cam": (CX, 1060), "win": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.45,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "interior", "audio": "build", "cam": (CX, 1080), "win": 0.2,
              "actors": [{"pose": "stand", "x": 0.4, "y": 1330, "s": 0.44, "rim": "COLD"},
                         {"pose": "curl", "x": 0.62, "y": 1340, "s": 0.42, "rim": "COLD"}], "actor": None},
        "D": {"scene": "interior", "audio": "build", "cam": (CX, 1080), "win": 0.3,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.5, "reach": 0.6, "rim": "AMBER"}},
        "E": {"scene": "interior", "audio": "quiet", "cam": (CX, 1100), "win": 0.25,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "F": {"scene": "interior", "audio": "strike", "cam": (CX, 1080), "win": 0.15, "shake": 8, "shake_at": 0.3,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1330, "s": 0.5, "head": 0.4, "fear": 0.5, "rim": "COLD"}},
        "G": {"scene": "interior", "audio": "quiet", "cam": (CX, 1100), "win": 0.2,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1330, "s": 0.5, "head": 0.3, "rim": "AMBER"}},
        "H": {"scene": "interior", "audio": "rise", "cam": (CX, 1060), "win": 0.5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.5, "reach": 0.5, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل سلّم حبل النجاة لغيره في نهر متجمد... وضحّى بنفسه"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
