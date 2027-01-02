# -*- coding: utf-8 -*-
"""FS-U03 — ultra-short (Mon Jan 11, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other).
Fact: a cockroach breathes through spiracles along its body and has nerve ganglia in every segment, so a headless one can live for about a week or more until it dies of thirst (J. Kunkel, Scientific American, 2007)."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-U03", kind="معلومة", title="الصرصار بيعيش أسبوع من غير راسه؟! 🪳", hook="من غير راسه؟!",
          music=_m, credit=_c, lines=lines(
    ("P", "ده الصرصار ممكن يعيش سبع أيام من غير راسه!"),
    ("E", "يعيش من غير راسه؟! وأنا من غير موبايلي هموت!"),
))
HEADER = "الصرصار يعيش من غير راس!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "الصرصار بيتنفس من فتحات في جسمه كله… فيعيش أيام من غير راسه 🪳\n#فى_سبيل_العلم #معلومة #حيوانات #حشرات"
PIN = "تفتكر إيه اللي بيموّت الصرصار في الآخر؟ 🪳👇"
BEATS = [
    dict(shot="scene", bg="burst", who="P", props=[P("1fab3", w=0, x=540, y=740, size=300, anim="shake")],
         number=("٧ أيام", "سبع", 540, 380, 160), kick="راسه"),
    dict(shot="react", who="E", mood="panic", arms="up", bg="burst2", sticker=("من غير موبايل؟!", "موبايلي"),
         props=[P("1f4f1", w="موبايلي", x=820, y=560, size=210, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
