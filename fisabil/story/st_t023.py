# -*- coding: utf-8 -*-
"""FS-T023 — يوسي غينسبرغ: lost alone in the Amazon for ~3 weeks (1981) after his group split; survived floods,
a jaguar and starvation until a friend found him. Verified. Library jungle + sea_raft + beast(cat+fire) + stand_look.
`python st_t023.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX

SPEC = {
    "pre": "FS-T023", "title": "Yossi Ghinsberg — Amazon, 1981", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "F",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "شاب تاه في غابة الأمازون ٣ أسابيع لوحده، من غير أكل ولا طريق... ولقيوه بمعجزة",
        "١٩٨١ — يوسي، شاب مغامر، دخل غابة الأمازون مع تلات ناس",
        "المجموعة اختلفت واتفرقت، ويوسي فضل لوحده جنب نهر هايج",
        "وقع في النهر، والتيار شدّه، وبعّده عن أي حد",
        "فضل تايه في الغابة، الأمطار بتصبّ، والحشرات بتاكل في جلده",
        "أكل فاكهة، ونام في الطين، وقابل حيوانات مفترسة في الضلمة",
        "مرّة لقى نفسه قدّام نمر في الليل، فولّع نار بآخر قوته وخوّفه",
        "بعد ٣ أسابيع، صاحبه اللي نجا رجع بقارب إنقاذ ولقاه على حافة الموت",
        "٣ أسابيع لوحده في أخطر غابة في الدنيا، وعاش عشان يحكي",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.4, "G": 4.4, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "jungle", "audio": "hook", "cam": (CX, 1120), "pan": 0.02,
              "actor": {"pose": "stand", "x": 0.5, "y": 1340, "s": 0.56, "rim": "AMBER", "fear": 0.3}},
        "B": {"scene": "jungle", "audio": "calm", "cam": (CX, 1120),
              "actor": {"pose": "walk", "walk_in": [0.4, 0.58], "y": 1340, "s": 0.54}},
        "C": {"scene": "jungle", "audio": "build", "cam": (CX, 1120),
              "actor": {"pose": "stand", "x": 0.5, "y": 1340, "s": 0.54, "head": 0.4}},
        "D": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "RIVER", "raft_x": 0.5, "glow": (90, 140, 120),
              "shake": 14, "shake_at": 0.4, "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "E": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1120),
              "actor": {"pose": "curl", "x": 0.5, "y": 1330, "s": 0.56, "rim": "COLD"}},
        "F": {"scene": "jungle", "audio": "quiet", "cam": (CX, 1140),
              "actor": {"pose": "curl", "x": 0.46, "y": 1330, "s": 0.56}},
        "G": {"scene": "beast", "audio": "strike", "cam": (CX, 1120), "kind": "cat", "ground": 1360, "bx": 0.66, "fire": [0.38],
              "shake": 10, "shake_at": 0.4, "actor": {"pose": "reach", "x": 0.4, "y": 1350, "s": 0.54, "reach": 0.6, "rim": "AMBER"}},
        "H": {"scene": "jungle", "audio": "rise", "cam": (CX, 1100),
              "actor": {"pose": "stand", "x": 0.5, "y": 1340, "s": 0.56, "rim": "GOLD"}},
        "I": {"scene": "stand_look", "audio": "peak", "cam": (CX, 1120), "sky": "DAWN", "rays": True, "ground": 1380,
              "actor": {"pose": "stand", "x": 0.5, "y": 1350, "s": 0.6, "rim": "GOLD"}},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: أربع رجالة وست راحوا جزيرة متجمدة، رجعت هي بس"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
