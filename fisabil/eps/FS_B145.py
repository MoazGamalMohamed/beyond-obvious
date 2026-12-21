# -*- coding: utf-8 -*-
"""FS-B145 — ليه القمر بيمشي معاك والعربية ماشية؟ 🌙 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B145", kind="ليه", title="ليه القمر بيمشي معاك والعربية ماشية؟ 🌙", hook="ليه القمر بيمشي معاك والعربية ماشية؟",
          music=_m, credit=_c, lines=lines(
    ("E", "العربية ماشية… والقمر ماشي معايا مش سايبني! ليه؟"),
    ("P", "القمر بعيد عنّا بعيد أوي في السما."),
    ("P", "الحاجات القريبة بتعدّي بسرعة… لكن هو بعيد فمكانه مابيتغيّرش."),
    ("E", "يعني هو واقف… وأنا اللي حاسّة إنه ماشي؟"),
    ("P", "بالظبط… كل اللي قريب بيفوت… وهو ثابت في مكانه."),
    ("E", "يبقى القمر… بيوصّلني البيت كل ليلة!"),
))
HEADER = "ليه القمر بيمشي معاك والعربية ماشية؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه القمر بيمشي معاك والعربية ماشية؟ 🌙\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه القمر بيمشي معاك والعربية ماشية؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("العربية ماشية", "العربية"), props=[P("1f319", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f319", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("حاسّة إنه ماشي", "يعني"), props=[P("1f319", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f319", w=0, x=540, y=720, size=250, anim="bob")], labels=[("وهو ثابت في مكانه", "وهو", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("البيت كل ليلة", "يبقى"), confetti="يبقى", props=[P("1f315", w="القمر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
