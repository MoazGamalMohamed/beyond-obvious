# -*- coding: utf-8 -*-
"""FS-A92 — البيبي عنده عضم أكتر منك! 👶 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A92", kind="معلومة", title="البيبي عنده عضم أكتر منك! 👶", hook="البيبي عنده عضم أكتر منك",
          music=_m, credit=_c, lines=lines(
    ("E", "البيبي صغير… أكيد عضمه أقل!"),
    ("P", "بالعكس! البيبي بيتولد بحوالي تلتمية عضمة."),
    ("P", "وإنتِ عندِك مِيتين وستة بس."),
    ("E", "والباقي راح فين؟!"),
    ("P", "مراحش… عضم كتير بيلزق في بعض وإحنا بنكبر، زي عضم الجمجمة."),
    ("E", "يعني أنا كنت أكتر… وبعدين اتلمّيت!"),
))
HEADER = "البيبي عنده عضم أكتر منك"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "البيبي عنده عضم أكتر منك! 👶\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "البيبي عنده عضم أكتر منك… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("البيبي صغير", "البيبي"), props=[P("1f476", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="تلتمية", number=("تلتمية", "تلتمية", 830, 470, 96), props=[P("1f476", w="البيبي", x=380, y=720, size=230, anim="bob"), P("1f9b4", w="عضمة", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f476", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("والباقي راح فين", "والباقي"), props=[P("1f476", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f9b4", w="عضم", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وبعدين اتلمّيت", "يعني"), confetti="يعني", props=[P("1f476", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
