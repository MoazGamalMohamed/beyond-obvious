# -*- coding: utf-8 -*-
"""FS-T097 — بريان يودِل: ejected from an F-15E near the speed of sound over the Atlantic (1995), badly injured,
and survived. Verified. Library plane_air + sea_raft + stand_look. `python st_t097.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T097", "title": "Brian Udell — 1995", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيّار اترمى من طيارته وهي بسرعة قريبة من سرعة الصوت... وعاش بمعجزة",
        "١٩٩٥ — بريان كان بيطير طيارة حربية سريعة فوق المحيط",
        "الطيارة بدأت تنزل بسرعة وماقدرش يوقّفها",
        "في آخر لحظة ممكنة، داس على زرار القفز وهو بسرعة رهيبة",
        "اترمى في هوا بسرعة قريبة من سرعة الصوت، فهوا رهيب ضرب جسمه",
        "القوة دي كسّرت عضم في جسمه، وقطّعت بدلته",
        "نزل في المحيط مجروح جامد، والموج عالي حواليه",
        "فضل عايم ساعات، لحد ما طيارة إنقاذ لمحته وطلّعته",
        "طيّار طلع عايش من قفزة بسرعة الصوت تقريبا... وده نادر حد يعيشه",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 980), "sky": "STORM", "broken": 0.5, "bank": 0.5,
              "shake": 16, "shake_at": 0.35, "flash": [0.2], "actor": None},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 960), "sky": "DUSK", "bank": 0.15, "actor": None},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1000), "sky": "STORM", "broken": 0.7, "bank": 0.6,
              "shake": 18, "shake_at": 0.3, "actor": None},
        "D": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1000), "sky": "STORM", "broken": 1.0, "ps": 0.9,
              "shake": 24, "shake_at": 0.25, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.5, "y": 960, "s": 0.44, "rot": 0.7, "fear": 0.7, "rim": "COLD"}},
        "E": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "fear": 0.5, "rim": "RED"}},
        "F": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "rim": "COLD"}},
        "G": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.48, "reach": 0.6, "rim": "AMBER"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست خبّت عيلة كاملة سنين، وأنقذت أشهر مذكرات في التاريخ"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
