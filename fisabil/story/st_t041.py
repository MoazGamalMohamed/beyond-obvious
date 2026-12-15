# -*- coding: utf-8 -*-
"""FS-T041 — عيلة ليكوف: a Russian Old Believer family that lived ~40 years in total isolation in the Siberian
taiga, found by geologists in 1978. Verified. Library jungle/snow + interior (hut) + stand_look (multi-actor).
`python st_t041.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

FAM = [{"pose": "stand", "x": 0.40, "s": 0.44, "rim": "AMBER"},
       {"pose": "stand", "x": 0.52, "s": 0.50, "rim": "AMBER"},
       {"pose": "stand", "x": 0.63, "s": 0.42, "rim": "AMBER"}]
SPEC = {
    "pre": "FS-T041", "title": "The Lykov family — found 1978", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "عيلة عاشت ٤٠ سنة في قلب غابة سيبيريا، من غير ما يشوفوا بني آدم تاني",
        "في الخمسينات، عيلة روسية هربت من الاضطهاد لقلب غابة سيبيريا المتجمدة",
        "راحوا لمكان محدش يقدر يوصله، على بعد مئات الكيلومترات من أي ناس",
        "عاشوا على الصيد والزرع، ولبسوا هدوم عملوها بإيدهم من لحاء الشجر",
        "اتولد عيال في الغابة ماكانوش يعرفوا إن في عالم تاني بره خالص",
        "١٩٧٨ — فريق جيولوجيين بالهليكوبتر لمح بيتهم الصغير من فوق",
        "لقوهم عايشين زي مئات السنين فاتت، ومش عارفين حاجة عن العالم الحديث",
        "العيلة نجت من البرد والجوع ٤٠ سنة بإمكانيات تكاد تكون صفر",
        "٤٠ سنة في عزلة تامة، وعاشوا بإيدهم بس في أقسى مكان",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.8},
    "beats": {
        "A": {"scene": "jungle", "audio": "hook", "cam": (CX, 1080), "pan": 0.02,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 1080), "sky": "STORM",
              "actor": {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1330, "s": 0.5, "rim": "COLD"}},
        "C": {"scene": "snow", "audio": "build", "cam": (CX, 1100), "sky": "STORM",
              "actor": {"pose": "walk", "walk_in": [0.6, 0.35], "y": 1330, "s": 0.46, "rim": "COLD"}},
        "D": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1080),
              "actor": {"pose": "kneel", "x": 0.5, "y": 1340, "s": 0.52, "rim": "AMBER"}},
        "E": {"scene": "interior", "audio": "warm", "cam": (CX, 1120), "win": 0.74, "floor": 1440,
              "glows": [[0.3, 1180, 120, (255, 160, 70)]],
              "actors": [{"pose": "curl", "x": 0.42, "y": 1360, "s": 0.4, "rim": "AMBER"},
                         {"pose": "stand", "x": 0.58, "y": 1340, "s": 0.44, "rim": "AMBER"}], "actor": None},
        "F": {"scene": "snow", "audio": "build", "cam": (CX, 1060), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "rim": "COLD"}},
        "G": {"scene": "jungle", "audio": "rise", "cam": (CX, 1080),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "H": {"scene": "stand_look", "audio": "warm", "cam": (CX, 1100), "sky": "DUSK", "ground": 1380,
              "actors": FAM, "actor": None},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actors": [dict(a, rim="GOLD") for a in FAM], "actor": None},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: جندي مجروح هرب ماشي مئات الكيلومترات على التلج"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
