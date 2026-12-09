# -*- coding: utf-8 -*-
"""FS-U02 — ultra-short (Thu Jan 7, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other).
Fact: spinal discs lose water under load during the day, so adults are about 1 cm (up to ~1.5-2 cm) shorter at night than in the morning (Reilly et al. 1984, Ergonomics; Tyrrell et al. 1985, Spine)."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-U02", kind="معلومة", title="إنت الصبح أطول منك بالليل! 📏", hook="الصبح أطول؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أنا الصبح أطول؟!"),
    ("P", "أيوه… بحوالي سانتي! الجاذبية بتكبس على الضهر طول اليوم."),
))
HEADER = "إنت الصبح أطول!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "قيس طولك الصبح وبالليل… هتلاقي فرق حوالي سانتي 📏\n#فى_سبيل_العلم #معلومة #جسمك"
PIN = "جرّب تقيس طولك الصبح وبالليل… لقيت فرق كام؟ 📏👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("أطول؟!", "أطول"),
         props=[P("1f305", w=0, x=820, y=500, size=230, anim="pop"), P("1f4cf", w="الصبح", x=250, y=560, size=200, anim="grow")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4cf", w=0, x=540, y=720, size=300, anim="grow")],
         number=("+١ سم", "سانتي", 540, 380, 160), kick="بتكبس", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
