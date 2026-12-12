# -*- coding: utf-8 -*-
"""FS-B58 — ليه الغروب أحمر والضهر لأ؟ 🌇 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B58", kind="ليه", title="ليه الغروب أحمر والضهر لأ؟ 🌇", hook="ليه الغروب أحمر والضهر لأ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الشمس الضهر صفرا… ليه وقت الغروب حمرا؟"),
    ("P", "وقت الغروب نور الشمس بيمشي في هوا أكتر بكتير عشان يوصلِك."),
    ("P", "الهوا بيشتت اللون الأزرق ويبعده… واللي يوصل الأحمر والبرتقاني."),
    ("E", "يعني الشمس مش بتغيّر لونها؟"),
    ("P", "لأ… الهوا اللي في السكة هو اللي بيلوّنها."),
    ("E", "يعني الهوا عنده فلتر زي الموبايل!"),
))
HEADER = "ليه الغروب أحمر والضهر لأ؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الغروب أحمر والضهر لأ؟ 🌇\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه الغروب أحمر والضهر لأ؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الشمس الضهر صفرا", "الشمس"), props=[P("1f307", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("23f3", w="وقت", x=380, y=720, size=230, anim="bob"), P("1f307", w="الغروب", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=380, y=720, size=230, anim="bob"), P("1f3a8", w="اللون", x=720, y=740, size=210, anim="bob")], labels=[("واللي يوصل الأحمر والبرتقاني", "واللي", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مش بتغيّر لونها", "يعني"), props=[P("2600_fe0f", w="الشمس", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a8", w="الهوا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("فلتر زي الموبايل", "يعني"), confetti="يعني", props=[P("1f4a8", w="الهوا", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
