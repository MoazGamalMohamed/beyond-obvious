# -*- coding: utf-8 -*-
"""FS-T102 — جون طومسون: an 18-year-old lost both arms in a farm auger (1992), phoned for help with a pen in his
teeth, and had both arms reattached. Verified. Library walk_land + interior + hospital + stand_look.
`python st_t102.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T102", "title": "John Thompson — 1992", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "شاب دراعاته الاتنين اتقطعوا في مزرعة... وجري بنفسه يطلب النجدة",
        "١٩٩٢ — شاب بيشتغل في مزرعة عيلته اتشبك في ماكينة ضخمة",
        "الماكينة قطعت دراعاته الاتنين من فوق الكوع",
        "من غير ما يستسلم، جري للبيت، وفتح الباب بسنانه",
        "اتصل بالإسعاف بقلم بين سنانه، وهدّى نفسه وهو مستني",
        "وافتكر إنهم لازم يحطّوا دراعاته في التلج عشان يفضلوا سليمين",
        "الدكاترة اشتغلوا ساعات طويلة، وركّبوا دراعاته من تاني",
        "بعد علاج طويل، رجع يحرّك إيديه ويعيش حياته",
        "شاب خسر دراعاته في لحظة... وتفكيره الذكي رجّعهم",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "walk_land", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "ground": 1370,
              "shake": 10, "shake_at": 0.35,
              "actor": {"pose": "walk", "x": 0.46, "y": 1350, "s": 0.52, "fear": 0.4, "rim": "COLD"}},
        "B": {"scene": "interior", "audio": "calm", "cam": (CX, 1080), "win": 0.4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "hospital", "audio": "strike", "cam": (CX, 1080), "shake": 16, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 1310, "s": 0.48, "rot": 0.3, "fear": 0.7, "rim": "RED"}},
        "D": {"scene": "walk_land", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "ground": 1370,
              "actor": {"pose": "walk", "x": 0.48, "y": 1350, "s": 0.5, "fear": 0.4, "rim": "COLD"}},
        "E": {"scene": "interior", "audio": "quiet", "cam": (CX, 1100), "win": 0.3,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1330, "s": 0.5, "head": 0.3, "rim": "AMBER"}},
        "F": {"scene": "hospital", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1300, "s": 0.48, "rim": "COLD"}},
        "G": {"scene": "hospital", "audio": "build", "cam": (CX, 1080),
              "actors": [{"pose": "reach", "x": 0.4, "y": 1310, "s": 0.46, "reach": 0.5, "rim": "AMBER"},
                         {"pose": "curl", "x": 0.6, "y": 1300, "s": 0.46, "rim": "AMBER"}], "actor": None},
        "H": {"scene": "hospital", "audio": "rise", "cam": (CX, 1060), "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1310, "s": 0.5, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل رتّب خروج آلاف من برج قبل ما ينهار بلحظات"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
