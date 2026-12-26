# -*- coding: utf-8 -*-
"""FS-A122 — رائد الفضا بيشوف الشمس بتطلع كام مرة في اليوم؟ 🌅 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A122", kind="معلومة", title="رائد الفضا بيشوف الشمس بتطلع كام مرة في اليوم؟ 🌅", hook="رائد الفضا بيشوف الشمس بتطلع كام مرة في اليوم؟",
          music=_m, credit=_c, lines=lines(
    ("E", "رائد الفضا في المحطة بيشوف الشروق زيّنا؟"),
    ("P", "لأ… المحطة بتلفّ حوالين الأرض بسرعة رهيبة."),
    ("P", "فبيشوف الشمس بتطلع وتغرب كل شويّة طول اليوم."),
    ("E", "يعني الشروق والغروب بيتكرّروا عليه كتير؟"),
    ("P", "بالظبط… نهار وليل بيعدّوا عليه مرّات كتير كل يوم."),
    ("E", "يا خبر… ده يومه مليان صباح الخير!"),
))
HEADER = "رائد الفضا بيشوف الشمس بتطلع كام مرة في اليوم؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "رائد الفضا بيشوف الشمس بتطلع كام مرة في اليوم؟ 🌅\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: رائد الفضا بيشوف الشمس بتطلع كام مرة في اليوم؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("رائد الفضا في", "رائد"), props=[P("1f305", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="spin")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بيتكرّروا عليه كتير", "يعني"), props=[P("1f307", w="والغروب", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="مرات", number=("مرّات", "مرات", 540, 380, 120), props=[P("1f4c6", w="يوم", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مليان صباح الخير", "يا"), confetti="يا", props=[P("1f305", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
