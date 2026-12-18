# -*- coding: utf-8 -*-
"""FS-T019 — كارثة طائرة الأنديز (1972): a Uruguayan flight crashed high in the Andes; 16 of 45 survived 72 days
in the snow before two walked out for help. Verified. Library plane_air + snow + walk_land + count(45,16).
`python st_t019.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX, GOLD

SPEC = {
    "pre": "FS-T019", "title": "Andes flight disaster, 1972", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "طيارة وقعت في قلب جبال الأنديز، والناجين عاشوا ٧٢ يوم في التلج... واتنقذوا بمعجزة",
        "١٩٧٢ — طيارة فيها فريق رجبي شباب كانت رايحة تشيلي",
        "في قلب الجبال، الطيارة اصطدمت بقمة، واتحطمت في بحر من التلج",
        "ناس ماتت في الحادثة، والباقيين اتحبسوا على ارتفاع رهيب، في برد قاتل",
        "مفيش أكل، ولا دفا، وبعد أيام، انهيار تلجي دفن ناس تانيين وهما نايمين",
        "عشان يعيشوا، اضطروا ياخدوا قرار صعب أوي محدش يتمناه",
        "اتنين منهم قرروا يمشوا في الجبال يدوّروا على نجدة",
        "مشيوا حوالي عشر أيام في التلج، لحد ما لقوا راعي على حافة الجبال",
        "من ٤٥ راكب، عاش ١٦ بس، بعد ٧٢ يوم في أقسى مكان على الأرض",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.4, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "plane_air", "audio": "hook", "cam": (CX, 900), "sky": "STORM", "clouds": True, "px": 0.5, "py": 640},
        "B": {"scene": "plane_air", "audio": "calm", "cam": (CX, 860), "sky": "DUSK", "clouds": True, "px": 0.46, "py": 720},
        "C": {"scene": "plane_air", "audio": "strike", "cam": (CX, 860), "sky": "STORM", "clouds": True, "px": 0.5, "py": 720,
              "broken": 1.0, "shake": 22, "shake_at": 0.45, "flash": [0.12]},
        "D": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM",
              "actor": {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"}},
        "E": {"scene": "snow", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "shake": 18, "shake_at": 0.4,
              "actor": {"pose": "curl", "x": 0.46, "y": 1370, "s": 0.52, "rim": "COLD"}},
        "F": {"scene": "snow", "audio": "quiet", "cam": (CX, 1140), "sky": "DUSK",
              "actor": {"pose": "curl", "x": 0.5, "y": 1370, "s": 0.54, "rim": "COLD"}},
        "G": {"scene": "snow", "audio": "build", "cam": (CX, 1000), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.38, 0.56], "y": 1360, "s": 0.5, "rim": "COLD"}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1120), "sky": "DAWN", "ground": 1390, "gcol": (30, 36, 54), "rays": True,
              "actor": {"pose": "walk", "walk_in": [0.3, 0.56], "y": 1360, "s": 0.52, "rim": "COLD"}},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 1000), "total": 45, "survived": 16, "name": "١٦ عاشوا", "lit": GOLD},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل هاجمه دب وسابوه يموت، فزحف ميّات الكيلومترات عشان يعيش"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
