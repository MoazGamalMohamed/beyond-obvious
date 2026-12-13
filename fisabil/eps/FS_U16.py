# -*- coding: utf-8 -*-
"""FS-U16 — ultra-short (Thu Feb 25, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other); lines are
taken from his film reading (FS_F03) where possible, so the gate has his own reading of them.
Fact: the tongue map is a mistranslation: D. P. Hanig (1901) found small sensitivity differences; decades later it was drawn as a map. Every part of the tongue has taste buds for all tastes."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-U16", kind="معلومة", title="خريطة اللسان طلعت غلط! 👅", hook="خريطة اللسان؟",
          music=_m, credit=_c, lines=lines(
    ("E", "خريطة اللسان! الحلو في الأول، والمر في الآخر."),
    ("P", "الخريطة دي غلطة في ترجمة… كل حتة في لسانِك بتحس بكل الطعوم."),
))
HEADER = "لسانك كله بيدوق كل حاجة!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "كل حتة في لسانك فيها براعم تذوق بتحس بكل الطعوم… جرب تحط سكر في آخر لسانك 👅🍬\n#فى_سبيل_العلم #معلومة #جسمك #خرافات"
PIN = "جربت السكر في آخر لسانك؟ حسيت بإيه؟ 👅👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="point", sticker=("خريطة اللسان!", "خريطة"),
         props=[P("1f445", w=0, x=820, y=520, size=230, anim="pop"), P("1f5fa", w="خريطة", x=260, y=540, size=190, anim="pop")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f445", w=0, x=540, y=740, size=300, anim="pulse"),
         P("1f36c", w="الطعوم", x=820, y=560, size=170, anim="pop")], labels=[("كل حتة بتحس بكل الطعوم", "الطعوم", 540, 380)], kick="غلطة", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
