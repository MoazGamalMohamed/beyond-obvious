# -*- coding: utf-8 -*-
"""FS-T022 — معجزة نهر الهدسون (US Airways 1549, 2009): both engines lost to a bird strike over New York; Capt.
Sullenberger ditched on the Hudson and all 155 aboard survived. Verified. Library plane_air + water_plane + count(155,155).
`python st_t022.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX, GOLD

SPEC = {
    "pre": "FS-T022", "title": "Miracle on the Hudson, 2009", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيارة فيها ١٥٥ راكب فقدت موتورينها فوق مدينة نيويورك... فنزلت على النهر، ومحدش مات",
        "٢٠٠٩ — طيارة ركاب قامت من مطار نيويورك في يوم عادي",
        "بعد دقيقة ونص، سرب طيور ضرب الطيارة، والموتورين الاتنين وقفوا فجأة",
        "الكابتن سَلي لقى نفسه بطيارة من غير قوة، فوق مدينة مليانة ناس",
        "المطار بعيد، والبيوت تحته، والوقت لحظات معدودة",
        "أخد قرار جريء: ينزّل الطيارة على نهر الهدسون",
        "مسّك الطيارة بثبات، ونزّلها على المية زي ما تكون بتهبط على مدرج",
        "الطيارة طافت فوق المية، والركاب طلعوا على جناحيها يستنوا النجدة",
        "١٥٥ راكب وطاقم، كلهم عاشوا، وسمّوها معجزة نهر الهدسون",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.0, "E": 4.0, "F": 4.2, "G": 4.2, "H": 4.4, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 820), "sky": "DUSK", "clouds": True, "px": 0.5, "py": 560,
              "ccol": (30, 34, 54)},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 820), "sky": "DUSK", "clouds": True, "px": 0.44, "py": 680},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 820), "sky": "STORM", "clouds": True, "px": 0.5, "py": 700,
              "shake": 16, "shake_at": 0.4, "flash": [0.1]},
        "D": {"scene": "plane_air", "audio": "build", "cam": (CX, 860), "sky": "DUSK", "clouds": True, "px": 0.5, "py": 820, "bank": -14},
        "E": {"scene": "plane_air", "audio": "build", "cam": (CX, 900), "sky": "DUSK", "clouds": True, "px": 0.5, "py": 940, "bank": -10},
        "F": {"scene": "water_plane", "audio": "strike", "cam": (CX, 1160), "sky": "DUSK", "plane_x": 0.5,
              "shake": 10, "shake_at": 0.3},
        "G": {"scene": "water_plane", "audio": "build", "cam": (CX, 1180), "sky": "DUSK", "plane_x": 0.5,
              "on_wing": [-0.2, 0.1, 0.4]},
        "H": {"scene": "water_plane", "audio": "rise", "cam": (CX, 1180), "sky": "DAWN", "plane_x": 0.5, "glow": (255, 215, 160),
              "on_wing": [-0.3, -0.05, 0.2, 0.45]},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 1000), "total": 155, "survived": 155, "name": "١٥٥ عاشوا", "lit": GOLD},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: شاب تاه في غابة الأمازون ٣ أسابيع لوحده"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
