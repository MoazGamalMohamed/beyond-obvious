# -*- coding: utf-8 -*-
"""FS-B65 — ليه البسكوت بيطري والعيش بينشف؟ 🍪 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B65", kind="ليه", title="ليه البسكوت بيطري والعيش بينشف؟ 🍪", hook="ليه البسكوت بيطري والعيش بينشف؟",
          music=_m, credit=_c, lines=lines(
    ("E", "سبت البسكوت والعيش برّه… البسكوت طري والعيش ناشف! ليه؟"),
    ("P", "الرطوبة بتروح دايمًا من الحاجة المبلولة للحاجة الناشفة."),
    ("P", "العيش فيه مَيَّة كتير… فبيخسرها للهوا وينشف."),
    ("P", "والبسكوت ناشف… فبيسحب رطوبة من الهوا ويطري."),
    ("E", "يعني الاتنين رايحين لنص السكة؟"),
    ("E", "خلاص… هقفل على كل واحد في علبة لوحده!"),
))
HEADER = "ليه البسكوت بيطري والعيش بينشف؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه البسكوت بيطري والعيش بينشف؟ 🍪\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه البسكوت بيطري والعيش بينشف؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("سبت البسكوت والعيش", "سبت"), props=[P("1f36a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f36a", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="مية", number=("مَيَّة", "مية", 830, 470, 96), props=[P("1f35e", w="العيش", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="مية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f36a", w="والبسكوت", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="الهوا", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("رايحين لنص السكة", "يعني"), props=[P("1f36a", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("علبة لوحده", "خلاص"), confetti="خلاص", props=[P("1f36a", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
