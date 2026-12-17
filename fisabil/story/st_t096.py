# -*- coding: utf-8 -*-
"""FS-T096 — تود أور: survived two grizzly attacks in one day (2016) and filmed himself afterward while walking
out for help. Verified. Library beast (bear) + walk_land + stand_look. `python st_t096.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T096", "title": "Todd Orr — 2016", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "دب ضخم هاجم راجل مرتين في يوم واحد... وبعدها صوّر نفسه مجروح وهو ماشي يدوّر على حد يساعده",
        "٢٠١٦ — تود كان بيمشي لوحده في غابة جبلية",
        "فجأة، دبّة أم ضخمة هجمت عليه عشان تحمي عيالها",
        "رمته على الأرض، وعضّته، وخبطته، وبعدين سابته",
        "تود قام مجروح، وبدأ يمشي يدوّر على مساعدة",
        "وهو في الطريق، الدبّة رجعت وهجمت عليه تاني",
        "عمل نفسه ميت، لحد ما الدبّة سابته أخيرا",
        "مجروح وبينزف، كمّل مشي كيلومترات، وصوّر نفسه عشان يسجّل اللي حصل",
        "راجل طلع عايش من هجومين دب في يوم واحد... ومشي بنفسه لحد ما اتنقذ",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "beast", "audio": "hook", "cam": (CX, 1080), "kind": "bear", "rear": 1.0, "bx": 0.62,
              "sky": "JUNG", "ground": 1360, "shake": 14, "shake_at": 0.35,
              "actor": {"pose": "fall", "x": 0.4, "y": 1340, "s": 0.5, "fear": 0.6, "rim": "COLD"}},
        "B": {"scene": "walk_land", "audio": "calm", "cam": (CX, 1080), "sky": "JUNG", "ground": 1370,
              "actor": {"pose": "walk", "x": 0.46, "y": 1350, "s": 0.52, "rim": "AMBER"}},
        "C": {"scene": "beast", "audio": "strike", "cam": (CX, 1080), "kind": "bear", "rear": 1.0, "bx": 0.6,
              "from": 0.75, "to": 0.55, "sky": "JUNG", "ground": 1360, "shake": 20, "shake_at": 0.3, "flash": [0.1],
              "actor": {"pose": "fall", "x": 0.4, "y": 1340, "s": 0.5, "rot": 0.4, "fear": 0.7, "rim": "RED"}},
        "D": {"scene": "beast", "audio": "build", "cam": (CX, 1100), "kind": "bear", "bx": 0.62, "sky": "JUNG",
              "ground": 1360, "actor": {"pose": "curl", "x": 0.42, "y": 1340, "s": 0.5, "fear": 0.6, "rim": "RED"}},
        "E": {"scene": "walk_land", "audio": "quiet", "cam": (CX, 1100), "sky": "JUNG", "ground": 1370,
              "actor": {"pose": "walk", "x": 0.46, "y": 1350, "s": 0.5, "rim": "AMBER"}},
        "F": {"scene": "beast", "audio": "strike", "cam": (CX, 1080), "kind": "bear", "rear": 1.0, "bx": 0.6,
              "from": 0.78, "to": 0.52, "sky": "STORM", "ground": 1360, "shake": 18, "shake_at": 0.3,
              "actor": {"pose": "curl", "x": 0.42, "y": 1340, "s": 0.5, "fear": 0.7, "rim": "RED"}},
        "G": {"scene": "walk_land", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "ground": 1370,
              "actor": {"pose": "walk", "x": 0.48, "y": 1350, "s": 0.5, "rim": "AMBER"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "rays": True, "ground": 1370,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.52, "arms_up": 0.3, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: طيّار اترمى من طيارته بسرعة الصوت تقريبا... وعاش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
