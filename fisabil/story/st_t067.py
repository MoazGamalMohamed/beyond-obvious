# -*- coding: utf-8 -*-
"""FS-T067 — عيلة روبرتسون: their schooner was sunk by killer whales in 1972; the family survived 38 days adrift.
Verified. Library ship_deck + sea_raft (multi-actor family) + stand_look. `python st_t067.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

FAM = [{"pose": "curl", "x": 0.42, "s": 0.42, "rim": "COLD"},
       {"pose": "curl", "x": 0.52, "s": 0.46, "rim": "COLD"},
       {"pose": "curl", "x": 0.62, "s": 0.4, "rim": "COLD"}]
STAND = [{"pose": "stand", "x": 0.4, "s": 0.48, "rim": "GOLD"},
         {"pose": "stand", "x": 0.52, "s": 0.54, "rim": "GOLD"},
         {"pose": "stand", "x": 0.63, "s": 0.46, "rim": "GOLD"}]
SPEC = {
    "pre": "FS-T067", "title": "The Robertsons — 1972", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "قطيع حيتان قاتلة ضرب مركب عيلة وغرّقه في دقايق... فعاشوا ٣٨ يوم على طوف",
        "١٩٧٢ — عيلة روبرتسون كانت بتبحر حوالين العالم بمركبهم",
        "في قلب المحيط الهادي، قطيع حيتان قاتلة ضرب المركب فجأة",
        "المركب غرق في دقايق، وطلعوا على طوف وقارب صغير",
        "الأب نظّم الأسرة: الأم للتمريض، والعيال للصيد والمراقبة",
        "اصطادوا سمك وسلاحف، وجمعوا مية المطر بصبر",
        "حافظوا على روحهم المعنوية، والأب كان بيقول: هنرجع",
        "بعد ٣٨ يوم، مركب صيد يابانية لمحتهم وطلّعتهم كلهم",
        "عيلة كاملة نجت من هجوم حيتان، وعاشت بالتعاون",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.4, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "ship_deck", "audio": "hook", "cam": (CX, 1060), "sky": "STORM", "tilt": 28, "ship_x": 0.5,
              "shake": 18, "shake_at": 0.4, "flash": [0.2],
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.4, "rim": "COLD"}},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 3, "ship_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "rim": "AMBER"}},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 32, "ship_x": 0.5,
              "shake": 22, "shake_at": 0.35, "flash": [0.1],
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.7, "rim": "RED"}},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "shake": 10, "shake_at": 0.3, "actors": FAM, "actor": None},
        "E": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "raft_x": 0.5,
              "actors": [dict(a, rim="AMBER") for a in FAM], "actor": None},
        "F": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actors": [dict(FAM[0], pose="reach", reach=0.4, rim="AMBER"), dict(FAM[1], rim="AMBER"),
                         dict(FAM[2], rim="AMBER")], "actor": None},
        "G": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1100), "sky": "DUSK", "raft_x": 0.5,
              "actors": [dict(a, pose="stand", rim="AMBER") for a in FAM], "actor": None},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actors": [dict(a, pose="stand", rim="GOLD") for a in FAM], "actor": None},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actors": [dict(a, y=1360) for a in STAND], "actor": None},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست طلعوها من تحت أنقاض مبنى بعد ١٧ يوم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
