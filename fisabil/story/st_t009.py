# -*- coding: utf-8 -*-
"""FS-T009 — آرون رالستون: trapped by a boulder in a Utah slot canyon (2003), amputated his own forearm after
5 days to free himself. Verified. Library canyon + walk. `python st_t009.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import W, CX

SPEC = {
    "pre": "FS-T009", "title": "Aron Ralston — 127 hours", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "I",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل اتحبست إيده تحت صخرة في وادي لوحده... فقطعها بسكينة صغيرة عشان يعيش",
        "٢٠٠٣ — آرون، متسلق محترف، نزل يستكشف وادي ضيّق في يوتا لوحده",
        "ومحدش كان يعرف إنه راح المكان ده أصلا",
        "صخرة ضخمة اتزحلقت فجأة، وحبست إيده اليمين على الحيطة",
        "فضل واقف ٥ أيام، المية اللي معاه خلصت، وشرب من بوله عشان يكمّل",
        "عرف إن محدش جاي، وإن الموت بيقرب، فقرر قرار مجنون",
        "كسر عضمة دراعه بإيده، وبدأ يقطع بسكينة صغيرة تلمة",
        "بعد ساعة، فكّ نفسه، ونزل من الجبل وهو بينزف لحد ما لقى ناس",
        "٥ أيام تحت صخرة، وتمن إنه يفضل عايش كان إيده",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 3.8, "D": 4.2, "E": 4.4, "F": 4.2, "G": 4.6, "H": 4.2, "I": 4.4, "Z": 5.6},
    "beats": {
        "A": {"scene": "canyon", "audio": "hook", "cam": (CX, 1100), "boulder": True, "bpos": (0.42 * W, 1180),
              "actor": {"pose": "reach", "x": 0.48, "y": 1300, "s": 0.56, "facing": -1, "fear": 0.4}},
        "B": {"scene": "canyon", "audio": "calm", "cam": (CX, 1050),
              "actor": {"pose": "walk", "walk_in": [0.4, 0.52], "y": 1320, "s": 0.54}},
        "C": {"scene": "canyon", "audio": "calm", "cam": (CX, 1050),
              "actor": {"pose": "stand", "x": 0.5, "y": 1320, "s": 0.54}},
        "D": {"scene": "canyon", "audio": "strike", "cam": (CX, 1080), "boulder": True, "bpos": (0.44 * W, 1180),
              "shake": 16, "shake_at": 0.4, "actor": {"pose": "reach", "x": 0.5, "y": 1300, "s": 0.54, "facing": -1, "fear": 0.8}},
        "E": {"scene": "canyon", "audio": "quiet", "cam": (CX, 1100), "boulder": True, "bpos": (0.44 * W, 1180),
              "actor": {"pose": "kneel", "x": 0.52, "y": 1320, "s": 0.54, "head": 0.4}},
        "F": {"scene": "canyon", "audio": "build", "cam": (CX, 1080), "boulder": True, "bpos": (0.44 * W, 1180),
              "actor": {"pose": "reach", "x": 0.5, "y": 1300, "s": 0.54, "facing": -1}},
        "G": {"scene": "canyon", "audio": "strike", "cam": (CX, 1080), "boulder": True, "bpos": (0.44 * W, 1180),
              "shake": 8, "actor": {"pose": "reach", "x": 0.5, "y": 1300, "s": 0.54, "facing": -1, "rim": "RED", "fear": 1.0}},
        "H": {"scene": "walk_land", "audio": "rise", "cam": (CX, 1120), "sky": "DAWN", "ground": 1380, "gcol": (20, 16, 20),
              "actor": {"pose": "walk", "walk_in": [0.3, 0.55], "y": 1350, "s": 0.54, "rim": "RED", "reach": 0.3}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.62, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: راجل تاه في المحيط ٤٣٨ يوم... ورجع"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
