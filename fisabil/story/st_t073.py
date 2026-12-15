# -*- coding: utf-8 -*-
"""FS-T073 — لودجير سيلباري: among the only survivors of the 1902 Mont Pelée eruption, shielded in a thick stone
jail cell. Verified. Library volcano + interior (cell) + stand_look. `python st_t073.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

CELL = {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "rim": "RED"}
SPEC = {
    "pre": "FS-T073", "title": "Ludger Sylbaris — 1902", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "بركان محا مدينة كاملة في دقايق... والناجي الوحيد تقريبا كان محبوس في زنزانة",
        "١٩٠٢ — في جزيرة صغيرة، بركان جبل بيليه بدأ يهدّد المدينة",
        "الناس طمنوا نفسهم وفضلوا، وفجأة البركان انفجر بعنف رهيب",
        "سحابة نار وغاز بحرارة رهيبة اكتسحت المدينة في لحظات",
        "آلاف ماتوا في دقايق، والمدينة بقت رماد",
        "لودجير كان سجين محبوس في زنزانة حجرية سميكة تحت الأرض",
        "حيطان الزنزانة الصلبة حمته من موجة النار القاتلة",
        "فضل محروق ومتألم أيام، لحد ما سمعوا صوته وطلّعوه",
        "أسوأ مكان في المدينة، الزنزانة، بقى سبب نجاته الوحيد",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "volcano", "audio": "hook", "cam": (CX, 760), "erupt": 1.0, "shake": 18, "shake_at": 0.4,
              "flash": [0.2]},
        "B": {"scene": "volcano", "audio": "calm", "cam": (CX, 820), "erupt": 0.2,
              "actor": {"pose": "stand", "x": 0.3, "y": 1360, "s": 0.44, "rim": "AMBER"}},
        "C": {"scene": "volcano", "audio": "strike", "cam": (CX, 740), "erupt": 1.0, "shake": 24, "shake_at": 0.3,
              "flash": [0.1]},
        "D": {"scene": "volcano", "audio": "strike", "cam": (CX, 900), "erupt": 0.9, "shake": 16, "shake_at": 0.25},
        "E": {"scene": "volcano", "audio": "fall", "cam": (CX, 1000), "erupt": 0.5},
        "F": {"scene": "interior", "audio": "quiet", "cam": (CX, 1120), "win": 0.5, "floor": 1440,
              "glows": [[0.5, 900, 110, (235, 90, 50)]], "actor": CELL},
        "G": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.5, "floor": 1440,
              "glows": [[0.5, 900, 90, (235, 110, 60)]],
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}},
        "H": {"scene": "interior", "audio": "rise", "cam": (CX, 1120), "win": 0.5, "floor": 1440,
              "glows": [[0.5, 900, 80, (255, 160, 70)]],
              "actor": {"pose": "reach", "x": 0.5, "y": 1360, "s": 0.54, "reach": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "flash",
              "tease": "بكرة: راجل تاه ٤٣ يوم في أعلى جبال العالم... وعاش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
