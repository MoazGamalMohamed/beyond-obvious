# -*- coding: utf-8 -*-
"""FS-U12 — ultra-short (Thu Feb 11, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other); lines are
taken from his film reading (FS_F03) where possible, so the gate has his own reading of them.
Fact: a camel's hump stores fat (up to ~35 kg), not water; camels save water in other ways and can drink ~100 L in about 10 minutes."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-U12", kind="معلومة", title="سنام الجمل مش مليان مَيَّة! 🐪", hook="مَيَّة في السنام؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الجمل بيخزن مَيَّة في السنام!"),
    ("P", "السنام ده دهون… مش مَيَّة."),
))
HEADER = "السنام ده دهون!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "سنام الجمل ممكن يشيل حوالي ٣٥ كيلو دهون بيعيش عليها لما مبيلاقيش أكل… ولما يلاقي مَيَّة يشرب حوالي ١٠٠ لتر في ١٠ دقايق 🐪\n#فى_سبيل_العلم #معلومة #حيوانات #خرافات"
PIN = "كنت فاكر السنام فيه إيه؟ 🐪👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="point", sticker=("مَيَّة؟", "مَيَّة"),
         props=[P("1f42a", w=0, x=820, y=520, size=250, anim="bob"), P("1f4a7", w="مَيَّة", x=260, y=520, size=170, anim="pop")]),
    dict(shot="scene", bg="desert", who="P", props=[P("1f42a", w=0, x=540, y=740, size=320, anim="bob")],
         number=("دهون!", "دهون", 540, 380, 170), kick="دهون", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
