# -*- coding: utf-8 -*-
"""FS-T038 — موريس ومارالين بيلي: survived 117 days adrift on a tiny raft in the Pacific (1973) after a whale
holed their yacht. Verified. Library ship_deck + sea_raft (two actors) + stand_look. `python st_t038.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

PAIR_L = {"pose": "curl", "x": 0.44, "s": 0.46, "rim": "COLD"}
PAIR_R = {"pose": "curl", "x": 0.56, "s": 0.46, "rim": "COLD"}
SPEC = {
    "pre": "FS-T038", "title": "The Baileys — 117 days, 1973", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "جوز فضلوا ١١٧ يوم على طوف صغير في قلب المحيط... وعاشوا على السمك والمطر",
        "١٩٧٣ — موريس ومارالين كانوا مسافرين بمركبهم ناحية بلد جديدة",
        "في قلب المحيط الهادي، حوت ضرب المركب وعمل فيها خرم كبير",
        "المركب غرقت، وهما طلعوا على طوف نجاة صغير من المطاط",
        "فضلوا عايمين في قلب المحيط، محدش حواليهم، والمية بتدخل الطوف",
        "اصطادوا سمك وسلاحف بإيدهم، وجمعوا مية المطر عشان يشربوا",
        "عدّت مراكب كتير جنبهم من بعيد، ومحدش شافهم",
        "بعد ١١٧ يوم، مركب صيد كوري أخيرا لمحهم وطلّعهم",
        "أكتر من تلات شهور في البحر على طوف... وخرجوا منها سوا",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actors": [PAIR_L, PAIR_R]},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 5, "ship_x": 0.5},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 30, "ship_x": 0.5,
              "shake": 22, "shake_at": 0.45, "flash": [0.12]},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5, "shake": 10, "shake_at": 0.3,
              "actors": [PAIR_L, PAIR_R]},
        "E": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "raft_x": 0.5,
              "actors": [PAIR_L, PAIR_R]},
        "F": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actors": [dict(PAIR_L, pose="reach", reach=0.5, rim="AMBER"), PAIR_R]},
        "G": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1000), "sky": "DUSK", "raft_x": 0.5,
              "actors": [dict(PAIR_L, pose="stand"), dict(PAIR_R, pose="stand", arms_up=0.4, rim="AMBER")]},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.48, "glow": (255, 210, 150),
              "actors": [dict(PAIR_L, pose="stand", rim="GOLD"), dict(PAIR_R, pose="stand", arms_up=0.5, rim="GOLD")]},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actors": [{"pose": "stand", "x": 0.44, "y": 1360, "s": 0.58, "rim": "GOLD"},
                         {"pose": "stand", "x": 0.56, "y": 1360, "s": 0.58, "rim": "GOLD"}]},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: بنت عندها ١٣ سنة قرش خد دراعها... ورجعت تركب الموج"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
