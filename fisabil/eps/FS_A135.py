# -*- coding: utf-8 -*-
"""FS-A135 — أكبر صحرا في الدنيا… مكانها هيصدمك! 🏜️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A135", kind="معلومة", title="أكبر صحرا في الدنيا… مكانها هيصدمك! 🏜️", hook="أكبر صحرا في الدنيا… مكانها هيصدمك",
          music=_m, credit=_c, lines=lines(
    ("E", "أكبر صحرا أكيد مليانة رمل وحرّ… صح؟"),
    ("P", "الصحرا مش شرط رمل… الشرط إنها ناشفة ومفيش مطر."),
    ("P", "فأكبر صحرا في الدنيا مغطّية بالتلج… في القطب الجنوبي."),
    ("E", "صحرا من تلج؟! إزاي بقى؟"),
    ("P", "مفيش مطر هناك خالص… فبتتحسب أكبر صحرا."),
    ("E", "يبقى أبرد مكان… هو أكبر صحرا!"),
))
HEADER = "أكبر صحرا في الدنيا… مكانها هيصدمك"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "أكبر صحرا في الدنيا… مكانها هيصدمك! 🏜️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "أكبر صحرا في الدنيا… مكانها هيصدمك… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("أكبر صحرا أكيد", "أكبر"), props=[P("1f3dc_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f3dc_fe0f", w="الصحرا", x=380, y=720, size=230, anim="bob"), P("1f327_fe0f", w="مطر", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f3dc_fe0f", w="صحرا", x=380, y=720, size=230, anim="bob"), P("2744_fe0f", w="بالتلج", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("تلج إزاي بقى", "صحرا"), props=[P("1f3dc_fe0f", w="صحرا", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f327_fe0f", w="مطر", x=380, y=720, size=230, anim="bob"), P("1f3dc_fe0f", w="صحرا", x=720, y=740, size=210, anim="bob")], labels=[("فبتتحسب أكبر صحرا", "فبتتحسب", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("هو أكبر صحرا", "يبقى"), confetti="يبقى", props=[P("1f3dc_fe0f", w="صحرا", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
