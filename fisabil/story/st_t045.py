# -*- coding: utf-8 -*-
"""FS-T045 — إيرينا سيندلر: Polish nurse who smuggled ~2500 children out of the Warsaw ghetto and buried their
real names in jars. Verified. Library rubble/crowd/interior + bignum payoff. `python st_t045.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

NURSE = {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "rim": "AMBER"}
SPEC = {
    "pre": "FS-T045", "title": "Irena Sendler — 2500", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "ست هرّبت ٢٥٠٠ طفل من قلب الحي المحاصر... وخبّت أساميهم في برطمان",
        "في الحرب العالمية، إيرينا، ممرضة بولندية، كانت بتدخل حي محاصر فيه آلاف محبوسين",
        "شافت الأطفال بيموتوا من الجوع والمرض، فقررت تنقذهم",
        "هرّبت الأطفال في شنط، وصناديق، وحتى في عربيات إسعاف تحت العيانين",
        "طلّعت حوالي ٢٥٠٠ طفل، ووزّعتهم على بيوت وأديرة بعيد عن الخطر",
        "كتبت أساميهم الحقيقية على ورق، وحطّتهم في برطمان دفنته تحت شجرة",
        "عشان بعد الحرب، الأطفال دول يعرفوا مين أهلهم الحقيقيين",
        "العدو قبض عليها وعذّبها، بس هي ماقالتش مكان الأسامي",
        "ست واحدة أنقذت ٢٥٠٠ طفل، وخبّت أساميهم في برطمان",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.2, "Z": 5.8},
    "beats": {
        "A": {"scene": "rubble", "audio": "hook", "cam": (CX, 1080), "actor": NURSE},
        "B": {"scene": "crowd", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "n": 20, "seed": 4,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "crowd", "audio": "build", "cam": (CX, 1100), "sky": "STORM", "n": 18, "seed": 8, "jig": 0.3,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.5, "rim": "COLD"}},
        "D": {"scene": "interior", "audio": "build", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.3, 1180, 80, (255, 160, 70)]],
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "reach": 0.3, "rim": "AMBER"}},
        "E": {"scene": "rubble", "audio": "rise", "cam": (CX, 1060),
              "actor": {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1360, "s": 0.5, "rim": "AMBER"}},
        "F": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "kneel", "x": 0.5, "y": 1350, "s": 0.52, "rim": "AMBER"}},
        "G": {"scene": "jungle", "audio": "warm", "cam": (CX, 1100),
              "actor": {"pose": "kneel", "x": 0.5, "y": 1350, "s": 0.5, "rim": "GOLD"}},
        "H": {"scene": "interior", "audio": "strike", "cam": (CX, 1120), "win": 0.76, "floor": 1440,
              "glows": [[0.5, 1180, 80, (235, 70, 64)]], "shake": 8, "shake_at": 0.3,
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.52, "fear": 0.4, "rim": "RED"}},
        "I": {"scene": "bignum", "audio": "peak", "cam": (CX, 1080), "num": "٢٥٠٠"},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: دبلوماسي كتب تأشيرات بإيده ليل نهار عشان ينقذ آلاف"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
