# -*- coding: utf-8 -*-
"""FS-U10 — ultra-short (Thu Feb 4, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other); lines are
taken from his film reading (FS_F03) where possible, so the gate has his own reading of them.
Fact: goldfish trained to press a lever or respond to a sound for food still remember months later (e.g. Plymouth Univ. lever study; sound-cue training)."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-U10", kind="معلومة", title="السمكة الدهبي مش بتنسى! 🐟", hook="بتنسى بسرعة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "السمكة الدهبي بتنسى قبل ما تلف لفة واحدة في الحوض!"),
    ("P", "خالص… السمكة الدهبي بتفتكر لشهور."),
))
HEADER = "السمكة الدهبي بتفتكر لشهور!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "العلماء علموا السمك يضغط على حتة معينة عشان ينزل أكل… ولما رجعوا بعد شهور، لسه فاكر 🐟🧠\n#فى_سبيل_العلم #معلومة #حيوانات #خرافات"
PIN = "إنت كمان كنت فاكر إنها بتنسى على طول؟ 🐟👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="point", sticker=("بتنسى؟", "بتنسى"),
         props=[P("1f41f", w=0, x=820, y=520, size=230, anim="swing"), P("1f4ad", w="بتنسى", x=260, y=520, size=190, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f41f", w=0, x=540, y=740, size=300, anim="swing"),
         P("1f9e0", w="بتفتكر", x=820, y=560, size=180, anim="pulse")], number=("شهور!", "لشهور", 540, 380, 160), kick="خالص", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
