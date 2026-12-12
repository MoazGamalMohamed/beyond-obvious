# -*- coding: utf-8 -*-
"""FS-U15 — ultra-short (Mon Feb 22, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other); lines are
taken from his film reading (FS_F02) where possible, so the gate has his own reading of them.
Fact: a strong smell does not wake people from deep sleep, while a sound does (Carskadon & Herz, Sleep 2004); that is why smoke alarms beep instead of releasing a smell."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-U15", kind="معلومة", title="ريحة الدخان مش هتصحيك! 👃", hook="هتصحى؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو في ريحة دخان… مش هصحى؟!"),
    ("P", "ممكن متصحيش… عشان كده جهاز إنذار الحريق بيصفر، مش بيطلع ريحة."),
))
HEADER = "مناخيرك بتنام قبلك!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "سنة ٢٠٠٤ علماء حطوا ريحة قوية جنب ناس نايمين… ولا واحد صحي من النوم العميق، لكن أول ما شغلوا صوت صحيوا 👃🔔\n#فى_سبيل_العلم #معلومة #نوم #جسمك"
PIN = "عندك جهاز إنذار حريق في البيت؟ 🔔👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("مش هصحى؟!", "هصحى"),
         props=[P("1f4a8", w=0, x=820, y=520, size=220, anim="swing"), P("1f634", w="هصحى", x=260, y=520, size=190, anim="bob")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f443", w=0, x=360, y=740, size=240, anim="bob"),
         P("1f514", w="بيصفر", x=780, y=700, size=240, anim="shake")], labels=[("صوت، مش ريحة", "بيصفر", 540, 380)], kick="بيصفر", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
