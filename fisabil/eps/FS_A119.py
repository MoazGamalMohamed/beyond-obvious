# -*- coding: utf-8 -*-
"""FS-A119 — كوكب يومه أطول من سنته… مين هو؟ 🪐 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A119", kind="معلومة", title="كوكب يومه أطول من سنته… مين هو؟ 🪐", hook="كوكب يومه أطول من سنته… مين هو؟",
          music=_m, credit=_c, lines=lines(
    ("E", "يعني إيه كوكب يومه أطول من سنته كلها؟"),
    ("P", "كوكب الزهرة بيلفّ حوالين نَفْسه ببطء شديد أوي."),
    ("P", "فاللفّة حوالين نَفْسه بتاخد وقت أطول من لفّته حوالين الشمس."),
    ("E", "يعني اليوم الواحد هناك أطول من السنة؟"),
    ("P", "بالظبط… تعدّي سنتين قبل ما يخلّص نهار واحد."),
    ("E", "يا نهار… وأنا بشتكي إن اليوم بيعدّي بسرعة!"),
))
HEADER = "كوكب يومه أطول من سنته… مين هو؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "كوكب يومه أطول من سنته… مين هو؟ 🪐\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: كوكب يومه أطول من سنته… مين هو؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("يعني إيه كوكب", "يعني"), props=[P("1fa90", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w="كوكب", x=380, y=720, size=230, anim="spin"), P("1f33c", w="الزهرة", x=720, y=740, size=210, anim="spin")]),
    dict(shot="scene", who="P", bg="space", props=[P("23f3", w="وقت", x=380, y=720, size=230, anim="spin"), P("2600_fe0f", w="الشمس", x=720, y=740, size=210, anim="spin")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("أطول من السنة", "يعني"), props=[P("1f4c6", w="اليوم", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("اليوم بيعدّي بسرعة", "يا"), confetti="يا", props=[P("1f4c6", w="اليوم", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
