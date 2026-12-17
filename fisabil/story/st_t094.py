# -*- coding: utf-8 -*-
"""FS-T094 — سيسيليا سيشان: the sole survivor (age 4) of Northwest Flight 255, which crashed on takeoff (1987);
154 of the 155 aboard died. Verified. Library plane_air + rubble + hospital + count + stand_look.
`python st_t094.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T094", "title": "Cecelia Cichan — 1987", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيارة ركاب كبيرة اتحطمت وهي بتطلع... والوحيدة اللي عاشت كانت طفلة عندها ٤ سنين",
        "١٩٨٧ — طيارة مليانة ركاب حاولت تقوم من المطار",
        "حصل غلط وهي بتطلع، والطيارة ماقدرتش تعلى كفاية",
        "خبطت في الأرض وولّعت في لحظات مرعبة",
        "الركاب كلهم ماتوا في الكارثة... إلا طفلة صغيرة",
        "فرق الإنقاذ لقيوا سيسيليا، عندها ٤ سنين، لسه عايشة بين الحطام",
        "غالبا حضن أمها حماها من النار والصدمة في اللحظة الأخيرة",
        "كبرت، وعاشت حياة عادية، وفضلت شاهدة على معجزة",
        "من طيارة كاملة، عاشت طفلة واحدة بس عندها ٤ سنين",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.2, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 1000), "sky": "STORM", "broken": 0.5, "bank": 0.4,
              "shake": 16, "shake_at": 0.35, "flash": [0.2], "actor": None},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 980), "sky": "DUSK", "bank": 0.1, "actor": None},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1000), "sky": "STORM", "broken": 1.0, "ps": 0.9,
              "shake": 24, "shake_at": 0.3, "flash": [0.1], "actor": None},
        "D": {"scene": "rubble", "audio": "strike", "cam": (CX, 1120), "beam": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1320, "s": 0.4, "fear": 0.5, "rim": "RED"}},
        "E": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1120), "beam": 0.2,
              "actor": {"pose": "curl", "x": 0.5, "y": 1320, "s": 0.4, "rim": "COLD"}},
        "F": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1120), "beam": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1320, "s": 0.4, "rim": "AMBER"}},
        "G": {"scene": "hospital", "audio": "rise", "cam": (CX, 1060),
              "actor": {"pose": "stand", "x": 0.5, "y": 1310, "s": 0.44, "rim": "AMBER"}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "GOLD"}},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 980), "total": 155, "survived": 1, "sky": "DAWN",
              "lit": (214, 176, 94), "glow": (255, 210, 150)},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: شاب بشال أحمر أنقذ ناس كتير في أسوأ يوم... قبل ما يروح"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
