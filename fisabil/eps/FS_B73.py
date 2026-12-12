# -*- coding: utf-8 -*-
"""FS-B73 — ليه مينفعش تعطس وعينك مفتوحة؟ 🤧 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B73", kind="ليه", title="ليه مينفعش تعطس وعينك مفتوحة؟ 🤧", hook="ليه مينفعش تعطس وعينك مفتوحة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "جربت أعطس وعيني مفتوحة… ماقدرتش!"),
    ("P", "ده رد فعل أوتوماتيك… المخ بيقفل عينِك من غير ما تختاري."),
    ("E", "عشان عيني ماتطلعش برّه؟"),
    ("P", "دي إشاعة… عينِك مش هتطلع. العلماء شايفين إنها حماية من اللي بيطير."),
    ("P", "وفي ناس قليلين بيعطسوا وعينهم مفتوحة… ومابيحصلّهمش حاجة."),
    ("E", "خلاص… مش هجرّب تاني!"),
))
HEADER = "ليه مينفعش تعطس وعينك مفتوحة؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه مينفعش تعطس وعينك مفتوحة؟ 🤧\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه مينفعش تعطس وعينك مفتوحة؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("جربت أعطس وعيني", "جربت"), props=[P("1f927", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f9e0", w="المخ", x=380, y=720, size=230, anim="bob"), P("1f441_fe0f", w="عينك", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("عيني ماتطلعش برّه", "عشان"), props=[P("1f927", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f441_fe0f", w="عينك", x=380, y=720, size=230, anim="fly"), P("1f52c", w="العلماء", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f465", w="ناس", x=540, y=720, size=250, anim="bob")], labels=[("ومابيحصلّهمش حاجة", "ومابيحصلّهمش", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مش هجرّب تاني", "خلاص"), confetti="خلاص", props=[P("1f927", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
