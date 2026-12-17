# -*- coding: utf-8 -*-
"""FS-T048 — فيوليت جيسوب: stewardess/nurse who survived the Olympic collision (1911), the Titanic sinking (1912)
and the Britannic sinking (1916). Verified. Library ship_deck ×3 + sea_raft + stand_look. `python st_t048.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

VJ = {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T048", "title": "Violet Jessop — 3 ships", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ست طلعت عايشة من كوارث ٣ سفن عملاقة... منهم تايتانيك نفسها",
        "فيوليت كانت مضيفة ومُمرّضة على أفخم سفن العالم زمان",
        "١٩١١ — كانت على سفينة أولمبيك لما خبطت في سفينة تانية... وطلعت سليمة",
        "١٩١٢ — كانت على تايتانيك في أول رحلة ليها",
        "تايتانيك خبطت جبل تلج وغرقت، وفيوليت نزلت في قارب نجاة وعاشت",
        "وفي الحرب، سنة ١٩١٦، اشتغلت ممرضة على سفينة بريتانيك",
        "بريتانيك ضربها لغم وغرقت، وفيوليت نطّت في البحر وعاشت تاني",
        "٣ كوارث على أضخم ٣ سفن، وهي طلعت منهم كلهم عايشة",
        "سمّوها الست اللي ماتغرقش، طلعت عايشة من اللي غرق الآلاف",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.8},
    "beats": {
        "A": {"scene": "ship_deck", "audio": "hook", "cam": (CX, 1060), "sky": "STORM", "tilt": 26, "ship_x": 0.5,
              "actor": dict(VJ, fear=0.4)},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 3, "ship_x": 0.5, "actor": VJ},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 20, "ship_x": 0.5,
              "shake": 16, "shake_at": 0.4, "flash": [0.1], "actor": dict(VJ, fear=0.5)},
        "D": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 3, "ship_x": 0.5, "actor": VJ},
        "E": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1080), "sky": "STORM", "tilt": 34, "ship_x": 0.5,
              "shake": 22, "shake_at": 0.35, "flash": [0.12], "actor": dict(VJ, fear=0.8)},
        "F": {"scene": "ship_deck", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "tilt": 4, "ship_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "shake": 14, "shake_at": 0.3, "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.48, "fear": 0.7, "rim": "COLD"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل صرف كل فلوسه عشان يشتري أرواح من الموت"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
