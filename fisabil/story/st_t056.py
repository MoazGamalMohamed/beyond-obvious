# -*- coding: utf-8 -*-
"""FS-T056 — بيتر شيلبرج: found alive after ~2 months in a snowed-in car in northern Sweden (2012). Verified.
Library snow + interior (car cabin) + stand_look. `python st_t056.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

CAB = {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}
SPEC = {
    "pre": "FS-T056", "title": "Peter Skyllberg — 2012", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل فضل شهرين محبوس في عربية مدفونة تحت التلج... وعاش على مية التلج بس",
        "٢٠١٢ — بيتر كان بيسوق في شمال السويد في عزّ الشتا",
        "عربيته اتعطلت في طريق مهجور، والتلج بدأ يغطيها",
        "التلج اتكوّم فوق العربية لحد ما بقت زي كهف متلج",
        "ماكانش معاه أكل تقريبا، والحرارة تحت الصفر بكتير",
        "لفّ نفسه في كل اللي لقاه، وعاش على مية التلج الدايب",
        "جسمه دخل في حالة زي البيات الشتوي، زي ما بتعمل حيوانات كتير",
        "بعد حوالي شهرين، ناس معدّيين لمحوا العربية وفتحوها",
        "لقيوه عايش بمعجزة، والتلج اللي حبسه هو كمان اللي حماه",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1080), "sky": "STORM",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "rim": "COLD"}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.3, 0.55], "y": 1330, "s": 0.48, "rim": "AMBER"}},
        "C": {"scene": "snow", "audio": "build", "cam": (CX, 1100), "sky": "STORM",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.44, "fear": 0.3, "rim": "COLD"}},
        "D": {"scene": "interior", "audio": "quiet", "cam": (CX, 1120), "win": 0.74, "floor": 1440,
              "glows": [[0.74, 760, 110, (150, 190, 230)]], "actor": CAB},
        "E": {"scene": "interior", "audio": "quiet", "cam": (CX, 1140), "win": 0.74, "floor": 1440,
              "glows": [[0.74, 760, 90, (150, 190, 230)]], "actor": CAB},
        "F": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.74, "floor": 1440,
              "glows": [[0.74, 760, 90, (150, 190, 230)]],
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}},
        "G": {"scene": "interior", "audio": "quiet", "cam": (CX, 1140), "win": 0.74, "floor": 1440,
              "glows": [[0.74, 760, 80, (150, 190, 230)]], "actor": CAB},
        "H": {"scene": "snow", "audio": "rise", "cam": (CX, 1060), "sky": "DAWN",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: قرش أبيض ضخم خد نص جسم غطّاس... وعاش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
