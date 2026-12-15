# -*- coding: utf-8 -*-
"""FS-T036 — فيتولد بيليتسكي: volunteered to be imprisoned in Auschwitz to gather intelligence, built a resistance
network, smuggled out the first reports, then escaped (1940-43). Verified. Tasteful silhouettes — no graphic detail.
Library rubble + crowd + walk_land + stand_look. `python st_t036.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T036", "title": "Witold Pilecki", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل دخل معسكر الموت بإرادته عشان يكشف جرايمه للعالم... وبعدين هرب",
        "في الحرب العالمية، فيتولد، ضابط بولندي، سمع عن معسكر رهيب بيختفي فيه الناس",
        "قرر قرار مجنون: يخلّي العدو يقبض عليه عشان يدخل جوّه",
        "دخل المعسكر كأسير، وعاش في قلب الموت والجوع سنين",
        "من جوّه، بنى شبكة سرية، وبدأ يبعت تقارير للخارج عن اللي بيحصل",
        "تقاريره كانت أول دليل مكتوب على حجم الجريمة",
        "بعد سنين، قرر يهرب، واستنى اللحظة المناسبة",
        "هرب من المعسكر بالليل، ونجح يوصل بتقاريره للمقاومة",
        "راجل اختار جحيم الأرض بإرادته، عشان الحقيقة توصل",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "rubble", "audio": "hook", "cam": (CX, 1120), "beam": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD", "fear": 0.3}},
        "B": {"scene": "walk_land", "audio": "calm", "cam": (CX, 1120), "sky": "STORM", "ground": 1390,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.56, "rim": "COLD"}},
        "C": {"scene": "rubble", "audio": "strike", "cam": (CX, 1100), "beam": 0.4, "shake": 10, "shake_at": 0.35,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD", "fear": 0.4}},
        "D": {"scene": "crowd", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "n": 12, "seed": 7,
              "actor": {"pose": "stand", "x": 0.74, "y": 1360, "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "rubble", "audio": "build", "cam": (CX, 1120), "beam": 0.45,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.54, "rim": "AMBER"}},
        "F": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1120), "beam": 0.4,
              "actor": {"pose": "reach", "x": 0.5, "y": 1360, "s": 0.54, "reach": 0.5, "rim": "AMBER"}},
        "G": {"scene": "rubble", "audio": "build", "cam": (CX, 1100), "beam": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390,
              "actor": {"pose": "walk", "walk_in": [0.5, 0.3], "y": 1360, "s": 0.54, "rim": "COLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ضابط على غواصة رفض يطلق صاروخ نووي... ومنع حرب"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
