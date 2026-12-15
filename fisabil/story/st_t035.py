# -*- coding: utf-8 -*-
"""FS-T035 — ريكي ميجي: survived ~10 weeks stranded in the Australian outback (2006), living on frogs and leeches
by a dam until a farmer found him. Verified. Library desert + sandstorm + cave + stand_look. `python st_t035.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T035", "title": "Ricky Megee — outback, 2006", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل تاه ٧٠ يوم في صحرا أستراليا، وعاش على الضفادع والعلق... ولقوه حي",
        "٢٠٠٦ — ريكي كان بيسوق لوحده في صحرا أستراليا الواسعة",
        "وقف في مكان مهجور... وبعدها صحي لقى نفسه مرمي في الصحرا، وعربيته اختفت",
        "معاهوش مية ولا أكل، والشمس بتحرق، ومحدش حواليه لمسافات",
        "مشي أيام بيدوّر على مية، لحد ما لقى بركة صغيرة",
        "عمل كوخ جنب البركة، وعاش على ضفادع وعلق وسحالي",
        "جسمه ضعف ونحف نص وزنه، بس فضل متمسك بالحياة",
        "بعد حوالي ٧٠ يوم، مزارع عدّى بعربيته ولقاه زي الهيكل",
        "٧٠ يوم في أقسى صحرا، وعاش على أصغر الكائنات",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.4, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "desert", "audio": "hook", "cam": (CX, 1120), "sky": "FALL",
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1360, "s": 0.54, "rim": "AMBER"}},
        "B": {"scene": "desert", "audio": "calm", "cam": (CX, 1120), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1360, "s": 0.54}},
        "C": {"scene": "sandstorm", "audio": "strike", "cam": (CX, 1100), "shake": 12, "shake_at": 0.4,
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.54, "fear": 0.5}},
        "D": {"scene": "desert", "audio": "quiet", "cam": (CX, 1120), "sky": "FALL",
              "actor": {"pose": "walk", "walk_in": [0.38, 0.58], "y": 1360, "s": 0.52}},
        "E": {"scene": "desert", "audio": "build", "cam": (CX, 1120), "sky": "DUSK",
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.56, "rim": "AMBER"}},
        "F": {"scene": "cave", "audio": "quiet", "cam": (CX, 1120), "lamp": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.58}},
        "G": {"scene": "desert", "audio": "quiet", "cam": (CX, 1140), "sky": "FALL",
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.52, "rim": "AMBER"}},
        "H": {"scene": "desert", "audio": "rise", "cam": (CX, 1120), "sky": "DAWN",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل دخل معسكر الموت بإرادته عشان يكشف الحقيقة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
