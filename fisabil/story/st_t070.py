# -*- coding: utf-8 -*-
"""FS-T070 — جورجو بيرلاسكا: Italian who posed as a Spanish consul in 1944 Budapest and saved thousands. Verified.
Library interior/crowd + bignum. `python st_t070.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

GP = {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T070", "title": "Giorgio Perlasca — thousands", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل عمل نفسه قنصل بلد تانية... وبالكدبة دي أنقذ آلاف من الموت",
        "في آخر الحرب العالمية، راجل إيطالي، كان محبوس بعيد عن بلده",
        "هرب، ولقى نفسه في مدينة مليانة ناس مطاردين بيتقتلوا",
        "بذكاء، قال إنه قنصل بلد محايدة ليها حماية",
        "بدأ يطلّع ورق حماية مزوّر للناس اللي بيطاردوهم",
        "فتح بيوت أمان تحت علم بلد تانية، ودخّل فيها آلاف",
        "كل يوم كان بيقف قدام الضباط بثقة، وهو مش قنصل أصلا",
        "بالجرأة وكدبة شريفة، أنقذ آلاف من موت أكيد",
        "راجل عادي لبس دور قنصل... وطلّع آلاف من النار",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.2, "Z": 5.6},
    "beats": {
        "A": {"scene": "crowd", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "n": 20, "seed": 9,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.76, 780, 110, (120, 150, 200)]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD"}},
        "C": {"scene": "crowd", "audio": "build", "cam": (CX, 1060), "sky": "STORM", "n": 18, "seed": 11, "jig": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "fear": 0.3, "rim": "COLD"}},
        "D": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 80, (255, 160, 70)]], "actor": dict(GP, reach=0.3)},
        "E": {"scene": "interior", "audio": "build", "cam": (CX, 1100), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 80, (255, 160, 70)], [0.7, 1180, 60, (214, 176, 94)]], "actor": GP},
        "F": {"scene": "crowd", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "n": 20, "seed": 4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "arms_up": 0.3, "rim": "AMBER"}},
        "G": {"scene": "interior", "audio": "strike", "cam": (CX, 1100), "win": 0.76, "floor": 1440,
              "glows": [[0.5, 1180, 70, (235, 70, 64)]], "shake": 6, "shake_at": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}},
        "H": {"scene": "crowd", "audio": "warm", "cam": (CX, 1080), "sky": "DAWN", "n": 22, "seed": 2,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "bignum", "audio": "peak", "cam": (CX, 1080), "num": "آلاف"},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: بنت طلعت عايشة من تحطم طيارة، ومشيت أيام لحد ما لقت حد ينقذها"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
