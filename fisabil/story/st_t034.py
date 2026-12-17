# -*- coding: utf-8 -*-
"""FS-T034 — فينياس جيدج: survived a tamping iron blasted through his skull (1848); the case shaped modern
neuroscience. Verified. Library rubble(blast) + walk_land + hospital + interior. `python st_t034.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T034", "title": "Phineas Gage — 1848", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل اخترق خازوق حديد دماغه من خدّه لحد فوق راسه... وفضل صاحي بيتكلم",
        "١٨٤٨ — فينياس كان عامل سكة حديد بيفجّر الصخر بالبارود",
        "البارود انفجر بالغلط، ودفع خازوق حديد طوله متر في وشّه",
        "الخازوق دخل من تحت عينه، واخترق مخه، وطلع من فوق راسه",
        "المفروض يموت في لحظة... بس فينياس فضل صاحي وبيتكلم",
        "راح للدكتور بنفسه، وقال له: دي شغلانة ليك يا دكتور",
        "عاش سنين بعدها، بس شخصيته اتغيّرت تماما",
        "حالته علّمت العلم إن أجزاء المخ بتتحكم في طبعنا وقرارتنا",
        "خازوق كان المفروض يقتله في لحظة، فتح باب كامل في علم المخ",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.4, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "walk_land", "audio": "hook", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.56, "rim": "AMBER"}},
        "B": {"scene": "rubble", "audio": "calm", "cam": (CX, 1120), "beam": 0.4,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}},
        "C": {"scene": "rubble", "audio": "strike", "cam": (CX, 1080), "beam": 0.5, "shake": 22, "shake_at": 0.45, "flash": [0.1],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "fear": 0.7, "rim": "RED"}},
        "D": {"scene": "rubble", "audio": "strike", "cam": (CX, 1100), "beam": 0.45, "shake": 8, "shake_at": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "RED"}},
        "E": {"scene": "walk_land", "audio": "build", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.56, "rim": "AMBER"}},
        "F": {"scene": "interior", "audio": "quiet", "cam": (CX, 1120), "win": 0.74, "floor": 1440, "glows": [[0.3, 1140, 80]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1410, "s": 0.54, "rim": "COLD"}},
        "G": {"scene": "walk_land", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390,
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1360, "s": 0.54}},
        "H": {"scene": "interior", "audio": "build", "cam": (CX, 1100), "win": 0.74, "floor": 1440,
              "glows": [[0.3, 1140, 80], [0.62, 1140, 80]], "actor": {"pose": "stand", "x": 0.5, "y": 1410, "s": 0.54, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل تاه ٧٠ يوم في صحرا أستراليا... وعاش على الحشرات"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
