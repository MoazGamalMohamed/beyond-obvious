# -*- coding: utf-8 -*-
"""FS-A60 — معلقة واحدة من نجم… توزن قد جبل! ⭐ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A60", kind="معلومة", title="معلقة واحدة من نجم… توزن قد جبل! ⭐", hook="معلقة واحدة من نجم… توزن قد جبل",
          music=_m, credit=_c, lines=lines(
    ("E", "معلقة توزن قد جبل؟ إزاي يعني؟"),
    ("P", "في نجوم ماتت واتضغطت لحد ما بقت قد مدينة… اسمها النجوم النيوترونية."),
    ("P", "معلقة شاي من جوّاها توزن حوالي مليار طن!"),
    ("E", "مليار طن؟! ده أتقل من كل عربيات مصر!"),
    ("P", "لأن الذرات نفسها اتهرست… مفيش أي فراغ جواها."),
    ("E", "يبقى بلاش أقلّب الشاي بالمعلقة دي!"),
))
HEADER = "معلقة واحدة من نجم… توزن قد جبل"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "معلقة واحدة من نجم… توزن قد جبل! ⭐\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "معلقة واحدة من نجم… توزن قد جبل… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("معلقة توزن قد", "معلقة"), props=[P("2b50", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("2b50", w="نجوم", x=380, y=720, size=230, anim="bob"), P("1f3d9_fe0f", w="مدينة", x=720, y=740, size=210, anim="bob")], labels=[("اسمها النجوم النيوترونية", "اسمها", 540, 1180)]),
    dict(shot="scene", who="P", bg="burst2", kick="مليار", number=("مليار طن", "مليار", 830, 470, 96), props=[P("1f944", w="معلقة", x=540, y=430, size=150, anim="bob"), P("1f375", w="شاي", x=540, y=860, size=220, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("عربيات مصر", "مليار"), props=[P("1f697", w="عربيات", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2b50", w=0, x=540, y=720, size=250, anim="bob")], labels=[("مفيش أي فراغ جواها", "مفيش", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الشاي بالمعلقة دي", "يبقى"), confetti="يبقى", props=[P("1f375", w="الشاي", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
