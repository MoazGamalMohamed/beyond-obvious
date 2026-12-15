# -*- coding: utf-8 -*-
"""FS-T012 — إنقاذ كهف تام لوانغ: 12 boys + their coach trapped by floodwater in a Thai cave for 18 days (2018),
all rescued by divers; one diver died. Verified. Library cave + underwater. `python st_t012.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T012", "title": "Tham Luang cave rescue, 2018", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "I",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "١٢ ولد وكابتنهم اتحبسوا في كهف غرقان ١٨ يوم... والعالم كله حبس أنفاسه",
        "٢٠١٨ — فريق كورة صغير دخل يستكشف كهف طويل في تايلاند بعد التمرين",
        "مطر غزير نزل، والمية طلعت وقفلت طريق الرجوع وراهم",
        "اتدفعوا أعمق جوه الكهف، لحد ما وقفوا على صخرة فوق المية",
        "فضلوا في الضلمة من غير أكل ٩ أيام، بيشربوا من قطرات السقف",
        "غطاسين من كل الدنيا جم، لكن الطريق ضيّق ومليان مية عكرة",
        "بعد ٩ أيام، غطاس وصلهم، ولقاهم كلهم عايشين فوق الصخرة",
        "خدّروا كل ولد، وسحبوه تحت المية بين الصخور ساعات لحد ما طلعوه",
        "١٢ ولد وكابتنهم، كلهم اتنقذوا، بس غطاس بطل مات وهو بينقذهم",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.0, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.2, "I": 4.4, "Z": 5.6},
    "beats": {
        "A": {"scene": "cave", "audio": "hook", "cam": (CX, 1100), "lamp": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "cave", "audio": "calm", "cam": (CX, 1080), "lamp": 0.6,
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1320, "s": 0.5}},
        "C": {"scene": "cave", "audio": "strike", "cam": (CX, 1080), "lamp": 0.45, "shake": 10,
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.5, "fear": 0.7}},
        "D": {"scene": "cave", "audio": "build", "cam": (CX, 1100), "lamp": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.5, "fear": 0.4}},
        "E": {"scene": "cave", "audio": "quiet", "cam": (CX, 1120), "lamp": 0.4,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.5}},
        "F": {"scene": "underwater", "audio": "build", "cam": (CX, 1000), "torches": [[0.4, 0.7], [0.65, 0.5]],
              "actor": {"pose": "reach", "x": 0.5, "y": 1100, "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "cave", "audio": "rise", "cam": (CX, 1080), "lamp": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.5, "rim": "GOLD"}},
        "H": {"scene": "underwater", "audio": "build", "cam": (CX, 1000), "torches": [[0.5, 0.8]],
              "actor": {"pose": "fall", "x": 0.5, "y": 1050, "s": 0.5, "rim": "COLD", "rot": 20}},
        "I": {"scene": "cave", "audio": "peak", "cam": (CX, 1080), "lamp": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.56, "arms_up": 0.5, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: مضيفة طيران وقعت من فوق ١٠ كيلومتر... وعاشت"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
