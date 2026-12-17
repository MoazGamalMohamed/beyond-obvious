# -*- coding: utf-8 -*-
"""FS-T052 — إريك وايهنماير: blind climber who summited Everest in 2001. Verified. Library snow + crevasse +
stand_look. `python st_t052.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

CLIMB = {"pose": "walk", "walk_in": [0.3, 0.55], "y": 1330, "s": 0.5, "rim": "COLD"}
SPEC = {
    "pre": "FS-T052", "title": "Erik Weihenmayer — 2001", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل أعمى خالص اتسلّق قمة إيفرست، أعلى جبل في العالم... بإحساسه بس",
        "إريك راح نظره وهو صغير، بس حلمه كان أكبر من إعاقته",
        "قرر يعمل حاجة الناس قالت مستحيلة: يطلع إيفرست",
        "اتدرّب سنين، واتعلم يتسلّق بالصوت واللمس بس",
        "زمايله كانوا بيدقّوا جرس صغير قدامه عشان يمشي وراه",
        "حسّ بكل صخرة وكل خطوة، في برد وتلج وخطر موت",
        "عدّى شقوق تلج عميقة، وهو مش شايف تحته حاجة",
        "في الآخر، وقف على قمة العالم، وهو مش شايف... بس حاسس بكل حاجة",
        "أعمى وصل لحتة ناس كتير بعينيهم بتحلم بيها",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1060), "sky": "STORM", "actor": CLIMB},
        "B": {"scene": "stand_look", "audio": "calm", "cam": (CX, 1120), "sky": "DUSK", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.56, "rim": "AMBER"}},
        "C": {"scene": "snow", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "actor": CLIMB},
        "D": {"scene": "snow", "audio": "build", "cam": (CX, 1060), "sky": "STORM", "actor": dict(CLIMB, walk_in=[0.6, 0.35])},
        "E": {"scene": "snow", "audio": "build", "cam": (CX, 1080), "sky": "STORM", "actor": CLIMB},
        "F": {"scene": "crevasse", "audio": "strike", "cam": (CX, 1120), "shake": 10, "shake_at": 0.3,
              "actor": {"pose": "reach", "x": 0.5, "y": 1240, "s": 0.54, "reach": 0.4, "fear": 0.4, "rim": "COLD"}},
        "G": {"scene": "snow", "audio": "rise", "cam": (CX, 1040), "sky": "DAWN",
              "actor": {"pose": "walk", "walk_in": [0.35, 0.55], "y": 1330, "s": 0.5, "rim": "GOLD"}},
        "H": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "arms_up": 0.6, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "warm", "cam": (CX, 1100), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "arms_up": 0.4, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست مسكها تمساح وعملها لفّة الموت ٣ مرات... وعاشت"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
