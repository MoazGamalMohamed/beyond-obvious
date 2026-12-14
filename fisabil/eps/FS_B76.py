# -*- coding: utf-8 -*-
"""FS-B76 — ليه الناموس بيقرصك إنت بالذات؟ 🦟 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B76", kind="ليه", title="ليه الناموس بيقرصك إنت بالذات؟ 🦟", hook="ليه الناموس بيقرصك إنت بالذات؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الناموس بيسيب الكل ويقرصني أنا!"),
    ("P", "الناموس بيدوّر عليكِ بالريحة… النَّفَس اللي بتطلّعيه وريحة جلدِك."),
    ("P", "وكل جلد فيه بكتيريا مختلفة… بتعمل ريحة بتجذب الناموس أكتر."),
    ("E", "يعني ريحتي حلوة للناموس؟"),
    ("P", "للأسف آه… واللي بيعرقوا أكتر أو جسمهم أسخن بيتقرصوا أكتر."),
    ("E", "طيب… أنا هقعد جنب أخويا الصيف ده!"),
))
HEADER = "ليه الناموس بيقرصك إنت بالذات؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الناموس بيقرصك إنت بالذات؟ 🦟\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الناموس بيقرصك إنت بالذات؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("الناموس بيسيب الكل", "الناموس"), props=[P("1f99f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f99f", w="الناموس", x=380, y=720, size=230, anim="spin"), P("1f4a8", w="النفس", x=720, y=740, size=210, anim="spin")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9b4", w="جلد", x=380, y=720, size=230, anim="spin"), P("1f99f", w="الناموس", x=720, y=740, size=210, anim="spin")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ريحتي حلوة للناموس", "يعني"), props=[P("1f99f", w="للناموس", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f99f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أخويا الصيف ده", "طيب"), confetti="طيب", props=[P("1f99f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
