# -*- coding: utf-8 -*-
"""FS-T021 — لويس زامبيريني: Olympic runner whose bomber ditched in the Pacific (1943); survived 47 days on a
raft among sharks, then two years as a POW. Verified. Library plane_air + sea_raft(fins) + rubble + stand_look.
`python st_t021.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T021", "title": "Louis Zamperini — 1943", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "بطل أولمبي طيارته وقعت في المحيط، وفضل ٤٧ يوم على طوف، والقروش حواليه... وده كان بس البداية",
        "١٩٤٣ — في الحرب، لويس، عداء أولمبي، كان في طيارة حربية فوق المحيط الهادي",
        "الطيارة عطلت ووقعت في المحيط، وماتت أغلب الطاقم",
        "لويس واتنين نجوا على طوف مطاط صغير، من غير أكل ولا مية",
        "اصطادوا طيور وسمك بإيدهم، وشربوا مية المطر، والقروش بتلف حواليهم",
        "واحد منهم مات في الطريق، وفضلوا اتنين بس",
        "بعد ٤٧ يوم، وصلوا جزيرة... بس لقوا العدو مستنيهم",
        "اتاسروا في معسكر، واتعذّبوا سنتين، بس لويس فضل متماسك",
        "٤٧ يوم في البحر، وسنتين في الأسر، ورجع بطل عدّى كل ده",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.0, "D": 4.2, "E": 4.4, "F": 4.0, "G": 4.2, "H": 4.4, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5, "fins": [0.25, 0.7],
              "actor": {"pose": "stand", "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 900), "sky": "DUSK", "clouds": True, "px": 0.48, "py": 700},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 900), "sky": "STORM", "clouds": True, "px": 0.5, "py": 720,
              "broken": 1.0, "shake": 22, "shake_at": 0.45, "flash": [0.12]},
        "D": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1100), "sky": "DUSK", "raft_x": 0.5, "fins": [0.2, 0.55, 0.82],
              "actor": {"pose": "reach", "s": 0.52, "reach": 0.6, "rim": "AMBER"}},
        "F": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "rubble", "audio": "strike", "cam": (CX, 1100), "beam": 0.5, "shake": 8, "shake_at": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "fear": 0.5, "rim": "RED"}},
        "H": {"scene": "rubble", "audio": "quiet", "cam": (CX, 1120), "beam": 0.4,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.56, "rim": "COLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "arms_up": 0.5, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: طيارة فقدت موتورينها فوق المدينة، فنزلت على نهر، وعاش كل اللي فيها"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
