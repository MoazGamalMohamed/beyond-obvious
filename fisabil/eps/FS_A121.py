# -*- coding: utf-8 -*-
"""FS-A121 — الشمس بتخسّر ملايين الأطنان كل لحظة! ☀️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A121", kind="معلومة", title="الشمس بتخسّر ملايين الأطنان كل لحظة! ☀️", hook="الشمس بتخسّر ملايين الأطنان كل لحظة",
          music=_m, credit=_c, lines=lines(
    ("E", "الشمس بتخسّر من وزنها؟ إزاي يعني؟"),
    ("P", "كل لحظة الشمس بتحوّل جزء من مادتها لنور وطاقة."),
    ("P", "اللي بتخسره يوصل لملايين الأطنان في اللحظة الواحدة."),
    ("E", "يعني هي بتصغّر وإحنا مش واخدين بالنا؟"),
    ("P", "بتخفّ آه… لكن عندها وقود يكفّي بلايين السنين كمان."),
    ("E", "يا سلام… ده أكبر ريجيم في الكون!"),
))
HEADER = "الشمس بتخسّر ملايين الأطنان كل لحظة"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الشمس بتخسّر ملايين الأطنان كل لحظة! ☀️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "الشمس بتخسّر ملايين الأطنان كل لحظة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الشمس بتخسّر من", "الشمس"), props=[P("2600_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=380, y=720, size=230, anim="bob"), P("26a1", w="وطاقة", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="لملايين", number=("ملايين", "لملايين", 540, 380, 120), props=[P("2600_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مش واخدين بالنا", "يعني"), props=[P("2600_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ريجيم في الكون", "يا"), confetti="يا", props=[P("2600_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
