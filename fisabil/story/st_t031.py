# -*- coding: utf-8 -*-
"""FS-T031 — روي سوليفان: a US park ranger struck by lightning seven times over his life and survived them all
(a Guinness record). Verified. Library lightning_storm + walk_land + stand_look. `python st_t031.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T031", "title": "Roy Sullivan — struck 7 times", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل ضربته الصاعقة ٧ مرات في حياته... وعاش من كل مرة",
        "روي كان حارس غابات في أمريكا، بيشتغل في الخلا طول اليوم",
        "أول مرة، صاعقة ضربته وهو في برج مراقبة، وحرقت رجله",
        "بعد كام سنة، تانية ضربته وهو بيسوق، وولّعت شعره",
        "وبعدين تالتة، ورابعة، وخامسة... كل مرة يطلع منها عايش بمعجزة",
        "الناس بقت تخاف تقف جنبه، وهو نفسه بقى يهرب من أي غيمة",
        "سادسة وسابعة كمان ضربوه، وفضل عايش رغم الحروق",
        "العلما لحد دلوقتي مش عارفين ليه الصواعق كانت بتختاره هو بالذات",
        "٧ صواعق في عمر راجل واحد، رقم محدش في التاريخ قربله",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.4, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "lightning_storm", "audio": "hook", "cam": (CX, 1080), "bx": 0.5, "period": 2.0, "ground": 1400,
              "actor": {"pose": "stand", "x": 0.5, "y": 1370, "s": 0.54, "rim": "AMBER", "fear": 0.4}},
        "B": {"scene": "walk_land", "audio": "calm", "cam": (CX, 1120), "sky": "DUSK", "ground": 1390,
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1360, "s": 0.56}},
        "C": {"scene": "lightning_storm", "audio": "strike", "cam": (CX, 1080), "bx": 0.5, "period": 1.4, "ground": 1400,
              "shake": 16, "shake_at": 0.4, "flash": [0.1], "actor": {"pose": "stand", "x": 0.5, "y": 1370, "s": 0.54, "fear": 0.8}},
        "D": {"scene": "lightning_storm", "audio": "strike", "cam": (CX, 1080), "bx": 0.42, "period": 1.5, "ground": 1400,
              "shake": 12, "shake_at": 0.4, "actor": {"pose": "stand", "x": 0.5, "y": 1370, "s": 0.54, "fear": 0.7}},
        "E": {"scene": "lightning_storm", "audio": "build", "cam": (CX, 1080), "bx": 0.58, "period": 1.3, "ground": 1400,
              "shake": 10, "shake_at": 0.4, "actor": {"pose": "stand", "x": 0.5, "y": 1370, "s": 0.54, "fear": 0.6}},
        "F": {"scene": "walk_land", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM", "ground": 1390,
              "actor": {"pose": "walk", "walk_in": [0.56, 0.36], "y": 1360, "s": 0.54, "fear": 0.4}},
        "G": {"scene": "lightning_storm", "audio": "strike", "cam": (CX, 1080), "bx": 0.5, "period": 1.3, "ground": 1400,
              "shake": 12, "shake_at": 0.4, "actor": {"pose": "stand", "x": 0.5, "y": 1370, "s": 0.54, "fear": 0.6}},
        "H": {"scene": "lightning_storm", "audio": "build", "cam": (CX, 1080), "bx": 0.46, "period": 1.6, "ground": 1400,
              "actor": {"pose": "stand", "x": 0.5, "y": 1370, "s": 0.54}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "flash",
              "tease": "بكرة: بطل سباحة غطس ٤٠ مرة ينقذ ناس من أتوبيس غرقان"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
