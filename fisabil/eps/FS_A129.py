# -*- coding: utf-8 -*-
"""FS-A129 — بالعربية… توصل أقرب نجم في قد إيه؟ 🚗 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A129", kind="معلومة", title="بالعربية… توصل أقرب نجم في قد إيه؟ 🚗", hook="بالعربية… توصل أقرب نجم في قد إيه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "العربية السريعة توصل أقرب نجم في كام سنة؟"),
    ("P", "أقرب نجم لينا بعيد بعيد… مش زيّ القمر."),
    ("P", "بسرعة العربية على الطريق… محتاجة ملايين السنين."),
    ("E", "ملايين السنين بالعربية؟! ده أنا هاموت في الطريق!"),
    ("P", "عشان كده بنقول النجوم بعيدة… بعيدة فعلًا."),
    ("E", "يبقى أنساها… وأركن العربية في مكانها!"),
))
HEADER = "بالعربية… توصل أقرب نجم في قد إيه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "بالعربية… توصل أقرب نجم في قد إيه؟ 🚗\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: بالعربية… توصل أقرب نجم في قد إيه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("العربية السريعة توصل", "العربية"), props=[P("1f697", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2b50", w="نجم", x=380, y=720, size=230, anim="bob"), P("1f315", w="القمر", x=720, y=740, size=210, anim="bob")], labels=[("مش زيّ القمر", "مش", 540, 1180)]),
    dict(shot="scene", who="P", bg="burst2", kick="ملايين", number=("ملايين السنين", "ملايين", 540, 380, 120), props=[P("1f697", w="العربية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("هاموت في الطريق", "ملايين"), props=[P("1f697", w="بالعربية", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2b50", w="النجوم", x=540, y=720, size=250, anim="bob")], labels=[("بعيدة فعلًا", "بعيدة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("العربية في مكانها", "يبقى"), confetti="يبقى", props=[P("1f697", w="العربية", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
