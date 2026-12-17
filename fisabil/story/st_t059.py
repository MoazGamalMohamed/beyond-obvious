# -*- coding: utf-8 -*-
"""FS-T059 — لويس جوردان: 66 days adrift on a capsized sailboat in the Atlantic (2015), found in good health.
Verified. Library ship_deck + sea_raft + stand_look. `python st_t059.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

LJ = {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T059", "title": "Louis Jordan — 66 days", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل تاه ٦٦ يوم في المحيط الأطلسي على مركب مقلوبة... ولقيوه بصحة كويسة",
        "٢٠١٥ — لويس خرج لوحده يصطاد بمركبه الصغير في المحيط",
        "عاصفة قلبت المركب، وكسرت الصاري، وعطّلت كل حاجة",
        "فضل عايم من غير اتجاه، بعيد عن أي طريق سفن",
        "جمع مية المطر في جردل، واصطاد سمك بإيده عشان ياكل",
        "عدّل المركب المقلوبة بصبر، وفضل مستني أي حد يعدّي",
        "عدّت ٦٦ يوم، وأهله في البر كانوا فاقدين الأمل",
        "في الآخر، سفينة شحن ضخمة لمحته وطلّعته",
        "الدكاترة اتصدموا: ٦٦ يوم في البحر وصحته كويسة",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "ship_deck", "audio": "hook", "cam": (CX, 1060), "sky": "STORM", "tilt": 30, "ship_x": 0.5,
              "shake": 14, "shake_at": 0.4, "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.4, "rim": "COLD"}},
        "B": {"scene": "sea_raft", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "rim": "AMBER"}},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 32, "ship_x": 0.5,
              "shake": 22, "shake_at": 0.35, "flash": [0.1], "actor": dict(LJ, fear=0.7)},
        "D": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "raft_x": 0.5, "actor": LJ},
        "E": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.48, "reach": 0.5, "rim": "AMBER"}},
        "F": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1100), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "rim": "AMBER"}},
        "G": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1140), "sky": "STORM", "raft_x": 0.5, "actor": dict(LJ, fear=0.3)},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست عاشت ٨ أيام في غابة بعد تحطم طيارة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
