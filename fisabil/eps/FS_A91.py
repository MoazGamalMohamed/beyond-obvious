# -*- coding: utf-8 -*-
"""FS-A91 — جلدك بيرمي آلاف الخلايا كل دقيقة! 🧴 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A91", kind="معلومة", title="جلدك بيرمي آلاف الخلايا كل دقيقة! 🧴", hook="جلدك بيرمي آلاف الخلايا كل دقيقة",
          music=_m, credit=_c, lines=lines(
    ("E", "أنا مش شايفة جلدي بيقشّر خالص!"),
    ("P", "جلدِك بيرمي حوالي تلاتين ألف خلية كل دقيقة!"),
    ("P", "صغيرة لدرجة إنِك مش شايفاها… وبتطلع مكانها جديدة من تحت."),
    ("E", "يعني جلدي بيتجدد لوحده؟"),
    ("P", "كل حوالي شهر… الطبقة اللي برّه بتبقى جديدة خالص."),
    ("E", "يعني كل شهر أنا نسخة جديدة!"),
))
HEADER = "جلدك بيرمي آلاف الخلايا كل دقيقة"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "جلدك بيرمي آلاف الخلايا كل دقيقة! 🧴\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "جلدك بيرمي آلاف الخلايا كل دقيقة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("أنا مش شايفة", "أنا"), props=[P("1f9f4", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="تلاتين", number=("تلاتين", "تلاتين", 540, 380, 120), props=[P("1f9a0", w="خلية", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9f4", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("جلدي بيتجدد لوحده", "يعني"), props=[P("1f9f4", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f9f4", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أنا نسخة جديدة", "يعني"), confetti="يعني", props=[P("1f9f4", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
