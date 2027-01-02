# -*- coding: utf-8 -*-
"""FS-A134 — الصوت بيمشي أسرع في المَيَّة ولا في الهوا؟ 🌊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A134", kind="معلومة", title="الصوت بيمشي أسرع في المَيَّة ولا في الهوا؟ 🌊", hook="الصوت بيمشي أسرع في المَيَّة ولا في الهوا؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أكيد الصوت أسرع في الهوا… إحنا بنسمع فيه!"),
    ("P", "العكس… المَيَّة متماسكة أكتر من الهوا بكتير."),
    ("P", "فالصوت بيعدّي فيها أسرع من الهوا بأربع مرّات."),
    ("E", "يعني تحت المَيَّة الصوت بيطير؟!"),
    ("P", "بالظبط… عشان كده الحيتان بتسمع بعضها من بعيد."),
    ("E", "يبقى البحر مليان مكالمات… وإحنا مش سامعين!"),
))
HEADER = "الصوت بيمشي أسرع في المَيَّة ولا في الهوا؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الصوت بيمشي أسرع في المَيَّة ولا في الهوا؟ 🌊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: الصوت بيمشي أسرع في المَيَّة ولا في الهوا؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("أكيد الصوت أسرع", "أكيد"), props=[P("1f30a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f4a7", w="المية", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="الهوا", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=380, y=720, size=230, anim="bob"), P("1f50a", w="فالصوت", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("المَيَّة الصوت بيطير", "يعني"), props=[P("1f4a7", w="المية", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f40b", w="الحيتان", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وإحنا مش سامعين", "يبقى"), confetti="يبقى", props=[P("1f30a", w="البحر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
