# -*- coding: utf-8 -*-
"""FS-U06 — ultra-short (Thu Jan 21, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other).
Fact: the oldest shark scales are about 450 million years old (Ordovician); the oldest known trees (Wattieza, the Cairo NY fossil forest) are about 385-390 million years old."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-U06", kind="معلومة", title="القرش أقدم من الشجر! 🦈🌳", hook="القرش ولا الشجر؟",
          music=_m, credit=_c, lines=lines(
    ("P", "القرش كان في البحر قبل ما يبقى فيه شجر!"),
    ("E", "يعني القرش ده… أكبر من الشجر؟!"),
))
HEADER = "القرش أقدم من الشجر!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "أقدم قرش عاش من حوالي ٤٥٠ مليون سنة… وأول شجر ظهر بعده بحوالي ٦٠ مليون سنة 🦈🌳\n#فى_سبيل_العلم #معلومة #حيوانات #تاريخ"
PIN = "مين تاني تفتكر أقدم من الشجر؟ 🌳👇"
BEATS = [
    dict(shot="scene", bg="sky", who="P", props=[P("1f988", w=0, x=360, y=740, size=280, anim="swing"),
         P("1f333", w="شجر", x=780, y=700, size=260, anim="grow")], number=("٤٥٠ مليون سنة", "البحر", 540, 380, 110)),
    dict(shot="react", who="E", mood="shock", arms="point", bg="burst2", sticker=("أكبر من الشجر؟!", "أكبر"),
         props=[P("1f333", w="الشجر", x=820, y=560, size=220, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
