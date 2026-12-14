# -*- coding: utf-8 -*-
"""FS-A96 — قضاعة البحر بتمسك إيد بعض وهي نايمة! 🦦 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A96", kind="معلومة", title="قضاعة البحر بتمسك إيد بعض وهي نايمة! 🦦", hook="قضاعة البحر بتمسك إيد بعض وهي نايمة",
          music=_m, credit=_c, lines=lines(
    ("E", "قضاعة؟ ده حيوان ولا أكلة؟"),
    ("P", "حيوان بحري صغير… بينام عايم على ضهره فوق المَيَّة."),
    ("P", "وعشان التيار مايبعدهمش… بيمسكوا إيد بعض وهما نايمين!"),
    ("E", "لأ ده كتير على قلبي!"),
    ("P", "وبيلفّوا نفسهم في نبات البحر كمان… عشان يفضلوا ثابتين."),
    ("E", "ده نوم أنضف من نومي أنا في السرير!"),
))
HEADER = "قضاعة البحر بتمسك إيد بعض وهي نايمة"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "قضاعة البحر بتمسك إيد بعض وهي نايمة! 🦦\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "قضاعة البحر بتمسك إيد بعض وهي نايمة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("قضاعة", "قضاعة"), props=[P("1f9a6", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f98a", w="حيوان", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9a6", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("كتير على قلبي", "لأ"), props=[P("1f9a6", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f331", w="نبات", x=380, y=720, size=230, anim="spin"), P("1f30a", w="البحر", x=720, y=740, size=210, anim="spin")], labels=[("عشان يفضلوا ثابتين", "عشان", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أنا في السرير", "ده"), confetti="ده", props=[P("1f634", w="نوم", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
