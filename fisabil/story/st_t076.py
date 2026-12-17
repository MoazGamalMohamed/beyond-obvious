# -*- coding: utf-8 -*-
"""FS-T076 — خوان بوخول "جاربو": double agent whose fake spy network deceived Germany about D-Day. Verified.
Library warroom + interior + stand_look. `python st_t076.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

JP = {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T076", "title": "Juan Pujol 'Garbo'", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "جاسوس واحد خدع أقوى جيش بمعلومات كلها كدب... وغيّر مصير أكبر معركة",
        "في الحرب العالمية، خوان، راجل عادي، قرر يحارب بعقله مش بسلاحه",
        "أقنع العدو إنه جاسوس عندهم، وهو في الحقيقة ضدهم",
        "اخترع شبكة جواسيس مش موجودين، كلهم من خياله",
        "بعت للعدو تقارير مليانة تفاصيل كدب، معمولة بذكاء",
        "قبل أكبر إنزال في التاريخ، أقنعهم إن الهجوم هييجي من مكان تاني",
        "العدو صدّقه، وحرّك جيوشه للمكان الغلط",
        "خدعته أنقذت أرواح آلاف الجنود يوم الإنزال",
        "راجل واحد بالكلام بس، خدع جيش كامل وغيّر التاريخ",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.8},
    "beats": {
        "A": {"scene": "warroom", "audio": "hook", "cam": (CX, 1000), "alert": 0.6,
              "actor": {"pose": "stand", "x": 0.5, "y": 1380, "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 90, (255, 160, 70)]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "AMBER"}},
        "C": {"scene": "interior", "audio": "build", "cam": (CX, 1100), "win": 0.76, "floor": 1440,
              "glows": [[0.76, 780, 110, (120, 150, 200)]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "COLD"}},
        "D": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 90, (255, 160, 70)]], "actor": JP},
        "E": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 90, (255, 160, 70)], [0.7, 1180, 60, (214, 176, 94)]], "actor": JP},
        "F": {"scene": "warroom", "audio": "strike", "cam": (CX, 980), "alert": 0.9, "shake": 10, "shake_at": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1380, "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "warroom", "audio": "build", "cam": (CX, 1000), "alert": 0.4, "actor": None},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.56, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل سلّم عربيته بإرادته، ودخل أقسى صحرا لوحده"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
