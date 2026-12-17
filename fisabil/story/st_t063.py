# -*- coding: utf-8 -*-
"""FS-T063 — رحلة الكابتن بلاي: after the 1789 Bounty mutiny, Bligh navigated an open launch ~6700 km to safety
by dead reckoning. Verified. Library ship_deck + sea_raft + stand_look. `python st_t063.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

BL = {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T063", "title": "Captain Bligh — 1789", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "قبطان رموه مع رجاله في قارب صغير في قلب المحيط... فعدّى آلاف الكيلومترات بالنجوم",
        "١٧٨٩ — في سفينة اسمها باونتي، البحّارة اتمرّدوا على قبطانهم بلاي",
        "رموه مع ١٨ من رجاله في قارب مفتوح صغير، وسابوهم في قلب البحر",
        "ماكانش معاهم خرايط مظبوطة، ولا أكل يكفي، في قلب المحيط الهادي",
        "بلاي قرر يوصل أقرب بر أمان، على بعد آلاف الكيلومترات",
        "قسّم الأكل بالجرام، وحكم القارب بإيد من حديد",
        "استخدم النجوم والشمس بس عشان يوجّه القارب",
        "بعد حوالي شهر ونص، وصلوا البر وكلهم تقريبا عايشين",
        "أطول رحلة في قارب مفتوح في التاريخ، ماشيين بالنجوم بس",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.8},
    "beats": {
        "A": {"scene": "sea_raft", "audio": "hook", "cam": (CX, 1080), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "rim": "AMBER"}},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 4, "ship_x": 0.5, "actor": BL},
        "C": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 14, "ship_x": 0.5,
              "shake": 12, "shake_at": 0.4, "actor": dict(BL, fear=0.3)},
        "D": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.3, "rim": "COLD"}},
        "E": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "reach": 0.3, "rim": "AMBER"}},
        "F": {"scene": "sea_raft", "audio": "quiet", "cam": (CX, 1120), "sky": "DUSK", "raft_x": 0.5, "actor": BL},
        "G": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "raft_x": 0.5,
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "arms_up": 0.3, "rim": "AMBER"}},
        "H": {"scene": "sea_raft", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "raft_x": 0.5, "glow": (255, 210, 150),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل دخل شعاع مسرّع ذرّات في راسه... وعاش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
