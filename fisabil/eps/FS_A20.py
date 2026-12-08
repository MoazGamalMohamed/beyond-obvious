# -*- coding: utf-8 -*-
"""FS-A20 — نصيبك من النمل؟ (Set A). Facts: a 2022 PNAS estimate counts ~20 quadrillion (2e16) ants on Earth,
~2.5 million per person (8 billion people); their dry carbon mass (~12 Mt) is about 1/5 of humans' (~60 Mt)."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A20", kind="لو", title="لو قسمنا نمل الدنيا علينا… نصيبك قد إيه؟ 🐜",
          hook="لو كل النمل اتلم في حتة واحدة؟", music=_m, credit=_c, lines=lines(
    ("E", "لو كل النمل اللي في الدنيا اتلم في حتة واحدة؟"),
    ("P", "عددهم كلهم… سبعتاشر خانة، تخيّل!"),
    ("E", "ده عدد ولا شتيمة؟!"),
    ("P", "يعني لكل واحد فينا… حوالي اتنين مليون ونص نملة."),
    ("P", "ووزنهم كلهم مع بعض… حوالي عشرين في المِيَّة من وزن البشر."),
    ("E", "اتنين مليون ونص نملة بتاعتي… وأنا بصرّخ من نملة واحدة في المطبخ؟!"),
))
HEADER = "نصيبك من النمل قد إيه؟"
TAIL = 1.4
CAPTION = "لو قسمنا كل نمل الدنيا على البشر… نصيبك هيبقى كام نملة؟ 🐜\n#فى_سبيل_العلم #لو #حيوانات #علوم"
PIN = "خمّن الرقم قبل ما تشوف الفيديو للآخر 🐜👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", sticker=("كل النمل!", "النمل"),
         props=[P("1f41c", w="النمل", x=820, y=540, size=220, anim="shake"), P("1f30d", w="الدنيا", x=280, y=560, size=200, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f41c", w=0, x=360, y=700, size=200, anim="bob"),
         P("1f41c", w="سبعتاشر", x=560, y=760, size=200, anim="bob"), P("1f41c", w="خانة", x=760, y=700, size=200, anim="bob")],
         number=("٢٠٠٠٠٠٠٠٠٠٠٠٠٠٠٠٠", "سبعتاشر", 540, 380, 84)),
    dict(shot="react", who="E", mood="angry", bg="burst2", sticker=("ده عدد؟!", "عدد"),
         props=[P("1f92f", w=0, x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9cd", w="واحد", x=360, y=700, size=260, anim="pop"),
         P("1f41c", w="نملة", x=760, y=700, size=200, anim="bob")], number=("٢٫٥ مليون", "اتنين", 540, 360, 120)),
    dict(shot="scene", bg="sky", who="P", props=[P("2696_fe0f", w="ووزنهم", x=560, y=700, size=340, anim="squash")],
         number=("٢٠٪", "عشرين", 540, 360, 130)),
    dict(shot="react", who="E", mood="panic", bg="burst3", sticker=("نملة واحدة!", "واحدة"),
         props=[P("1f41c", w="نملة", x=820, y=560, size=180, anim="shake")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
