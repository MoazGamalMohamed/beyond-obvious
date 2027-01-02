# -*- coding: utf-8 -*-
"""FS-U29 — التمساح مايقدرش يطلّع لسانه! 🐊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-U29", kind="معلومة", title="التمساح مايقدرش يطلّع لسانه! 🐊", hook="التمساح مايقدرش يطلّع لسانه",
          music=_m, credit=_c, lines=lines(
    ("P", "التمساح لسانه ملزوق في قاع بُقّه… مايقدرش يطلّعه بَرّه."),
    ("E", "يعني مهما فتح بُقّه… لسانه ثابت مكانه؟!"),
))
HEADER = "التمساح مايقدرش يطلّع لسانه"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "التمساح مايقدرش يطلّع لسانه! 🐊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "التمساح مايقدرش يطلّع لسانه… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("التمساح لسانه ملزوق", "التمساح"), props=[P("1f40a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("لسانه ثابت مكانه", "يعني"), confetti="يعني", props=[P("1f40a", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
