# -*- coding: utf-8 -*-
"""FS-B16 — ليه الجرح بياكلك وهو بيخف؟ (Set B). Facts: healing releases histamine and other signals that trigger
itch; regrowing nerve fibres and the tightening new skin add to it. Scratching reopens the wound and slows healing."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B16", kind="ليه", title="ليه الجرح بياكلك وهو بيخف؟ 🩹",
          hook="ليه الجرح بياكلك؟", music=_m, credit=_c, lines=lines(
    ("E", "الجرح بيخف… بس بياكلني جامد!"),
    ("P", "ده معناه إنه بيخف فعلًا."),
    ("P", "الجسم بيبعت مواد تصلّح الجلد… ومنها الهستامين، وده بيعمل أكلان."),
    ("P", "وكمان الأعصاب الصغيرة بتنمو من جديد… وبتبعت إشارات أكلان."),
    ("E", "طب أهرش؟"),
    ("P", "لأ! الهرش بيفتح الجرح… ويأخّر الخف."),
    ("E", "يعني الجرح بيخف… وأنا اللي بتعذب؟!"),
))
HEADER = "ليه الجرح بياكلك؟"
TAIL = 1.4
CAPTION = "الجرح بياكلك وهو بيخف؟ ده علامة كويسة… وده السبب 🩹\n#فى_سبيل_العلم #هل_تعلم #علوم #جسم_الإنسان"
PIN = "إنت من اللي بيهرشوا ولا عندك صبر؟ 😅👇"
BEATS = [
    dict(shot="hook", who="E", mood="angry", sticker=("بياكلني!", "بياكلني"),
         props=[P("1fa79", w="الجرح", x=820, y=540, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1fa79", w=0, x=560, y=680, size=320, anim="pulse")],
         labels=[("بيخف فعلًا", "فعلًا", 540, 330)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ea", w="مواد", x=360, y=660, size=220, anim="pop"),
         P("1f62b", w="أكلان", x=780, y=660, size=240, anim="shake")], labels=[("هستامين", "الهستامين", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("26a1", w="الأعصاب", x=420, y=640, size=220, anim="pulse"),
         P("1f331", w="بتنمو", x=780, y=680, size=240, anim="grow")]),
    dict(shot="react", who="E", mood="hold", bg="burst2", sticker=("أهرش؟", "أهرش"),
         props=[P("1f485", w=0, x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6ab", w="لأ", x=560, y=660, size=320, anim="pop")],
         labels=[("الهرش بيأخّر الخف", "ويأخّر", 540, 330)], kick="لأ"),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("بتعذب!", "بتعذب"),
         props=[P("1fa79", w=0, x=820, y=560, size=200, anim="bob")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
