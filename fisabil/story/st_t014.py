# -*- coding: utf-8 -*-
"""FS-T014 — شاكلتون ومركب إنديورانس: the ship was crushed by pack ice (1915); all 28 crew survived ~2 years
on the ice and returned (1914–16). Verified. Library ship_deck + snow + sea_raft + count(28 all alive).
`python st_t014.py sheet OUT.png`."""
import story_engine as E
import story_scenes  # noqa: F401
from story_engine import CX, GOLD

SPEC = {
    "pre": "FS-T014", "title": "Shackleton / Endurance, 1914-16", "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": "I",
    "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"],
    "caps": [
        "مركب غرق في بحر متجمد، وطاقمه الـ٢٨ عاشوا سنة ونص على التلج ورجعوا كلهم",
        "١٩١٤ — المستكشف شاكلتون طلع يعبر القارة القطبية الجنوبية بمركبه",
        "قبل ما يوصل، الجليد قفل حوالين المركب وحبسه زي القبضة",
        "فضلوا شهور محبوسين، لحد ما الجليد كسر المركب وغرّقه قدام عينيهم",
        "بقوا ٢٨ راجل على لوح تلج طايف، في أبرد مكان على الأرض",
        "ركبوا قوارب صغيرة ووصلوا جزيرة فاضية، بس محدش بيعدّي هناك",
        "شاكلتون وخمسة معاه ركبوا قارب صغير، وعبروا ١٣٠٠ كيلومتر في أصعب بحر",
        "وصلوا محطة صيد، ورجعوا بسفينة ينقذوا باقي الطاقم",
        "سنة ونص في الجليد، ٢٨ راجل، ومحدش فيهم مات... معجزة حقيقية",
        None,
    ],
    "floor": {"A": 4.8, "B": 4.0, "C": 4.2, "D": 4.4, "E": 4.2, "F": 4.2, "G": 4.4, "H": 4.2, "I": 5.0, "Z": 5.6},
    "beats": {
        "A": {"scene": "ship_deck", "audio": "hook", "cam": (CX, 1080), "sky": "STORM", "tilt": 6, "ship_x": 0.5},
        "B": {"scene": "ship_deck", "audio": "calm", "cam": (CX, 1080), "sky": "DUSK", "tilt": 4, "ship_x": 0.5},
        "C": {"scene": "ship_deck", "audio": "build", "cam": (CX, 1080), "sky": "STORM", "tilt": 14, "ship_x": 0.5},
        "D": {"scene": "ship_deck", "audio": "strike", "cam": (CX, 1060), "sky": "STORM", "tilt": 34, "ship_x": 0.5,
              "shake": 22, "shake_at": 0.45, "flash": [0.12]},
        "E": {"scene": "snow", "audio": "quiet", "cam": (CX, 1120), "sky": "STORM",
              "actor": {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD", "fear": 0.3}},
        "F": {"scene": "sea_raft", "audio": "build", "cam": (CX, 1080), "sky": "DUSK", "glow": (140, 160, 200),
              "actor": {"pose": "stand", "s": 0.5, "rim": "COLD"}},
        "G": {"scene": "sea_raft", "audio": "strike", "cam": (CX, 1100), "sky": "STORM", "raft_x": 0.5,
              "shake": 10, "shake_at": 0.4, "actor": {"pose": "curl", "s": 0.5, "rim": "COLD"}},
        "H": {"scene": "ship_deck", "audio": "rise", "cam": (CX, 1080), "sky": "DAWN", "tilt": 3, "ship_x": 0.52,
              "actor": {"pose": "stand", "x": 0.32, "y": 1360, "s": 0.5, "arms_up": 0.6, "rim": "GOLD"}},
        "I": {"scene": "count", "audio": "peak", "cam": (CX, 1000), "total": 28, "survived": 28,
              "name": "الـ٢٨", "lit": GOLD},
        "Z": {"scene": "endcard", "audio": "end", "motif": "spark",
              "tease": "بكرة: جندي فضل مختبي في الغابة ٢٩ سنة، فاكر إن الحرب لسه شغالة"},
    },
}
if __name__ == "__main__":
    E.run(SPEC)
