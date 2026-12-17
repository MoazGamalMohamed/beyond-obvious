# -*- coding: utf-8 -*-
"""FS-T081 — جيميني ٨: the docked craft began a violent spin (1966); Armstrong stopped it in seconds. Verified.
Library space (craft spin via `broken`) + stand_look. `python st_t081.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

CRAFT = (0.5, 0.40, 0.55)
SPEC = {
    "pre": "FS-T081", "title": "Gemini 8 spin — 1966", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "مركبة فضا بدأت تلفّ حوالين نفسها بسرعة مجنونة... والطيّار أنقذ نفسه في لحظات",
        "١٩٦٦ — اتنين رواد فضا قدروا لأول مرة يوصّلوا مركبتين ببعض في الفضا",
        "فجأة، المركبة بدأت تلفّ حوالين نفسها من غير سبب واضح",
        "اللف زاد وزاد، لحد ما الاتنين قرّبوا يغمى عليهم",
        "الدم بدأ يتجمّع في دماغهم، ونظرهم بدأ يضيق، والموت قرّب",
        "الطيّار شكّ إن موتور صغير في مركبته علق وهو شغّال",
        "أخد قرار سريع: فصل المركبتين، وقفل كل الموتورات",
        "شغّل نظام طوارئ، ووقّف اللف في آخر لحظة",
        "هادية أعصاب في لحظات أنقذت أول أزمة خطيرة في الفضا",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "space", "audio": "hook", "cam": (CX, 980), "craft": CRAFT, "broken": 0.9,
              "earth": (0.5, 1.28, 1.15), "shake": 12, "shake_at": 0.35, "actor": None},
        "B": {"scene": "space", "audio": "calm", "cam": (CX, 980), "craft": CRAFT, "broken": 0.0,
              "earth": (0.5, 1.3, 1.1), "actor": None},
        "C": {"scene": "space", "audio": "strike", "cam": (CX, 980), "craft": CRAFT, "broken": 0.6,
              "earth": (0.5, 1.28, 1.1), "shake": 10, "shake_at": 0.3, "flash": [0.1], "actor": None},
        "D": {"scene": "space", "audio": "build", "cam": (CX, 980), "craft": CRAFT, "broken": 1.0,
              "earth": (0.5, 1.28, 1.1), "shake": 18, "shake_at": 0.0, "actor": None},
        "E": {"scene": "space", "audio": "quiet", "cam": (CX, 980), "craft": CRAFT, "broken": 1.0,
              "earth": (0.5, 1.28, 1.1), "shake": 20, "shake_at": 0.0, "actor": None},
        "F": {"scene": "space", "audio": "build", "cam": (CX, 980), "craft": CRAFT, "broken": 0.7,
              "earth": (0.5, 1.28, 1.1), "shake": 12, "shake_at": 0.0, "actor": None},
        "G": {"scene": "space", "audio": "rise", "cam": (CX, 980), "craft": CRAFT, "broken": 0.3,
              "earth": (0.5, 1.28, 1.1), "actor": None},
        "H": {"scene": "space", "audio": "rise", "cam": (CX, 980), "craft": CRAFT, "broken": 0.0,
              "earth": (0.5, 1.26, 1.2), "glow": (120, 180, 255), "actor": None},
        "I": {"scene": "space", "audio": "peak", "cam": (CX, 980), "craft": CRAFT, "broken": 0.0,
              "earth": (0.5, 1.22, 1.35), "glow": (140, 190, 255), "actor": None},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست كانت اللي عاشت الوحيدة من تحطم طيارة، ونزلت الجبل بنفسها"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
