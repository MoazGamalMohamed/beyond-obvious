# -*- coding: utf-8 -*-
"""FS-T011 — أبولو ١٣: an oxygen tank exploded halfway to the Moon (1970); the crew used the lunar module as a
lifeboat, slingshot around the Moon and returned alive. Verified. Library space (craft) + interior + sea_raft.
`python st_t011.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX, GOLD

CREW = [{"pose": "stand", "x": 0.4, "y": 1400, "s": 0.5, "rim": "COLD"},
        {"pose": "stand", "x": 0.6, "y": 1400, "s": 0.5, "rim": "COLD"}]   # two crew in the cabin
SPEC = {
    "pre": "FS-T011", "title": "Apollo 13, 1970", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "٣ رواد فضا انفجر خزان الأوكسجين بتاعهم وهما في نص الطريق للقمر... ورجعوا عايشين",
        "أبريل ١٩٧٠ — مركبة أبولو تلاتاشر طالعة تنزل على سطح القمر",
        "بعد يومين، انفجار هزّ المركبة: الأوكسجين بيتسرّب في الفضا",
        "المركبة الرئيسية بتموت، والقمر لسه بعيد، والأرض أبعد",
        "دخلوا مركبة الهبوط الصغيرة، وعاشوا فيها زي قارب نجاة",
        "البرد قرّب للصفر، والمية خلصت، وثاني أكسيد الكربون بدأ يسمّمهم",
        "على الأرض، المهندسين عملوا فلتر هوا من كراتين وشرايط",
        "دوّروا حوالين القمر، واستغلوا جاذبيته عشان يرجعوا للأرض",
        "بعد ٤ أيام خطر، كبسولتهم نزلت في المحيط، وطلعوا التلاتة سالمين",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.0, "E": 4.2, "F": 4.4, "G": 4.2, "H": 4.2, "I": 4.8, "Z": 5.6},
    "beats": {
        "A": {"scene": "space", "audio": "hook", "cam": (CX, 820), "craft": (0.5, 0.42, 1.0),
              "moon": (0.2, 0.17, 0.07), "earth": (0.8, 1.74, 0.55)},
        "B": {"scene": "space", "audio": "calm", "cam": (CX, 820), "craft": (0.5, 0.44, 0.95),
              "moon": (0.3, 0.2, 0.1), "earth": (0.82, 1.76, 0.48)},
        "C": {"scene": "space", "audio": "strike", "cam": (CX, 820), "craft": (0.5, 0.42, 1.0), "broken": 1.0,
              "shake": 22, "shake_at": 0.45, "flash": [0.1], "moon": (0.25, 0.18, 0.08)},
        "D": {"scene": "space", "audio": "quiet", "cam": (CX, 840), "craft": (0.5, 0.46, 0.9), "broken": 0.35,
              "earth": (0.82, 1.78, 0.42)},
        "E": {"scene": "interior", "audio": "build", "cam": (CX, 1100), "win": 0.78, "floor": 1440,
              "glows": [[0.78, 740, 120, (120, 160, 220)]], "actors": CREW},
        "F": {"scene": "interior", "audio": "quiet", "cam": (CX, 1120), "win": 0.78, "floor": 1440,
              "actors": [dict(a, rim="COLD", fear=0.4) for a in CREW]},
        "G": {"scene": "interior", "audio": "build", "cam": (CX, 1100), "win": 0.2, "floor": 1440,
              "glows": [[0.3, 1120, 80, GOLD], [0.62, 1120, 80, GOLD]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1410, "s": 0.54}},
        "H": {"scene": "space", "audio": "rise", "cam": (CX, 900), "craft": (0.5, 0.52, 0.72),
              "moon": (0.5, 0.26, 0.24)},
        "I": {"scene": "sea_raft", "audio": "peak", "cam": (CX, 1100), "sky": "DAWN", "raft_x": 0.5,
              "glow": (255, 215, 160), "actor": {"pose": "stand", "s": 0.5, "arms_up": 0.5, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ١٢ ولد وكابتنهم اتحبسوا في كهف غرقان ١٨ يوم"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
