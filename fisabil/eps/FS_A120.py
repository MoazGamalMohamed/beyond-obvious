# -*- coding: utf-8 -*-
"""FS-A120 — النور اللي شايفه من الشمس… عمره كام؟ ☀️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A120", kind="معلومة", title="النور اللي شايفه من الشمس… عمره كام؟ ☀️", hook="النور اللي شايفه من الشمس… عمره كام؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الضوء بيوصلنا من الشمس في دقايق معدودة… مش كده؟"),
    ("P", "من بَرّه آه… لكن جوّه الشمس الحكاية مختلفة."),
    ("P", "النور بياخد آلاف السنين عشان يطلع من قلب الشمس لبَرّه."),
    ("E", "يعني النور اللي قدّامي ده قديم أوي؟"),
    ("P", "أقدم من الأهرامات بكتير… اتولد في القلب من زمان."),
    ("E", "يبقى أنا قاعدة أتشمّس بنور عتيق!"),
))
HEADER = "النور اللي شايفه من الشمس… عمره كام؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "النور اللي شايفه من الشمس… عمره كام؟ ☀️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: النور اللي شايفه من الشمس… عمره كام؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الضوء بيوصلنا من", "الضوء"), props=[P("2600_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=540, y=720, size=250, anim="spin")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=380, y=720, size=230, anim="bob"), P("1f4a1", w="النور", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ده قديم أوي", "يعني"), props=[P("1f4a1", w="النور", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f3db_fe0f", w="الأهرامات", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أتشمّس بنور عتيق", "يبقى"), confetti="يبقى", props=[P("1f4a1", w="بنور", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
