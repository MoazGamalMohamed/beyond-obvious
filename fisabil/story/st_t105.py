# -*- coding: utf-8 -*-
"""FS-T105 — ويليام ويليس: crossed the Pacific solo on a simple raft, the first time in his 60s (1954). Verified.
Library sea_raft (fins) + stand_look. `python st_t105.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T105", "title": "William Willis", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل كبير في السن عدّى المحيط الهادي لوحده على طوف خشب بسيط... مرة ورا مرة",
        "ويليام كان راجل بيموت في البحر، ومؤمن إن الإرادة تغلب أي حاجة",
        "بنى طوف بسيط، وقرر يعدّي بيه أكبر محيط في العالم لوحده",
        "طلع في قلب المحيط، محدش حواليه غير المية والسما",
        "قابل عواصف، وسمك قرش، وشمس بتحرق، وعطش",
        "عاش على سمك اصطاده، وشوية مية وأكل جابه معاه",
        "فضل شهور في البحر، بيكتب رحلته، ومش مهتم بسنّه الكبير",
        "في الآخر، وصل البر التاني، بعد آلاف الكيلومترات",
        "راجل لوحده غلب أكبر محيط على طوف بسيط... بالإرادة بس",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "rim": "AMBER"}},
        "B": {"scene": "sea_raft", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "rim": "AMBER"}},
        "C": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1100), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.48, "reach": 0.5, "rim": "AMBER"}},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5, "fins": [0.22, 0.55, 0.82],
              "shake": 12, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "fear": 0.5, "rim": "COLD"}},
        "E": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1330, "s": 0.48, "head": 0.3, "rim": "AMBER"}},
        "F": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "rim": "AMBER"}},
        "G": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "reach", "x": 0.5, "y": 1330, "s": 0.48, "reach": 0.7, "rim": "GOLD"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: مستكشف دفن نفسه حي تحت التلج عشان يهرب من عاصفة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
