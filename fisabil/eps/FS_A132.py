# -*- coding: utf-8 -*-
"""FS-A132 — القمر بيبعد عنّا كل سنة… تفتكر هيوصل لفين؟ 🌙 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A132", kind="معلومة", title="القمر بيبعد عنّا كل سنة… تفتكر هيوصل لفين؟ 🌙", hook="القمر بيبعد عنّا كل سنة… تفتكر هيوصل لفين؟",
          music=_m, credit=_c, lines=lines(
    ("E", "القمر ثابت مكانه من زمان… مش كده؟"),
    ("P", "لأ… القمر بيبعد عنّا شويّة صغيّرة كل سنة."),
    ("P", "زمان كان أقرب بكتير… وكان شكله في السما أكبر."),
    ("E", "يعني هيسيبنا ويمشي في الآخر؟"),
    ("P", "هيفضل يبعد ببطء… بس مش هيسيبنا قريب."),
    ("E", "يا قمر… متبعدش… إنت جميل من هنا!"),
))
HEADER = "القمر بيبعد عنّا كل سنة… تفتكر هيوصل لفين؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "القمر بيبعد عنّا كل سنة… تفتكر هيوصل لفين؟ 🌙\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: القمر بيبعد عنّا كل سنة… تفتكر هيوصل لفين؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("القمر ثابت مكانه", "القمر"), props=[P("1f319", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f319", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ويمشي في الآخر", "يعني"), props=[P("1f319", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f319", w=0, x=540, y=720, size=250, anim="bob")], labels=[("بس مش هيسيبنا قريب", "بس", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("جميل من هنا", "يا"), confetti="يا", props=[P("1f315", w="قمر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
