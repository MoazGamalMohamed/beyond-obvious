# -*- coding: utf-8 -*-
"""FS-A72 — لو تلج القطب الجنوبي داب… مصر هيحصلها إيه؟ 🧊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A72", kind="لو", title="لو تلج القطب الجنوبي داب… مصر هيحصلها إيه؟ 🧊", hook="لو تلج القطب الجنوبي داب… مصر هيحصلها إيه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "التلج ده بعيد عننا خالص… يفرق معانا في إيه؟"),
    ("P", "لو كل تلج القطب الجنوبي داب… البحر هيعلى حوالي ستين متر!"),
    ("E", "ستين متر؟! ده قد عمارة عشرين دور!"),
    ("P", "يعني إسكندرية ومعظم الدلتا هيبقوا تحت المَيَّة."),
    ("P", "الخبر الحلو إن ده بياخد آلاف السنين… مش بكرة."),
    ("E", "طب الحمد لله… لسه عندي وقت أتعلم عوم!"),
))
HEADER = "لو تلج القطب الجنوبي داب… مصر هيحصلها إيه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لو تلج القطب الجنوبي داب… مصر هيحصلها إيه؟ 🧊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: لو تلج القطب الجنوبي داب… مصر هيحصلها إيه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("التلج ده بعيد", "التلج"), props=[P("1f9ca", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="ستين", number=("ستين متر", "ستين", 830, 470, 96), props=[P("2744_fe0f", w="تلج", x=380, y=720, size=230, anim="bob"), P("1f30a", w="البحر", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst2", sticker=("عمارة عشرين دور", "ستين"), props=[P("1f9ca", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f9ca", w=0, x=540, y=720, size=250, anim="bob")], labels=[("مش بكرة", "مش", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وقت أتعلم عوم", "طب"), confetti="طب", props=[P("23f3", w="وقت", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
