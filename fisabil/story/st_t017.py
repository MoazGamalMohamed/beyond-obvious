# -*- coding: utf-8 -*-
"""FS-T017 — بون ليم: survived 133 days alone on a small wooden raft in the Atlantic after his ship was
torpedoed (1942–43) — the longest documented solo raft survival. Verified. Library sea_raft + ship_deck + stand_look.
`python st_t017.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T017", "title": "Poon Lim — 133 days adrift, 1942-43", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "بحّار فضل ١٣٣ يوم لوحده على طوف خشب في المحيط... ورقمه محدش كسره لحد دلوقتي",
        "١٩٤٢ — في الحرب، بون ليم كان بيشتغل على سفينة في المحيط الأطلسي",
        "غواصة ضربت السفينة بصاروخ، وغرقت في دقايق",
        "بون لقى طوف خشب صغير، طلع عليه، ولقى نفسه لوحده في المحيط المفتوح",
        "عمل سنارة من سلك، وجمع مية المطر في قماش، وعاش على السمك والطيور",
        "مرّت عليه مراكب، وطيّارات، بس محدش وقف له",
        "أسماك القرش لفّت حواليه، بس فضل متمسّك بطوفه الصغير",
        "بعد ١٣٣ يوم، صيادين في البرازيل لقوه، وكان لسه قادر يمشي بنفسه",
        "١٣٣ يوم لوحده في البحر، أطول واحد عاش على طوف في التاريخ",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.4, "F": 4.0, "G": 4.4, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "s": 0.52, "rim": "AMBER"}},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 4, "ship_x": 0.5},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 32, "ship_x": 0.5,
              "shake": 22, "shake_at": 0.45, "flash": [0.12]},
        "D": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "reach", "s": 0.52, "reach": 0.6, "rim": "AMBER"}},
        "F": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1000), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "s": 0.5, "arms_up": 0.4, "rim": "AMBER"}},
        "G": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "fins": [0.2, 0.55, 0.8], "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.48, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "s": 0.52, "arms_up": 0.6, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: متسلق قالوا إنه مات فوق إيفرست، وبعد ساعات قام ومشي لوحده"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
