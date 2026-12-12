# -*- coding: utf-8 -*-
"""FS-A66 — رواد الفضاء بيشوفوا الشمس تطلع ١٦ مرة في اليوم 🌅 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A66", kind="معلومة", title="رواد الفضاء بيشوفوا الشمس تطلع ١٦ مرة في اليوم 🌅", hook="رواد الفضاء بيشوفوا الشمس تطلع ١٦ مرة في اليوم",
          music=_m, credit=_c, lines=lines(
    ("E", "يعني إيه تشوف الشروق ستاشر مرة؟"),
    ("P", "محطة الفضاء بتلف حوالين الأرض كل ساعة ونص تقريبًا."),
    ("P", "فكل لفة فيها شروق وغروب."),
    ("E", "يعني ستاشر شروق في يوم واحد؟!"),
    ("P", "عشان كده بيناموا بمواعيد ثابتة… مش على الشمس."),
    ("E", "وأنا اللي بزعل لما الصبح يطلع مرة واحدة!"),
))
HEADER = "رواد الفضاء بيشوفوا الشمس تطلع ١٦ مرة في اليوم"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "رواد الفضاء بيشوفوا الشمس تطلع ١٦ مرة في اليوم 🌅\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "رواد الفضاء بيشوفوا الشمس تطلع ١٦ مرة في اليوم… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("يعني إيه تشوف", "يعني"), props=[P("1f305", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="ونص", number=("ونص", "ونص", 830, 470, 96), props=[P("1f680", w="الفضاء", x=380, y=720, size=230, anim="spin"), P("1f30d", w="الأرض", x=720, y=740, size=210, anim="spin")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f307", w="وغروب", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("يوم واحد", "يعني"), props=[P("1f4c6", w="يوم", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=540, y=720, size=250, anim="bob")], labels=[("مش على الشمس", "مش", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("يطلع مرة واحدة", "وأنا"), confetti="وأنا", props=[P("1f305", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
