# -*- coding: utf-8 -*-
"""FS-U01 — ultra-short (Mon Jan 4, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other).
Fact: the inner core is about 5,200-5,700 °C (Anzellini et al. 2013, Science), about the temperature of the Sun's visible surface (~5,500 °C, 5,772 K)."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-U01", kind="معلومة", title="قلب الأرض سخن زي الشمس؟ 🔥", hook="قلب الأرض = الشمس؟",
          music=_m, credit=_c, lines=lines(
    ("P", "قلب الأرض سخن زي سطح الشمس!"),
    ("E", "يعني أنا واقفة فوق شمس؟!"),
))
HEADER = "قلب الأرض سخن زي الشمس!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "قلب الأرض حرارته قريبة من حرارة سطح الشمس… حوالي ٥٥٠٠ درجة 🔥🌍\n#فى_سبيل_العلم #معلومة #الأرض #فضاء"
PIN = "كنت فاكر قلب الأرض سخن قد إيه؟ 🔥👇"
BEATS = [
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=360, y=720, size=300, anim="spin"),
         P("2600_fe0f", w="الشمس", x=780, y=700, size=260, anim="pulse")], number=("٥٥٠٠ درجة", "سخن", 540, 380, 130), kick="سطح"),
    dict(shot="react", who="E", mood="shock", arms="up", bg="burst2", sticker=("فوق شمس؟!", "شمس"),
         props=[P("1f525", w="واقفة", x=820, y=560, size=220, anim="pulse")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
