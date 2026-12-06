# -*- coding: utf-8 -*-
"""FS-B25 — ليه بتحلم إنك بتقع وتتنفض؟ (Set B). Facts: the 'hypnic jerk' at sleep onset happens to an estimated
~70% of people. One leading idea: as muscles suddenly relax, the brain misreads it as falling and fires a quick
muscle contraction to 'catch' you."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B25", kind="ليه", title="ليه بتحلم إنك بتقع وتتنفض من النوم؟ 😴",
          hook="ليه بتتنفض من النوم؟", music=_m, credit=_c, lines=lines(
    ("E", "بحلم إني بقع… وأتنفض من النوم!"),
    ("P", "دي اسمها النفضة… وبتحصل لحوالي سبعين في المِيَّة من الناس."),
    ("E", "طب ليه بتحصل؟"),
    ("P", "وإنت بتنام، عضلاتك بترتخي مرة واحدة… والمخ ساعات يفتكر إنك بتقع."),
    ("P", "فيبعت أمر سريع لعضلاتك تتشد… عشان ينقذك."),
    ("E", "يعني مخي بينقذني… من سريري؟!"),
))
HEADER = "ليه بتتنفض من النوم؟"
TAIL = 1.4
CAPTION = "بتحلم إنك بتقع وتتنفض؟ مخك بيحاول ينقذك 😴\n#فى_سبيل_العلم #هل_تعلم #علوم #النوم"
PIN = "آخر مرة اتنفضت من النوم كانت إمتى؟ 😂👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("بقع!", "بقع"),
         props=[P("1f6cf_fe0f", w="النوم", x=820, y=560, size=240, anim="shake")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f634", w="النفضة", x=560, y=680, size=320, anim="squash")],
         number=("٧٠٪", "سبعين", 540, 340, 130)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("ليه؟", "ليه"),
         props=[P("1f914", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f634", w="بترتخي", x=380, y=660, size=240, anim="bob"),
         P("1f9e0", w="والمخ", x=780, y=660, size=240, anim="shake")], labels=[("بتقع؟", "بتقع", 540, 360)]),
    dict(shot="scene", bg="night", who="P", props=[P("26a1", w="أمر", x=420, y=640, size=220, anim="shake"),
         P("1f6df", w="ينقذك", x=780, y=660, size=240, anim="spin")]),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("من سريري؟!", "سريري"),
         props=[P("1f6cf_fe0f", w="سريري", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
