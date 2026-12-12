# -*- coding: utf-8 -*-
"""FS-U09 — ultra-short (Mon Feb 1, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other); lines are
taken from his film reading (FS_F03) where possible, so the gate has his own reading of them.
Fact: octopus blood carries oxygen on haemocyanin, a copper protein, so it is blue when oxygenated (human haemoglobin uses iron)."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-U09", kind="معلومة", title="الأخطبوط دمه أزرق بجد! 🐙", hook="دم أزرق؟!",
          music=_m, credit=_c, lines=lines(
    ("P", "الأخطبوط دمه أزرق بجد… فيه نحاس بدل الحديد!"),
    ("E", "الأخطبوط دمه أزرق؟! ده من عيلة ملوك!"),
))
HEADER = "الأخطبوط دمه أزرق!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "دم الأخطبوط فيه نحاس بدل الحديد… فلونه أزرق مش أحمر 🐙💙\n#فى_سبيل_العلم #معلومة #حيوانات #بحر"
PIN = "تعرف حيوان تاني دمه مش أحمر؟ 🐙👇"
BEATS = [
    dict(shot="scene", bg="night", who="P", props=[P("1f419", w=0, x=540, y=740, size=320, anim="swing"),
         P("1f499", w="أزرق", x=820, y=560, size=170, anim="pulse")], labels=[("نحاس بدل الحديد", "نحاس", 540, 380)], kick="أزرق"),
    dict(shot="react", who="E", mood="shock", arms="up", bg="burst2", sticker=("عيلة ملوك!", "ملوك"),
         props=[P("1f451", w="ملوك", x=820, y=560, size=210, anim="pop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
