# -*- coding: utf-8 -*-
"""FS-T008 — عمال منجم تشيلي: 33 miners trapped 700 m down for 69 days (2010), all rescued. Verified.
Library cave + count(33 all alive). `python st_t008.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX, CY, GOLD

SPEC = {
    "pre": "FS-T008", "title": "The 33 Chilean miners, 2010", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "P",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "P", "Z"],
    "caps": [
        "٣٣ عامل اتدفنوا حيّين تحت الأرض ٦٩ يوم... وطلعوا كلهم عايشين",
        "٢٠١٠ — في منجم ذهب ونحاس في صحرا تشيلي، بيشتغلوا في عمق كبير",
        "صخرة ضخمة زي برج انهارت وقفلت الطريق الوحيد للخروج",
        "اتحبسوا على عمق ٧٠٠ متر تحت الأرض، في ضلمة وحر وغبار",
        "أكلهم كان يكفّي يومين بس — معلقتين تونة لكل واحد كل يومين",
        "فوق، العالم افتكرهم ماتوا، وبدأوا يحفروا يدوّروا عليهم",
        "بعد ١٧ يوم، طلعت مثقاب ومربوط فيها ورقة: «احنا الـ٣٣ كويسين»",
        "نزّلوا كبسولة حديد طلّعت العمال واحد ورا التاني",
        "٣٣ عامل، ٦٩ يوم تحت الأرض، نجوا كلهم من غير استثناء",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.0, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.4, "H": 4.0, "P": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "cave", "audio": "hook", "cam": (CX, 1100), "lamp": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.56, "rim": "AMBER", "fear": 0.3}},
        "B": {"scene": "cave", "audio": "calm", "cam": (CX, 1100), "lamp": 0.6,
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1320, "s": 0.54}},
        "C": {"scene": "cave", "audio": "strike", "cam": (CX, 1080), "lamp": 0.5, "shake": 22, "shake_at": 0.5, "flash": [0.1],
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.54, "fear": 0.8}},
        "D": {"scene": "cave", "audio": "quiet", "cam": (CX, 1120), "lamp": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.6}},
        "E": {"scene": "cave", "audio": "quiet", "cam": (CX, 1120), "lamp": 0.45,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1320, "s": 0.58}},
        "F": {"scene": "cave", "audio": "build", "cam": (CX, 1000), "lamp": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.54}},
        "G": {"scene": "cave", "audio": "rise", "cam": (CX, 1080), "lamp": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.56, "arms_up": 0.6, "rim": "GOLD"}},
        "H": {"scene": "cave", "audio": "rise", "cam": (CX, 1000), "lamp": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.56, "rim": "GOLD"}},
        "P": {"scene": "count", "audio": "peak", "cam": (CX, 1000), "total": 33, "survived": 33,
              "name": "الـ٣٣", "lit": GOLD},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل اتحبست إيده تحت صخرة، فقطعها بنفسه عشان يعيش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
