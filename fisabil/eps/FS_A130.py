# -*- coding: utf-8 -*-
"""FS-A130 — كل كواكب المجموعة… تدخل في الفراغ بين الأرض والقمر؟ 🪐 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A130", kind="معلومة", title="كل كواكب المجموعة… تدخل في الفراغ بين الأرض والقمر؟ 🪐", hook="كل كواكب المجموعة… تدخل في الفراغ بين الأرض والقمر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "المسافة للقمر كبيرة… لكن تسع الكواكب كلها؟"),
    ("P", "خُد كل كواكب المجموعة الشمسية ورُصّها جنب بعضها."),
    ("P", "هتلاقيها بتدخل في الفراغ اللي بينّا وبين القمر."),
    ("E", "كل الكواكب في الفراغ ده؟! مش مصدّقة!"),
    ("P", "بالظبط… القمر أبعد عنّا من اللي في بالِك."),
    ("E", "يبقى القمر مش جارنا القريب… ده بعيد!"),
))
HEADER = "كل كواكب المجموعة… تدخل في الفراغ بين الأرض والقمر؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "كل كواكب المجموعة… تدخل في الفراغ بين الأرض والقمر؟ 🪐\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: كل كواكب المجموعة… تدخل في الفراغ بين الأرض والقمر؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("المسافة للقمر كبيرة", "المسافة"), props=[P("1fa90", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("ده مش مصدّقة", "كل"), props=[P("1fa90", w="الكواكب", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ده بعيد", "يبقى"), confetti="يبقى", props=[P("1f315", w="القمر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
