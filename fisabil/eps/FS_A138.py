# -*- coding: utf-8 -*-
"""FS-A138 — على كوكب قريب… الشمس ممكن ترجع ورا! 🌅 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A138", kind="معلومة", title="على كوكب قريب… الشمس ممكن ترجع ورا! 🌅", hook="على كوكب قريب… الشمس ممكن ترجع ورا",
          music=_m, credit=_c, lines=lines(
    ("E", "الشمس تطلع وترجع ورا؟! ده كلام؟"),
    ("P", "على عطارد الحكاية غريبة بسبب طريقة لفّه."),
    ("P", "فممكن تشوف الشمس تطلع… تقف… وترجع تاني شويّة."),
    ("E", "ترجع ورا في نص النهار؟! إزاي الكلام ده يحصل؟"),
    ("P", "لفّه حوالين نَفْسه بطيء… ولفّه حوالين الشمس سريع."),
    ("E", "يبقى نهار هناك… أغرب فيلم في الكون!"),
))
HEADER = "على كوكب قريب… الشمس ممكن ترجع ورا"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "على كوكب قريب… الشمس ممكن ترجع ورا! 🌅\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "على كوكب قريب… الشمس ممكن ترجع ورا… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الشمس تطلع وترجع", "الشمس"), props=[P("1f305", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f305", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=540, y=720, size=250, anim="bob")], labels=[("وترجع تاني شويّة", "وترجع", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الكلام ده يحصل", "ترجع"), props=[P("1f305", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=540, y=720, size=250, anim="spin")], labels=[("ولفّه حوالين الشمس سريع", "ولفّه", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("فيلم في الكون", "يبقى"), confetti="يبقى", props=[P("1f305", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
