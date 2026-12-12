# -*- coding: utf-8 -*-
"""FS-A95 — الغراب بيفتكر وشك… وبيقول لصحابه! 🐦‍⬛ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A95", kind="معلومة", title="الغراب بيفتكر وشك… وبيقول لصحابه! 🐦‍⬛", hook="الغراب بيفتكر وشك… وبيقول لصحابه! 🐦‍",
          music=_m, credit=_c, lines=lines(
    ("E", "الغراب ده بيبصلي كده ليه؟"),
    ("P", "الغربان بتفتكر وشوش الناس اللي ضايقوها… لسنين!"),
    ("P", "في تجربة… علماء لبسوا قناع ومسكوا غربان، وبعدين سابوهم."),
    ("P", "بعدها الغربان كانت بتزعّق لأي حد لابس القناع ده… حتى الغربان اللي ماشافتهوش!"),
    ("E", "يعني الغراب بيعمل قايمة سودا؟"),
    ("E", "خلاص… أنا هسلّم على الغراب كل يوم!"),
))
HEADER = "الغراب بيفتكر وشك… وبيقول لصحابه! 🐦‍"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الغراب بيفتكر وشك… وبيقول لصحابه! 🐦‍ ⬛\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #مطبخ #كيميا"
PIN = "الغراب بيفتكر وشك… وبيقول لصحابه! 🐦‍… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الغراب ده بيبصلي", "الغراب"), props=[P("2b1b", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f426", w="الغربان", x=380, y=720, size=230, anim="bob"), P("1f465", w="الناس", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f52c", w="علماء", x=380, y=720, size=230, anim="bob"), P("1f426", w="غربان", x=720, y=740, size=210, anim="bob")], labels=[("وبعدين سابوهم", "وبعدين", 540, 1180)]),
    dict(shot="scene", who="P", bg="space", props=[P("1f426", w="الغربان", x=540, y=720, size=250, anim="bob")], labels=[("حتى الغربان اللي ماشافتهوش", "حتى", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("بيعمل قايمة سودا", "يعني"), props=[P("1f426", w="الغراب", x=820, y=560, size=200, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الغراب كل يوم", "خلاص"), confetti="خلاص", props=[P("1f426", w="الغراب", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
