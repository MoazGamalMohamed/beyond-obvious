# -*- coding: utf-8 -*-
"""FS-B78 — ليه القطة بتحب الكراتين؟ 📦 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B78", kind="ليه", title="ليه القطة بتحب الكراتين؟ 📦", hook="ليه القطة بتحب الكراتين؟",
          music=_m, credit=_c, lines=lines(
    ("E", "جبتلها سرير غالي… وقعدت في الكرتونة!"),
    ("P", "القطة بتحس بأمان في الأماكن المقفولة… محدش يقدر يفاجئها."),
    ("P", "ودراسة لقت إن القطط اللي معاها كراتين بتهدى أسرع في المكان الجديد."),
    ("E", "يعني الكرتونة بيتها؟"),
    ("P", "والكرتونة كمان بتحفظ الدفا… والقطط بتحب الدفا."),
    ("E", "خلاص… هشتري كراتين وأرمي السرير!"),
))
HEADER = "ليه القطة بتحب الكراتين؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه القطة بتحب الكراتين؟ 📦\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "خمّن الأول: ليه القطة بتحب الكراتين؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("جبتلها سرير غالي", "جبتلها"), props=[P("1f4e6", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f408", w="القطة", x=380, y=720, size=250, anim="pulse")], labels=[("محدش يقدر يفاجئها", "محدش", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4e6", w="كراتين", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("يعني الكرتونة بيتها", "يعني"), props=[P("1f4e6", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4e6", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("والقطط بتحب الدفا", "والقطط", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("كراتين وأرمي السرير", "خلاص…"), confetti="خلاص…", props=[P("1f4e6", w="كراتين", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
