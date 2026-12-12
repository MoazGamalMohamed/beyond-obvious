# -*- coding: utf-8 -*-
"""FS-B110 — ليه الصابون بينضّف؟ 🧼 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B110", kind="ليه", title="ليه الصابون بينضّف؟ 🧼", hook="ليه الصابون بينضّف؟",
          music=_m, credit=_c, lines=lines(
    ("E", "المَيَّة لوحدها مابتشيلش الزيت… الصابون بيعمل إيه؟"),
    ("P", "حتة الصابون الصغيرة ليها طرف بيحب المَيَّة… وطرف بيحب الزيت."),
    ("P", "الطرف بتاع الزيت بيمسك في الوسخ… والطرف التاني في المَيَّة."),
    ("E", "وبعدين؟"),
    ("P", "بيلفّوا حوالين الوسخ زي الكورة… والمَيَّة تشيلها كلها."),
    ("E", "يعني الصابون واسطة بين المَيَّة والزيت!"),
))
HEADER = "ليه الصابون بينضّف؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الصابون بينضّف؟ 🧼\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه الصابون بينضّف؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("المَيَّة لوحدها مابتشيلش", "المَيَّة"), props=[P("1f9fc", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f9fc", w="الصابون", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")], labels=[("والطرف التاني في المَيَّة", "والطرف", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("وبعدين", "وبعدين"), props=[P("1f9fc", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a7", w="والمية", x=540, y=720, size=250, anim="spin")], labels=[("والمَيَّة تشيلها كلها", "والمَيَّة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بين المَيَّة والزيت", "يعني"), confetti="يعني", props=[P("1f9fc", w="الصابون", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
