# -*- coding: utf-8 -*-
"""FS-U13 — ultra-short (Mon Feb 15, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other); lines are
taken from his film reading (FS_F03) where possible, so the gate has his own reading of them.
Fact: the Great Wall is only a few metres wide and close to the colour of the land: it cannot be seen by eye from the Moon, and hardly even from low orbit (Yang Liwei, China's first astronaut, said he could not see it)."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-U13", kind="معلومة", title="سور الصين بيبان من القمر؟ 🌕", hook="من القمر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "سور الصين بيبان من القمر!"),
    ("P", "من القمر؟ لأ… عرضه كام متر بس!"),
))
HEADER = "سور الصين مش بيبان من القمر!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "السور طويل أوي… بس عرضه كام متر بس، ولونه قريب من لون الأرض، فمش بيبان من القمر 🌕\n#فى_سبيل_العلم #معلومة #فضاء #خرافات"
PIN = "تفتكر إيه اللي بيبان من الفضاء بجد؟ 🛰️👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="up", sticker=("من القمر!", "القمر"),
         props=[P("1f315", w=0, x=820, y=500, size=220, anim="pulse"), P("1f5fa", w="الصين", x=260, y=540, size=190, anim="pop")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30f", w=0, x=540, y=760, size=300, anim="spin"),
         P("1f50d", w="متر", x=820, y=560, size=170, anim="shake")], number=("كام متر بس", "عرضه", 540, 380, 120), kick="لأ", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
