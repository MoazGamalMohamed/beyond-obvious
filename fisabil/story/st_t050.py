# -*- coding: utf-8 -*-
"""FS-T050 — لاريسا سافيتسكايا: sole survivor of a 1981 mid-air collision; fell ~5 km inside a piece of fuselage
onto a birch forest. Verified. Library plane_air + jungle + stand_look. `python st_t050.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T050", "title": "Larisa Savitskaya — 1981", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيارتها اتحطمت في الجو، ووقعت من ارتفاع كيلومترات... وكانت الوحيدة اللي عاشت",
        "١٩٨١ — لاريسا، عروسة شابة، كانت راجعة من شهر العسل في طيارة",
        "فجأة، طيارة تانية اصطدمت بطيارتها في السما العالية",
        "الطيارة اتقطعت نص نص، ولاريسا لقت نفسها بتقع مع جزء منها",
        "في لحظة، اترمت على كرسي جوه قطعة من جسم الطيارة",
        "القطعة دي بطّأت وقوعها شوية، ونزلت على غابة من أشجار البتولا",
        "وقعت على الأرض بجروح رهيبة، بس لسه عايشة",
        "فضلت أيام جنب الحطام في البرد، لحد ما لقوها",
        "من كل اللي كانوا في الطيارتين، هي الوحيدة اللي عاشت",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.8},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 1000), "broken": True, "shake": 14, "shake_at": 0.5},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 1040), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.44, "rim": "AMBER"}},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1020), "broken": True, "shake": 22, "shake_at": 0.3,
              "flash": [0.12]},
        "D": {"scene": "plane_air", "audio": "strike", "cam": (CX, 1060), "broken": True, "shake": 16, "shake_at": 0.25,
              "actor": {"pose": "fall", "x": 0.5, "y": 1000, "s": 0.44, "rot": 0.8, "fear": 0.8, "rim": "COLD"}},
        "E": {"scene": "plane_air", "audio": "fall", "cam": (CX, 1080), "broken": True,
              "actor": {"pose": "curl", "x": 0.5, "y": 1040, "s": 0.46, "fear": 0.6, "rim": "COLD"}},
        "F": {"scene": "jungle", "audio": "strike", "cam": (CX, 1120), "shake": 10, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "fear": 0.5, "rim": "AMBER"}},
        "G": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}},
        "H": {"scene": "jungle", "audio": "rise", "cam": (CX, 1080),
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: بحّارة غرق مركبهم حوت، وتاهوا شهور في البحر"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
