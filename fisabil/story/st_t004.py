# -*- coding: utf-8 -*-
"""FS-T004 — ماورو بروسبيري: lost 9 days in the Sahara during the 1994 Marathon des Sables, walked ~300 km
the wrong way into Algeria, drank his own urine and ate bats sheltering in a shrine, survived. Verified true.
Pure library scenes (desert/sandstorm/cave/stand). `python st_t004.py sheet /tmp/t004.png`.
"""
import story_engine as E
import story_scenes            # noqa: F401  (registers the scene library)
from story_engine import CX

GND = 1360
SPEC = {
    "pre": "FS-T004", "title": "Prosperi — 9 days lost in the Sahara",
    "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "I",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "تاه ٩ أيام في الصحرا الكبرى، ومشي ٣٠٠ كيلومتر في الاتجاه الغلط... وعاش",
        "١٩٩٤ — ماورو بيجري ماراثون في قلب الصحرا المغربية",
        "في نص السباق، عاصفة رملية غطت كل حاجة وضيّعته",
        "مشي ورا الشمس، وكل خطوة بتبعده عن الناس أكتر",
        "المية خلصت — شرب من بوله، وأكل خفافيش في معبد قديم",
        "من اليأس حاول ينهي حياته... بس جسمه كان ناشف من العطش، والدم ما نزلش",
        "فضل ماشي، لحد ما لمح خيمة بدو في نص اللا حاجة",
        "عدّى الحدود ووصل الجزاير — ٣٠٠ كيلومتر بعيد عن السباق",
        "خسر ١٦ كيلو... بس رجع يجري نفس السباق بعد كام سنة",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.4, "D": 4.2, "E": 4.6, "F": 4.6, "G": 4.4, "H": 4.2, "I": 4.6, "Z": 5.6},
    "beats": {
        "A": {"scene": "desert", "audio": "hook", "cam": (CX, 1080),
              "actor": {"pose": "walk", "walk_in": [0.32, 0.5], "y": GND - 30, "s": 0.56}},
        "B": {"scene": "desert", "audio": "calm", "cam": (CX, 1100), "sky": "DAWN",
              "actor": {"pose": "walk", "x": 0.5, "y": GND - 30, "s": 0.56, "cadence": 5.4}},
        "C": {"scene": "sandstorm", "audio": "strike", "cam": (CX, 1100), "shake": 10,
              "actor": {"pose": "stand", "x": 0.5, "y": GND - 30, "s": 0.6, "fear": 0.6}},
        "D": {"scene": "desert", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "walk", "walk_in": [0.6, 0.4], "y": GND - 30, "s": 0.56, "facing": -1}},
        "E": {"scene": "cave", "audio": "quiet", "cam": (CX, 1150), "lamp": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.72, "rim": "AMBER"}},
        "F": {"scene": "stand_look", "audio": "quiet", "cam": (CX, 1150), "sky": "VOID", "ground": 1440, "gcol": (8, 9, 14),
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.66, "rim": "AMBER", "rim_a": 0.4}},
        "G": {"scene": "desert", "audio": "rise", "cam": (CX, 1100), "sky": "DUSK", "sun": (0.5, 1120),
              "actor": {"pose": "walk", "walk_in": [0.3, 0.52], "y": GND - 30, "s": 0.56}},
        "H": {"scene": "desert", "audio": "rise", "cam": (CX, 1100),
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": GND - 30, "s": 0.56}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": GND,
              "actor": {"pose": "stand", "x": 0.5, "y": GND - 30, "s": 0.62, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ميّات الناس في مدينة واحدة رقصوا أيام لحد الموت"},
    },
}

if __name__ == "__main__":
    E.run(SPEC)
