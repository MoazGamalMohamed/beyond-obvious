# -*- coding: utf-8 -*-
"""FS-A09 — لو خرجت للفضاء من غير بدلة؟ (Set A). Facts: in vacuum you do not explode; you stay conscious for
~10-15 s, the water on your tongue boils off. 1966 NASA vacuum-chamber accident: Jim LeBlanc's suit leaked, he
passed out after ~14 s (his last memory: saliva bubbling on his tongue) and recovered once the chamber was
re-pressurized. Animal tests: survival after up to ~90 s of exposure."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A09", kind="لو", title="لو خرجت للفضاء من غير بدلة… هتنفجر؟ 🚀",
          hook="لو خرجت للفضاء من غير بدلة؟", music=_m, credit=_c, lines=lines(
    ("E", "هخرج من السفينة كده… من غير بدلة!"),
    ("P", "مش هتنفجر زي ما بيقولوا في الأفلام."),
    ("E", "طب وبعدين؟ هموت؟!"),
    ("P", "هتكون صاحي كام لحظة بس… وريقك هيغلي على لسانك."),
    ("P", "ده حصل في تجربة بجد… بدلة واحد خرج منها الهوا."),
    ("P", "غاب عن الوعي… ولما الهوا دخل البدلة، الوعي رجع!"),
    ("E", "يعني آخر حاجة في حياتي… ريقي بيفور؟!"),
))
HEADER = "لو خرجت للفضاء من غير بدلة؟"
TAIL = 1.4
CAPTION = "خرجت للفضاء من غير بدلة… هتنفجر زي الأفلام؟ 🚀\n#فى_سبيل_العلم #لو #الفضاء #علوم"
PIN = "كنت فاكر إن الإنسان بينفجر في الفضاء؟ 😅👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("من غير بدلة!", "بدلة"),
         props=[P("1f680", w=0, x=820, y=520, size=220, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f4a5", w="هتنفجر", x=560, y=640, size=360, anim="fade"),
         P("1f3ac", w="الأفلام", x=830, y=430, size=180, anim="pop")], labels=[("مش هتنفجر", "مش", 540, 330)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("هموت؟!", "هموت"),
         props=[P("1f914", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="space", who="P", props=[P("23f1_fe0f", w="لحظة", x=330, y=620, size=240, anim="shake"),
         P("1f445", w="وريقك", x=760, y=660, size=260, anim="pulse"),
         P("2668_fe0f", w="هيغلي", x=760, y=440, size=160, anim="bob")], number=("~١٥ ث", "لحظة", 540, 330, 110)),
    dict(shot="scene", bg="night", who="P", props=[P("1f468_200d_1f680", w="بدلة", x=540, y=680, size=340, anim="squash"),
         P("1f4a8", w="خرج", x=800, y=520, size=180, anim="fly")], labels=[("تجربة حقيقية", "تجربة", 540, 330)]),
    dict(shot="scene", bg="night", who="P", props=[P("1f635", w="غاب", x=360, y=640, size=260, anim="pop"),
         P("1f62e_200d_1f4a8", w="رجع", x=760, y=640, size=260, anim="pop")]),
    dict(shot="react", who="E", mood="disgust", bg="burst3", sticker=("ريقي بيفور!", "ريقي"),
         props=[P("1f445", w="ريقي", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
