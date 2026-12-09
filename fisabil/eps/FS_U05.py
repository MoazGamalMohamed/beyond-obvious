# -*- coding: utf-8 -*-
"""FS-U05 — ultra-short (Mon Jan 18, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other).
Fact: birds descend from theropod dinosaurs and are counted as living dinosaurs; T. rex collagen is closest to the chicken's among the animals tested (Asara et al. 2007, Science)."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-U05", kind="معلومة", title="الفرخة اللي في المطبخ… أصلها ديناصور! 🦖", hook="الفرخة = ديناصور؟",
          music=_m, credit=_c, lines=lines(
    ("P", "الفرخة اللي في المطبخ… أصلها ديناصور!"),
    ("E", "يعني الأكل النهارده… ديناصور؟!"),
))
HEADER = "الفرخة أصلها ديناصور!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "الطيور كلها جاية من الديناصورات… والفرخة من أقرب قرايب التيرانوصور 🦖🐔\n#فى_سبيل_العلم #معلومة #ديناصورات #حيوانات"
PIN = "لو الفرخة رجعت ديناصور… هتاكلها ولا هتجري؟ 🦖👇"
BEATS = [
    dict(shot="scene", bg="sky", who="P", props=[P("1f414", w=0, x=360, y=720, size=260, anim="bob"),
         P("1f996", w="ديناصور", x=780, y=700, size=280, anim="grow")], labels=[("أصلها ديناصور!", "أصلها", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ديناصور؟!", "ديناصور"),
         props=[P("1f37d_fe0f", w="الأكل", x=820, y=560, size=220, anim="pop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
