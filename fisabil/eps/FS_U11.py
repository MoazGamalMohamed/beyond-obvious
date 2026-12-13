# -*- coding: utf-8 -*-
"""FS-U11 — ultra-short (Mon Feb 8, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other); lines are
taken from his film reading (FS_F03) where possible, so the gate has his own reading of them.
Fact: bulls are red-green colour-blind (dichromats) and charge the moving cape whatever its colour (Discovery/MythBusters tests; the matador's first cape is pink and yellow)."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-U11", kind="معلومة", title="التور مش بيكره الأحمر! 🐂", hook="التور والأحمر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "التور بيتجنن من اللون الأحمر!"),
    ("P", "التور أصلًا مش بيشوف الأحمر زينا… بيهجم على الحركة، مش على اللون!"),
))
HEADER = "التور مش بيشوف الأحمر!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "التور عينه مبتفرقش بين الأحمر والأخضر… بيهجم على القماشة عشان بتتحرك، مش عشان لونها 🐂\n#فى_سبيل_العلم #معلومة #حيوانات #خرافات"
PIN = "لو لبست أحمر جنب تور… هتجري ولا هتثبت؟ 🐂👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("الأحمر!", "الأحمر"),
         props=[P("1f402", w=0, x=820, y=520, size=240, anim="shake"), P("1f534", w="الأحمر", x=260, y=520, size=170, anim="pulse")]),
    dict(shot="scene", bg="desert", who="P", props=[P("1f402", w=0, x=360, y=740, size=290, anim="swing"),
         P("1f9e3", w="الحركة", x=780, y=700, size=230, anim="swing")], labels=[("الحركة، مش اللون", "بيهجم", 540, 380)], kick="الحركة", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
