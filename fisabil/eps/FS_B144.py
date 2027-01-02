# -*- coding: utf-8 -*-
"""FS-B144 — ليه الورق القديم بيصفّر؟ 📜 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B144", kind="ليه", title="ليه الورق القديم بيصفّر؟ 📜", hook="ليه الورق القديم بيصفّر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الكتاب القديم ورقه بيبقى أصفر… ليه؟"),
    ("P", "الورق مصنوع من خشب… وفيه مادة بتتغيّر مع الوقت."),
    ("P", "الهوا والنور بيكسروا المادة دي… فلونها يميل للأصفر."),
    ("E", "يعني الورق بيكبر في السنّ زيّنا؟"),
    ("P", "بالظبط… كل ما يقدم… يصفرّ أكتر شويّة."),
    ("E", "يبقى الورق الأصفر… بيحكي إنه عاش كتير!"),
))
HEADER = "ليه الورق القديم بيصفّر؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الورق القديم بيصفّر؟ 📜\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الورق القديم بيصفّر؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الكتاب القديم ورقه", "الكتاب"), props=[P("1f4dc", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f342", w="الورق", x=380, y=720, size=230, anim="bob"), P("23f3", w="الوقت", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=380, y=720, size=230, anim="bob"), P("1f4a1", w="والنور", x=720, y=740, size=210, anim="bob")], labels=[("فلونها يميل للأصفر", "فلونها", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("السنّ زيّنا", "يعني"), props=[P("1f342", w="الورق", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4dc", w=0, x=540, y=720, size=250, anim="bob")], labels=[("يصفرّ أكتر شويّة", "يصفرّ", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("إنه عاش كتير", "يبقى"), confetti="يبقى", props=[P("1f342", w="الورق", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
