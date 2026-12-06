# -*- coding: utf-8 -*-
"""FS-B14 — ليه القطة بتقع على رجليها؟ (Set B). Facts: the cat 'righting reflex': a very flexible spine and no
fixed collarbone let it turn its front half, then its back half, in a fraction of a second. A 1987 study of 132
cats that fell from high-rises found fewer injuries above ~7 storeys than from mid-heights (possibly because they
reach terminal speed and relax; the sample has known biases). The script only states the robust part: from
high floors cats spread their legs out, parachute-style (Whitney & Mehlhaff 1987; Vnuk et al. 2004)."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B14", kind="ليه", title="ليه القطة بتنزل دايمًا على رجليها؟ 🐱",
          hook="ليه القطة بتنزل على رجليها؟", music=_m, credit=_c, lines=lines(
    ("E", "من البلكونة للأرض… والقطة نزلت على رجليها!"),
    ("P", "القطة بتلف جسمها في الهوا… في لحظة."),
    ("P", "ضهرها زي الأستيك… بتلف راسها، وبعدين باقي جسمها."),
    ("E", "يعني مبتتعورش أبدًا؟"),
    ("P", "مش دايمًا… بس من الأدوار العالية، بتفرد جسمها زي البراشوت!"),
    ("E", "يعني القطة زي البراشوت… وأنا مش عارفة أنزل من على الكنبة؟!"),
))
HEADER = "ليه القطة بتنزل على رجليها؟"
TAIL = 1.4
CAPTION = "القطة بتنزل دايمًا على رجليها… إزاي بتعمل كده في الهوا؟ 🐱\n#فى_سبيل_العلم #هل_تعلم #علوم #حيوانات"
PIN = "عندك قطة؟ ورّينا اسمها في الكومنتات 🐱👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", sticker=("على رجليها!", "رجليها"),
         props=[P("1f408", w="والقطة", x=820, y=560, size=240, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f408", w="بتلف", x=560, y=640, size=320, anim="spin")],
         labels=[("في لحظة", "لحظة", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f408", w="ضهرها", x=420, y=660, size=280, anim="squash"),
         P("1f300", w="راسها", x=780, y=640, size=200, anim="spin")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أبدًا؟", "أبدًا"),
         props=[P("1f63a", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f3e2", w="الأدوار", x=420, y=660, size=320, anim="pop"),
         P("1f408", w="بتفرد", x=780, y=760, size=200, anim="bob")], labels=[("زي البراشوت!", "البراشوت", 540, 330)]),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("من على الكنبة!", "الكنبة"),
         props=[P("1f635_200d_1f4ab", w="الكنبة", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
