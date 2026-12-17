# -*- coding: utf-8 -*-
"""FS-T047 — جيمس هاريسون: "Man with the Golden Arm" — his rare anti-D plasma, donated ~1100 times over 60 years,
is credited with protecting ~2.4M babies. Verified. Library hospital + bignum payoff. `python st_t047.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

DONOR = {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T047", "title": "James Harrison — 2.4M", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل دمه نادر أنقذ أكتر من ٢ مليون طفل... على مدار ٦٠ سنة",
        "راجل أسترالي، اكتشفوا إن دمه فيه مضاد نادر أوي",
        "المضاد ده بيعالج حالة خطيرة بتموّت الأطفال قبل ما يتولدوا",
        "الراجل ده قرر يتبرّع بدمه، وفضل يتبرّع كل كام أسبوع",
        "ماخدش فلوس، بس كل كيس دم منه كان بينقذ أطفال",
        "فضل يتبرّع أكتر من ألف مرة، ٦٠ سنة ورا بعض",
        "الدكاترة حسبوا إن دمه أنقذ حوالي ٢ مليون طفل",
        "سمّوه الراجل صاحب الدراع الدهبي، وبقى أسطورة في الطب",
        "راجل واحد، بدمه بس، أنقذ ملايين قبل ما يتولدوا",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.2, "Z": 5.8},
    "beats": {
        "A": {"scene": "hospital", "audio": "hook", "cam": (CX, 1120), "actor": dict(DONOR, rim="GOLD")},
        "B": {"scene": "hospital", "audio": "calm", "cam": (CX, 1120), "actor": DONOR},
        "C": {"scene": "hospital", "audio": "build", "cam": (CX, 1100),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.64, "rim": "COLD"}},
        "D": {"scene": "hospital", "audio": "build", "cam": (CX, 1120), "actor": DONOR},
        "E": {"scene": "hospital", "audio": "warm", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1230, "s": 0.66, "rim": "AMBER"}},
        "F": {"scene": "hospital", "audio": "rise", "cam": (CX, 1100), "actor": DONOR},
        "G": {"scene": "bignum", "audio": "build", "cam": (CX, 1080), "num": "١٠٠٠+", "label": "أكتر من ألف تبرّع"},
        "H": {"scene": "stand_look", "audio": "warm", "cam": (CX, 1080), "sky": "DAWN", "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.58, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "bignum", "audio": "peak", "cam": (CX, 1080), "num": "٢ مليون", "label": "طفل اتنقذ"},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست طلعت عايشة من غرق ٣ سفن عملاقة... منهم تايتانيك"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
