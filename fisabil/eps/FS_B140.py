# -*- coding: utf-8 -*-
"""FS-B140 — ليه الهيليوم بيخلّي صوتك رفيّع؟ 🎈 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B140", kind="ليه", title="ليه الهيليوم بيخلّي صوتك رفيّع؟ 🎈", hook="ليه الهيليوم بيخلّي صوتك رفيّع؟",
          music=_m, credit=_c, lines=lines(
    ("E", "شمّيت هوا البالونة… صوتي بقى زيّ الكرتون! ليه؟"),
    ("P", "الهيليوم غاز خفيف أخفّ من الهوا بكتير."),
    ("P", "فالصوت بيمشي فيه أسرع… فنغماتك تطلع أرفع."),
    ("E", "يعني الغاز هو اللي غيّر صوتي؟"),
    ("P", "بالظبط… صوتك زيّ ما هو… بس ماشي في غاز خفيف."),
    ("E", "يبقى البالونة… بتدبلج صوتي كرتون!"),
))
HEADER = "ليه الهيليوم بيخلّي صوتك رفيّع؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الهيليوم بيخلّي صوتك رفيّع؟ 🎈\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه الهيليوم بيخلّي صوتك رفيّع؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("شمّيت هوا البالونة", "شمّيت"), props=[P("1f388", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4a8", w="الهوا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f50a", w="فالصوت", x=540, y=720, size=250, anim="bob")], labels=[("فنغماتك تطلع أرفع", "فنغماتك", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("اللي غيّر صوتي", "يعني"), props=[P("1f388", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f388", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بتدبلج صوتي كرتون", "يبقى"), confetti="يبقى", props=[P("1f388", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
