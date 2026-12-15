# -*- coding: utf-8 -*-
"""FS-T074 — جيمس سكوت: lost 43 days alone in the Himalayas (1991/92), survived on melted snow. Verified.
Library snow + crevasse + cave + stand_look. `python st_t074.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

JS = {"pose": "curl", "x": 0.5, "y": 1250, "s": 0.54, "rim": "COLD"}
SPEC = {
    "pre": "FS-T074", "title": "James Scott — 43 days", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل تاه ٤٣ يوم لوحده في جبال الهيمالايا المتجمدة... وعاش على التلج بس",
        "١٩٩١ — جيمس، طالب شاب، كان بيمشي رحلة في جبال الهيمالايا",
        "عاصفة تلج قوية فصلته عن رفيقه، وضيّعت عليه الطريق",
        "اتخبّى تحت صخرة، مستني العاصفة تهدا، بس هي ماهدتش",
        "أكله خلص بسرعة، وفضل يعيش على مية التلج الذايب بس",
        "الأيام عدّت، وجسمه نحف جدا، والبرد بيقتل",
        "فضل يقاوم بالصلاة والأمل، ويرفض فكرة الموت",
        "بعد ٤٣ يوم، هليكوبتر إنقاذ لمحته ونزلت تطلّعه",
        "٤٣ يوم في أعلى جبال الأرض، على تلج بس... وعاش",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "snow", "audio": "hook", "cam": (CX, 1060), "sky": "STORM",
              "actor": {"pose": "walk", "walk_in": [0.3, 0.6], "y": 1330, "s": 0.48, "rim": "COLD"}},
        "B": {"scene": "snow", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK",
              "actor": {"pose": "walk", "walk_in": [0.3, 0.55], "y": 1330, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "snow", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "shake": 14, "shake_at": 0.4,
              "flash": [0.15], "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.46, "fear": 0.5, "rim": "COLD"}},
        "D": {"scene": "cave", "audio": "quiet", "cam": (CX, 1120), "lamp": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1320, "s": 0.54, "rim": "COLD"}},
        "E": {"scene": "cave", "audio": "quiet", "cam": (CX, 1140), "lamp": 0.5,
              "actor": {"pose": "curl", "x": 0.5, "y": 1320, "s": 0.54, "rim": "AMBER"}},
        "F": {"scene": "crevasse", "audio": "quiet", "cam": (CX, 1120), "actor": JS},
        "G": {"scene": "cave", "audio": "build", "cam": (CX, 1120), "lamp": 0.5,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1330, "s": 0.52, "arms_up": 0.3, "rim": "AMBER"}},
        "H": {"scene": "snow", "audio": "rise", "cam": (CX, 1040), "sky": "DAWN",
              "actor": {"pose": "stand", "x": 0.5, "y": 1330, "s": 0.48, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: ست وقعت في واد عميق، وكلبها جري يجيب لها النجدة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
