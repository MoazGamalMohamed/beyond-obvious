# -*- coding: utf-8 -*-
"""FS-B50 — ليه بتشوف نجوم لما تقوم بسرعة؟ (Set B; Jan 25). Facts: standing up fast lets blood pool in the legs for a moment
(orthostatic hypotension); blood pressure to the brain and eyes dips for a few seconds until the body tightens the
vessels, causing spots and dizziness. Getting up slowly, or sitting on the bed edge first, helps."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B50", kind="ليه", title="ليه بتشوف نجوم لما تقوم بسرعة؟ ✨", hook="ليه بتشوف نجوم؟",
          music=_m, credit=_c, lines=lines(
    ("E", "قمت من السرير بسرعة… وشفت نجوم في الأوضة!"),
    ("P", "لما بتقومي فجأة… الدم بينزل لرجلِك في لحظة."),
    ("P", "ومخِك بيجوع للدم شوية… فيطلع النجوم!"),
    ("E", "طب إزاي أقوم من غير نجوم؟"),
    ("P", "قومي بالراحة… واقعدي على طرف السرير لحظة الأول."),
    ("E", "يعني القومة بالراحة مفيدة؟ ده أنا بطلة الكسل!"),
))
HEADER = "ليه بتشوف نجوم؟"
TAIL = 1.4
CAPTION = "قمت بسرعة والدنيا ضلمت وشفت نجوم؟ ده اللي بيحصل في جسمك ✨\n#فى_سبيل_العلم #ليه #جسمك #صحة"
PIN = "بتشوف النجوم دي الصبح ولا بالليل أكتر؟ ✨👇"
BEATS = [
    dict(shot="hook", who="E", mood="dizzy", arms="up", sticker=("نجوم!", "نجوم"),
         props=[P("2728", w=0, x=820, y=500, size=230, anim="pulse"), P("1f6cf_fe0f", w="السرير", x=250, y=560, size=210, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1fa78", w="الدم", x=380, y=720, size=230, anim="drop"),
         P("2b07_fe0f", w="لرجلِك", x=780, y=720, size=220, anim="drop")], labels=[("الدم نزل!", "بينزل", 540, 380)]),
    dict(shot="scene", bg="night", who="P", props=[P("1f9e0", w="ومخِك", x=380, y=720, size=250, anim="shake"),
         P("2728", w="النجوم", x=780, y=700, size=220, anim="pulse")], kick="النجوم"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أعمل إيه؟", "أقوم"),
         props=[P("1f635", w="نجوم", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6cf_fe0f", w="السرير", x=540, y=720, size=300, anim="pop")],
         labels=[("بالراحة!", "بالراحة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("بطلة الكسل!", "الكسل"),
         props=[P("1f9a5", w="الكسل", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
