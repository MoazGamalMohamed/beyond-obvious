# -*- coding: utf-8 -*-
"""FS-T020 — هيو غلاس (1823): a frontier trapper mauled by a grizzly and left for dead, who crawled and walked
hundreds of km back to a fort. Verified. Library beast(bear) + walk_land + stand_look. `python st_t020.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T020", "title": "Hugh Glass — 1823", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل هاجمه دب ومزّقه، وأصحابه سابوه يموت... فزحف ميّات الكيلومترات لوحده وعاش",
        "١٨٢٣ — هيو غلاس كان صياد فرو في برية أمريكا",
        "وهو بيمشي، دبة ضخمة هاجمته فجأة عشان تحمي صغارها",
        "مزّقت ضهره ورجله، وسابته مليان جروح، على وشك الموت",
        "اتنين من جماعته فضلوا معاه، بس خافوا وسابوه، وأخدوا سلاحه وعدّته",
        "هيو صحي لقى نفسه لوحده، مكسور، في برية مليانة ذئاب",
        "بدل ما يستسلم، ظبّط رجله المكسورة، وبدأ يزحف على بطنه",
        "عاش على التوت والجيف، وزحف ومشي ميّات الكيلومترات لحد ما وصل حصن بعيد",
        "نجا من هجوم دب كان المفروض يموّته في دقايق، وقطع برية كاملة زحف",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.4, "H": 4.4, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "beast", "audio": "hook", "cam": (CX, 1120), "kind": "bear", "sky": "DUSK", "ground": 1390, "bx": 0.66,
              "rear": 0.5, "actor": {"pose": "curl", "x": 0.4, "y": 1370, "s": 0.54, "rim": "RED"}},
        "B": {"scene": "walk_land", "audio": "calm", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390,
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1360, "s": 0.56}},
        "C": {"scene": "beast", "audio": "strike", "cam": (CX, 1100), "kind": "bear", "sky": "STORM", "ground": 1390,
              "to": 0.62, "from": 1.05, "span": 0.5, "shake": 22, "shake_at": 0.5, "flash": [0.12],
              "actor": {"pose": "stand", "x": 0.42, "y": 1360, "s": 0.56, "fear": 0.9}},
        "D": {"scene": "beast", "audio": "strike", "cam": (CX, 1080), "kind": "bear", "sky": "STORM", "ground": 1390,
              "bx": 0.58, "rear": 1.0, "shake": 14, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.44, "y": 1372, "s": 0.54, "rim": "RED"}},
        "E": {"scene": "walk_land", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390,
              "actor": {"pose": "curl", "x": 0.5, "y": 1372, "s": 0.54, "rim": "RED"}},
        "F": {"scene": "walk_land", "audio": "quiet", "cam": (CX, 1140), "sky": "STORM", "ground": 1390,
              "actor": {"pose": "curl", "x": 0.5, "y": 1372, "s": 0.54, "rim": "RED"}},
        "G": {"scene": "walk_land", "audio": "build", "cam": (CX, 1160), "sky": "DUSK", "ground": 1400, "gcol": (24, 20, 26),
              "actor": {"pose": "curl", "x": 0.4, "y": 1382, "s": 0.56, "rim": "RED"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390,
              "actor": {"pose": "walk", "walk_in": [0.3, 0.56], "y": 1360, "s": 0.54}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: بطل أولمبي طيارته وقعت في المحيط، وفضل ٤٧ يوم على طوف، والقروش حواليه"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
