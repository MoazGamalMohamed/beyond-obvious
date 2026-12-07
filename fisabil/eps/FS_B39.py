# -*- coding: utf-8 -*-
"""FS-B39 — راجل فضل عنده زغطة ٦٨ سنة (Set B; Jan 14). Facts (Guinness World Records): Charles Osborne (USA) hiccupped
from 1922 to 1990, ~68 years (an estimated 430 million hiccups); he lived a normal life, married twice and had
eight children; the hiccups stopped on their own about a year before he died."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B39", kind="ليه", title="راجل فضل عنده زغطة ٦٨ سنة! 😳", hook="زغطة ٦٨ سنة!",
          music=_m, credit=_c, lines=lines(
    ("E", "عندي زغطة! ومش راضية تخلص!"),
    ("P", "فيه راجل الزغطة فضلت معاه تمانية وستين سنة!"),
    ("E", "تمانية وستين سنة؟! وكان بينام إزاي؟"),
    ("P", "عاش حياته عادي… واتجوز مرتين وخلّف تمن عيال!"),
    ("P", "وفي سنة من السنين… الزغطة وقفت لوحدها!"),
    ("E", "يعني أستنى تمانية وستين سنة؟! هاتولي مَيَّة!"),
))
HEADER = "زغطة ٦٨ سنة!"
TAIL = 1.4
CAPTION = "تخيّل الزغطة متخلصش… ٦٨ سنة! قصة حقيقية في موسوعة جينيس 😳\n#فى_سبيل_العلم #ليه #جسمك #غريبة"
PIN = "إيه أغرب طريقة بتوقف بيها الزغطة؟ 😂👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("زغطة!", "زغطة"),
         props=[P("1f633", w=0, x=820, y=500, size=230, anim="shake")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f474", w="راجل", x=540, y=720, size=320, anim="bob")],
         number=("٦٨ سنة!", "تمانية", 540, 380, 150), kick="سنة"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("وكان بينام؟!", "بينام"),
         props=[P("1f634", w="بينام", x=820, y=560, size=220, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f48d", w="واتجوز", x=360, y=720, size=240, anim="spin"),
         P("1f468_200d_1f469_200d_1f467_200d_1f466", w="عيال", x=780, y=720, size=260, anim="pop")],
         labels=[("٨ عيال!", "عيال", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("23f0", w="سنة", x=540, y=720, size=300, anim="shake")],
         labels=[("وقفت لوحدها!", "وقفت", 540, 380)]),
    dict(shot="react", who="E", mood="panic", arms="up", bg="burst3", sticker=("هاتولي مَيَّة!", "هاتولي"),
         props=[P("1f4a7", w="مَيَّة", x=820, y=560, size=210, anim="drop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
