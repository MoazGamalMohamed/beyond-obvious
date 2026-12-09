# -*- coding: utf-8 -*-
"""FS-U08 — ultra-short (Thu Jan 28, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other).
Fact: tidal locking: the Moon turns once on its axis in the same 27.3 days it takes to orbit Earth (synchronous rotation), so the same side always faces us."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-U08", kind="معلومة", title="ليه عمرنا ما شفنا ضهر القمر؟ 🌝", hook="ضهر القمر فين؟",
          music=_m, credit=_c, lines=lines(
    ("P", "ده القمر بيلف حوالين نَفْسُه… في نَفْس الوقت اللي بيلف فيه حوالين الأرض!"),
    ("E", "عشان كده إحنا دايمًا شايفين وشه!"),
))
HEADER = "القمر بيورّينا وش واحد بس!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "القمر بيلف حوالين نفسه في ٢٧ يوم… نفس المدة اللي بيلف فيها حوالين الأرض 🌝\n#فى_سبيل_العلم #معلومة #القمر #فضاء"
PIN = "تفتكر الوش التاني للقمر شكله إيه؟ 🌑👇"
BEATS = [
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=540, y=760, size=260, anim="pulse"),
         P("1f31d", w="القمر", x=820, y=560, size=180, anim="spin")], labels=[("لفة = لفة", "الوقت", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst2", sticker=("دايمًا وشه!", "وشه"),
         props=[P("1f31d", w="وشه", x=820, y=560, size=220, anim="pop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
