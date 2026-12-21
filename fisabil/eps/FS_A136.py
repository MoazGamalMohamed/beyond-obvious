# -*- coding: utf-8 -*-
"""FS-A136 — فيه مكان في الدنيا… مشفش مطر من قرون! ☀️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A136", kind="معلومة", title="فيه مكان في الدنيا… مشفش مطر من قرون! ☀️", hook="فيه مكان في الدنيا… مشفش مطر من قرون",
          music=_m, credit=_c, lines=lines(
    ("E", "فيه مكان ماشافش مطر من قرون؟ مستحيل!"),
    ("P", "فيه صحرا في أمريكا الجنوبية ناشفة أوي."),
    ("P", "فيه أجزاء منها فضلت قرون من غير نقطة مطر واحدة."),
    ("E", "قرون من غير مطر؟! إزاي فيه كائنات عايشة؟"),
    ("P", "العلما بيدرسوها عشان أرضها شبه كواكب تانية."),
    ("E", "يبقى أقرب كوكب غريب… على الأرض!"),
))
HEADER = "فيه مكان في الدنيا… مشفش مطر من قرون"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "فيه مكان في الدنيا… مشفش مطر من قرون! ☀️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "فيه مكان في الدنيا… مشفش مطر من قرون… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("فيه مكان ماشافش", "فيه"), props=[P("2600_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f3dc_fe0f", w="صحرا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f327_fe0f", w="مطر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("فيه كائنات عايشة", "قرون"), props=[P("1f327_fe0f", w="مطر", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الأرض", "يبقى"), confetti="يبقى", props=[P("1fa90", w="كوكب", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
