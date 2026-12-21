# -*- coding: utf-8 -*-
"""FS-A133 — لو جمعنا الدهب اللي في قلب الأرض… يعمل إيه؟ 🥇 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A133", kind="لو", title="لو جمعنا الدهب اللي في قلب الأرض… يعمل إيه؟ 🥇", hook="لو جمعنا الدهب اللي في قلب الأرض… يعمل إيه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "فيه دهب جوّه الأرض؟ وكتير كمان؟"),
    ("P", "معظم دهب الأرض غطس لتحت وهي بتتكوّن."),
    ("P", "اللي في القلب يكفّي يغطّي الكوكب كله بطبقة دهب."),
    ("E", "يغطّي الأرض كلها دهب؟! ليه مش بنجيبه؟"),
    ("P", "بعيد أوي تحت… وسخن لدرجة مانقدرش نوصله."),
    ("E", "يبقى أغنى كنز في الدنيا… تحت رجلينا!"),
))
HEADER = "لو جمعنا الدهب اللي في قلب الأرض… يعمل إيه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لو جمعنا الدهب اللي في قلب الأرض… يعمل إيه؟ 🥇\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: لو جمعنا الدهب اللي في قلب الأرض… يعمل إيه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("فيه دهب جوّه", "فيه"), props=[P("1f947", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w="الكوكب", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ليه مش بنجيبه", "يغطّي"), props=[P("1f30d", w="الأرض", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f525", w="وسخن", x=540, y=720, size=250, anim="bob")], labels=[("وسخن لدرجة مانقدرش نوصله", "وسخن", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("تحت رجلينا", "يبقى"), confetti="يبقى", props=[P("1f947", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
