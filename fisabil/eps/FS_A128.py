# -*- coding: utf-8 -*-
"""FS-A128 — ريشة وشاكوش يقعوا سوا على القمر؟ 🪶 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A128", kind="معلومة", title="ريشة وشاكوش يقعوا سوا على القمر؟ 🪶", hook="ريشة وشاكوش يقعوا سوا على القمر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الشاكوش أكيد هيقع قبل الريشة… ده منطقي!"),
    ("P", "على الأرض آه… عشان الهوا بيعطّل الريشة."),
    ("P", "لكن على القمر مفيش هوا يعطّل أي حاجة."),
    ("E", "يعني الاتنين هيوصلوا الأرض في نَفْس الوقت؟"),
    ("P", "سوا بالظبط… جرّبها رائد فضا وشُفنا بعينينا."),
    ("E", "يا نهار… الهوا هو اللي بيغشّنا!"),
))
HEADER = "ريشة وشاكوش يقعوا سوا على القمر؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ريشة وشاكوش يقعوا سوا على القمر؟ 🪶\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ريشة وشاكوش يقعوا سوا على القمر؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("الشاكوش أكيد هيقع", "الشاكوش"), props=[P("1fab6", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="الهوا", x=720, y=740, size=210, anim="bob")], labels=[("عشان الهوا بيعطّل الريشة", "عشان", 540, 1180)]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="هوا", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("نَفْس الوقت", "يعني"), props=[P("1f30d", w="الأرض", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fab6", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("هو اللي بيغشّنا", "يا"), confetti="يا", props=[P("1f4a8", w="الهوا", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
