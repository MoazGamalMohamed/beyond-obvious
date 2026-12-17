# -*- coding: utf-8 -*-
"""FS-T055 — بهية بكاري: sole survivor of Yemenia Flight 626 (2009), ~12, clung to wreckage in the Indian Ocean
through the night. Verified. Library sea_raft + count (152→1). `python st_t055.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

GIRL = {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.42, "rim": "COLD"}
SPEC = {
    "pre": "FS-T055", "title": "Bahia Bakari — 2009", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيارة فيها ١٥٢ راكب وقعت في المحيط بالليل... وعاشت منهم طفلة واحدة بس",
        "٢٠٠٩ — بهية، طفلة عندها حوالي ١٢ سنة، كانت مسافرة مع أمها",
        "قرب آخر الرحلة، الطيارة اتهزّت جامد، ووقعت في المحيط الهندي في الضلمة",
        "بهية اترمت جوه المية بين الحطام والموج العالي",
        "ماكانتش بتعرف تعوم كويس، فاتعلّقت في قطعة من الطيارة",
        "فضلت عايمة في المحيط ساعات طويلة، في برد وضلمة ولوحدها",
        "حواليها مافيش غير مية سودا وموج، ومحدش بيرد",
        "في الآخر، مركب إنقاذ لمحها وطلّعها، الوحيدة اللي عاشت",
        "من ١٥٢ راكب، عاشت طفلة واحدة بس اتعلّقت في الأمل",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.4, "Z": 5.6},
    "beats": {
        "A": {"scene": "water_plane", "audio": "hook", "cam": (CX, 1080), "sky": "STORM", "plane_x": 0.5,
              "shake": 14, "shake_at": 0.4},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 1040), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.42, "rim": "AMBER"}},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1020), "broken": True, "shake": 22, "shake_at": 0.3,
              "flash": [0.12]},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "shake": 12, "shake_at": 0.3, "actor": dict(GIRL, fear=0.8)},
        "E": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.42, "fear": 0.5, "rim": "COLD"}},
        "F": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1140), "sky": "STORM", "raft_x": 0.5, "glow": (70, 80, 110),
              "actor": GIRL},
        "G": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1100), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.42, "reach": 0.3, "rim": "AMBER"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.42, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 1060), "total": 152, "survived": 1},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل عاش شهرين محبوس في عربية مدفونة في التلج"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
