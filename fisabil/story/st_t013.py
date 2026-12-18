# -*- coding: utf-8 -*-
"""FS-T013 — فيسنا فولوفيتش: a flight attendant who fell ~10 km after her plane broke apart (1972) and was the
sole survivor of 28; holds a Guinness record. Verified. Library plane_air + snow + hospital + count.
`python st_t013.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import W, CX, GOLD

SPEC = {
    "pre": "FS-T013", "title": "Vesna Vulovic — fell ~10 km", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "I",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "مضيفة طيران وقعت من فوق ١٠ كيلومتر من غير باراشوت... وهي الوحيدة اللي عاشت",
        "١٩٧٢ — فيسنا كانت بتشتغل على طيارة فوق أوروبا",
        "قنبلة اتفجرت جوه الطيارة، واتقسمت لنصين في السما",
        "فيسنا كانت في ديل الطيارة، وقعت من على ارتفاع أكتر من ١٠ كيلومتر",
        "جزء من الطيارة فضل حواليها، ووقع على منحدر جبل متغطي بالتلج",
        "التلج والمنحدر كسروا من سرعة الوقعة، فنجت بأعجوبة",
        "فلاح لقاها نص عايشة في الحطام، وجسمها متكسّر بالكامل تقريبا",
        "فضلت في غيبوبة شهور، لكنها قامت ومشيت تاني",
        "من ٢٨ راكب، نجت واحدة بس... هي، ودخلت كتاب جينيس",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 4.8, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 900), "sky": "STORM", "clouds": True, "px": 0.5, "py": 560,
              "actor": {"pose": "fall", "x": 0.5, "y": 1200, "s": 0.4, "rot": 30}},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 820), "sky": "DUSK", "clouds": True, "px": 0.45, "py": 720},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 820), "sky": "STORM", "clouds": True, "px": 0.5, "py": 720,
              "broken": 1.0, "shake": 22, "shake_at": 0.4, "flash": [0.1]},
        "D": {"scene": "snow", "audio": "fall", "cam": (CX, 820), "sky": "FALL",
              "actor": {"pose": "fall", "x": 0.5, "y": 760, "s": 0.44, "rot": 40}},
        "E": {"scene": "snow", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "shake": 14, "shake_at": 0.4,
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.56, "rim": "COLD"}},
        "F": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK",
              "actor": {"pose": "curl", "x": 0.46, "y": 1360, "s": 0.56, "rim": "COLD"}},
        "G": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "COLD"}},
        "H": {"scene": "stand_look", "audio": "rise", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 1000), "total": 28, "survived": 1, "name": "فيسنا", "lit": GOLD},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: مركب غرق في بحر متجمد، وطاقمه كله عاش سنة ونص على الجليد"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
