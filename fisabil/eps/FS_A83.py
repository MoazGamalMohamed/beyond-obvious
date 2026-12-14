# -*- coding: utf-8 -*-
"""FS-A83 — الصحرا الكبيرة كانت خضرا! 🌿 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A83", kind="معلومة", title="الصحرا الكبيرة كانت خضرا! 🌿", hook="الصحرا الكبيرة كانت خضرا",
          music=_m, credit=_c, lines=lines(
    ("E", "الصحرا طول عمرها رملة… صح؟"),
    ("P", "لأ! من حوالي عشرة آلاف سنة… الصحرا الكبيرة كانت مليانة زرع وبحيرات."),
    ("P", "وفي صحرا مصر فيه كهف عليه رسومات ناس… بيعوموا!"),
    ("E", "بيعوموا؟ في نص الصحرا؟"),
    ("P", "كان فيه بحيرات وقتها… والناس رسموا اللي شافوه."),
    ("E", "يعني اللي في الكهف ده كان عنده مصيف!"),
))
HEADER = "الصحرا الكبيرة كانت خضرا"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الصحرا الكبيرة كانت خضرا! 🌿\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "الصحرا الكبيرة كانت خضرا… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الصحرا طول عمرها", "الصحرا"), props=[P("1f33f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="عشرة", number=("عشرة", "عشرة", 540, 380, 120), props=[P("1f3dc_fe0f", w="الصحرا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f3dc_fe0f", w="صحرا", x=380, y=720, size=230, anim="bob"), P("1f465", w="ناس", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("نص الصحرا", "بيعوموا"), props=[P("1f3dc_fe0f", w="الصحرا", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f465", w="والناس", x=540, y=720, size=250, anim="bob")], labels=[("والناس رسموا اللي شافوه", "والناس", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("كان عنده مصيف", "يعني"), confetti="يعني", props=[P("1f33f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
