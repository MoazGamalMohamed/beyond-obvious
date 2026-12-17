# -*- coding: utf-8 -*-
"""FS-T025 — ستيفن كالاهان: survived 76 days alone on a life raft in the Atlantic (1982) after his sloop sank.
Verified. Library ship_deck + sea_raft(fins) + stand_look. `python st_t025.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T025", "title": "Steven Callahan — 76 days, 1982", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "بحّار غرق مركبه في نص المحيط، فعاش ٧٦ يوم على طوف نجاة صغير... ووصل بمعجزة",
        "١٩٨٢ — ستيفن طلع يعبر المحيط الأطلسي لوحده بمركبه الصغير",
        "في الليل، حاجة ضخمة خبطت المركب، وغرق في دقايق",
        "لحق يركب طوف نجاة مطاطي، ومعاه شوية عدة بس",
        "عمل أداة يصطاد بيها السمك، وجهاز بسيط يقطّر مية الشرب من مية البحر",
        "القروش كانت بتخبط الطوف من تحت، والشمس بتحرقه من فوق",
        "مراكب عدّت من بعيد كذا مرة، وشاف أنوارها، بس محدش شافه",
        "بعد ٧٦ يوم، صيادين قرب جزر الكاريبي لمحوا الطيور فوق طوفه ولقوه",
        "٧٦ يوم لوحده، وعلّم نفسه يعيش من المحيط اللي كان عايز يموّته",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.0, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.4, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 5, "ship_x": 0.5},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 32, "ship_x": 0.5,
              "shake": 22, "shake_at": 0.45, "flash": [0.12]},
        "D": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "reach", "s": 0.52, "reach": 0.6, "rim": "AMBER"}},
        "F": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "DUSK", "raft_x": 0.5,
              "fins": [0.25, 0.6, 0.85], "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1000), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "stand", "s": 0.5, "arms_up": 0.5, "rim": "AMBER"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.48, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "s": 0.52, "arms_up": 0.6, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: مستكشف في القطب الجنوبي مات صحابه، فمشي لوحده شهر عشان يرجع"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
