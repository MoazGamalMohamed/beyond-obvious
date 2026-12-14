# -*- coding: utf-8 -*-
"""FS-B59 — ليه التلج أبيض والمَيَّة شفافة؟ ❄️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B59", kind="ليه", title="ليه التلج أبيض والمَيَّة شفافة؟ ❄️", hook="ليه التلج أبيض والمَيَّة شفافة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "التلج ده مَيَّة… ليه أبيض مش شفاف؟"),
    ("P", "التلج اللي بينزل من السما بلورات صغيرة كتير أوي… وبينها هوا."),
    ("P", "كل بلورة بتكسر النور وتبعته في اتجاه… فكل الألوان بترجع لعينِك."),
    ("E", "وكل الألوان مع بعض تبقى أبيض!"),
    ("P", "بالظبط… نفس السبب اللي بيخلي الرغوة بيضا."),
    ("E", "يعني التلج ده مَيَّة عاملة رغوة!"),
))
HEADER = "ليه التلج أبيض والمَيَّة شفافة؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه التلج أبيض والمَيَّة شفافة؟ ❄️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه التلج أبيض والمَيَّة شفافة؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("التلج ده مَيَّة", "التلج"), props=[P("2744_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("2744_fe0f", w="التلج", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="هوا", x=720, y=740, size=210, anim="bob")], labels=[("وبينها هوا", "وبينها", 540, 1180)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f308", w="الألوان", x=380, y=720, size=230, anim="bob"), P("1f4a1", w="النور", x=720, y=740, size=210, anim="bob")], labels=[("فكل الألوان بترجع لعينِك", "فكل", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("بعض تبقى أبيض", "وكل"), props=[P("1f308", w="الألوان", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a8", w="نفس", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مَيَّة عاملة رغوة", "يعني"), confetti="يعني", props=[P("2744_fe0f", w="التلج", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
