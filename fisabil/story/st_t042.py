# -*- coding: utf-8 -*-
"""FS-T042 — يان بالسرود: Norwegian resistance fighter, sole survivor of a betrayed 1943 mission, escaped on foot
across the Arctic to Sweden. Verified. Library snow + crevasse + walk_land + stand_look. `python st_t042.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T042", "title": "Jan Baalsrud — 1943", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "جندي مجروح هرب ماشي ميّات الكيلومترات على التلج... وطلع منها عايش لوحده",
        "١٩٤٣ — يان، راجل من المقاومة في النرويج، نزل في مهمة سرية في بلده اللي كانت محتلة",
        "العدو كشف المهمة، وكل صحابه اتقتلوا، وهو الوحيد اللي هرب",
        "هرب بصباع مقطوع، في بحر متلج، والعدو وراه",
        "عدّى جبال تلج، ونزل جوه مية متلجة، وجسمه بدأ يتجمد",
        "صوابع رجله ماتت من البرد، فقطعها بنفسه قبل ما تبوّظ رجله كلها",
        "أهل القرى الصغيرة خبّوه، ونقلوه من إيد لإيد في السر",
        "بعد أسابيع من العذاب، عدّى الحدود للسويد وهو عايش بمعجزة",
        "جندي مجروح هزم أقسى شتا، والعدو، والموت نفسه",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1080), "sky": "STORM",
              "actor": {"pose": "walk", "walk_in": [0.65, 0.4], "y": 1330, "s": 0.5, "rim": "COLD"}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "snow", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "shake": 16, "shake_at": 0.4,
              "flash": [0.12], "actor": {"pose": "fall", "x": 0.5, "y": 1320, "s": 0.5, "rot": 0.5, "rim": "COLD"}},
        "D": {"scene": "snow", "audio": "build", "cam": (CX, 1100), "sky": "STORM",
              "actor": {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1330, "s": 0.46, "fear": 0.4, "rim": "COLD"}},
        "E": {"scene": "crevasse", "audio": "strike", "cam": (CX, 1120), "shake": 10, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1240, "s": 0.56, "fear": 0.6, "rim": "COLD"}},
        "F": {"scene": "crevasse", "audio": "quiet", "cam": (CX, 1140),
              "actor": {"pose": "curl", "x": 0.5, "y": 1250, "s": 0.56, "rim": "COLD"}},
        "G": {"scene": "interior", "audio": "warm", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 110, (255, 160, 70)]],
              "actors": [{"pose": "curl", "x": 0.44, "y": 1360, "s": 0.44, "rim": "AMBER"},
                         {"pose": "stand", "x": 0.6, "y": 1340, "s": 0.44, "rim": "AMBER"}], "actor": None},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "ground": 1380, "rays": True,
              "actor": {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1350, "s": 0.5, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "arms_up": 0.3, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل وقف قدام فرقة إعدام... وعاش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
