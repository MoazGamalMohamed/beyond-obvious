# -*- coding: utf-8 -*-
"""FS-A86 — أعلى جبل في المجموعة الشمسية… قد إفرست تلات مرات! 🔴 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A86", kind="معلومة", title="أعلى جبل في المجموعة الشمسية… قد إفرست تلات مرات! 🔴", hook="أعلى جبل في المجموعة الشمسية… قد إفرست تلات مرات",
          music=_m, credit=_c, lines=lines(
    ("E", "في جبل أعلى من إفرست؟"),
    ("P", "على المريخ فيه بركان اسمه أوليمبوس… ارتفاعه حوالي اتنين وعشرين كيلو."),
    ("P", "يعني قد إفرست تلات مرات تقريبًا!"),
    ("E", "والبركان ده عرضه قد إيه؟"),
    ("P", "قد المسافة من إسكندرية لأسيوط… ولو وقفتي عليه مش هتحسي إنه جبل."),
    ("E", "جبل كبير لدرجة إنه مايبانش جبل؟!"),
))
HEADER = "أعلى جبل في المجموعة الشمسية… قد إفرست تلات مرات"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "أعلى جبل في المجموعة الشمسية… قد إفرست تلات مرات! 🔴\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "أعلى جبل في المجموعة الشمسية… قد إفرست تلات مرات… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("في جبل أعلى", "في"), props=[P("1f534", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="اتنين", number=("اتنين وعشرين كيلو", "اتنين", 830, 470, 96), props=[P("1f534", w="المريخ", x=380, y=720, size=230, anim="bob"), P("1f30b", w="بركان", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f534", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("عرضه قد إيه", "والبركان"), props=[P("1f30b", w="والبركان", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("26f0_fe0f", w="جبل", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("إنه مايبانش جبل", "جبل"), confetti="جبل", props=[P("26f0_fe0f", w="جبل", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
