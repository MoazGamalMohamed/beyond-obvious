# -*- coding: utf-8 -*-
"""FS-T077 — روبرت بوجوكي: 43 days alone in Australia's Great Sandy Desert (1999), found alive. Verified.
Library desert + sandstorm + walk_land + stand_look. `python st_t077.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T077", "title": "Robert Bogucki — 43 days", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "E",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "راجل سلّم عربيته وموبايله بإرادته، ودخل أقسى صحرا لوحده... وعاش ٤٣ يوم",
        "١٩٩٩ — روبرت دخل صحرا رملية واسعة في أستراليا يدوّر على راحة البال",
        "مشي بعيد أوي عن أي طريق، لحد ما تاه خالص",
        "أكله خلص، والمية قلّت، والشمس بتحرق كل حاجة",
        "عاش على زهور وبزور، وشرب من برك صغيرة لقاها بالصدفة",
        "فرق البحث دوّرت عليه أسابيع، وفقدت الأمل إنه لسه عايش",
        "فضل يمشي بالليل ويستخبى بالنهار من الحر اللي يموّت",
        "بعد ٤٣ يوم، طيارة بحث لمحت جسمه الرفيع جنب بركة",
        "راجل عدّى ٤٣ يوم في قلب أقسى صحرا... وطلع عايش",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "desert", "audio": "hook", "cam": (CX, 1040),
              "actor": {"pose": "walk", "x": 0.42, "y": 1360, "s": 0.5, "rim": "AMBER"}},
        "B": {"scene": "desert", "audio": "calm", "cam": (CX, 1060), "sky": "DUSK",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.5, "rim": "AMBER"}},
        "C": {"scene": "desert", "audio": "build", "cam": (CX, 1080),
              "actor": {"pose": "walk", "x": 0.6, "y": 1370, "s": 0.42, "rim": "AMBER"}},
        "D": {"scene": "sandstorm", "audio": "strike", "cam": (CX, 1080), "shake": 10, "shake_at": 0.3,
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.48, "head": 0.4, "fear": 0.5, "rim": "RED"}},
        "E": {"scene": "desert", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "kneel", "x": 0.5, "y": 1360, "s": 0.48, "head": 0.3, "rim": "AMBER"}},
        "F": {"scene": "desert", "audio": "quiet", "cam": (CX, 1080), "sky": "DUSK",
              "actor": {"pose": "walk", "x": 0.46, "y": 1360, "s": 0.46, "rim": "COLD"}},
        "G": {"scene": "desert", "audio": "build", "cam": (CX, 1060),
              "actor": {"pose": "walk", "x": 0.52, "y": 1365, "s": 0.44, "rim": "AMBER"}},
        "H": {"scene": "desert", "audio": "rise", "cam": (CX, 1040), "sky": "DAWN", "glow": (255, 220, 160),
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.46, "arms_up": 0.4, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: طيّار وقّعوا طيارته فوق أرض العدو، وعاش ٦ أيام مستخبّي"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
