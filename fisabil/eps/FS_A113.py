# -*- coding: utf-8 -*-
"""FS-A113 — آثار رجل الإنسان على القمر… هتفضل ملايين السنين! 👣 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A113", kind="معلومة", title="آثار رجل الإنسان على القمر… هتفضل ملايين السنين! 👣", hook="آثار رجل الإنسان على القمر… هتفضل ملايين السنين",
          music=_m, credit=_c, lines=lines(
    ("E", "لما الرواد مشيوا على القمر… آثارهم اتمسحت؟"),
    ("P", "لأ! القمر مفيهوش هوا ولا مطر يمسحها."),
    ("P", "يعني الآثار دي ممكن تفضل زي ما هي ملايين السنين."),
    ("E", "محدش يقدر يبوّظها خالص؟"),
    ("P", "الحاجة الوحيدة صخور صغيرة بتخبط القمر من الفضاء… وده بطيء جدًا."),
    ("E", "يبقى أول ما أروح… هكتب اسمي!"),
))
HEADER = "آثار رجل الإنسان على القمر… هتفضل ملايين السنين"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "آثار رجل الإنسان على القمر… هتفضل ملايين السنين! 👣\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "آثار رجل الإنسان على القمر… هتفضل ملايين السنين… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("لما الرواد مشيوا", "لما"), props=[P("1f463", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="هوا", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="ملايين", number=("ملايين السنين", "ملايين", 540, 380, 120), props=[P("1f463", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("يقدر يبوّظها خالص", "محدش"), props=[P("1f463", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=380, y=720, size=230, anim="bob"), P("1f680", w="الفضاء", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("هكتب اسمي", "يبقى"), confetti="يبقى", props=[P("1f463", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
