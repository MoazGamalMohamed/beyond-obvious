# -*- coding: utf-8 -*-
"""FS-B90 — ليه الحديد بيصدّي؟ 🔩 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B90", kind="ليه", title="ليه الحديد بيصدّي؟ 🔩", hook="ليه الحديد بيصدّي؟",
          music=_m, credit=_c, lines=lines(
    ("E", "سبت مسمار في البلكونة… لونه بقى بني!"),
    ("P", "الحديد بيتفاعل مع الأكسجين والرطوبة اللي في الهوا."),
    ("P", "وبيتعمل عليه صدا… طبقة بنية بتقشّر، وتكشف حديد جديد يصدّي."),
    ("E", "يعني الصدا بياكل الحديد حتة حتة؟"),
    ("P", "بالظبط… وعشان كده بيدهنوه بوية، أو بيغطّوه بمعدن تاني."),
    ("E", "يعني المسمار محتاج كريم هو كمان!"),
))
HEADER = "ليه الحديد بيصدّي؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الحديد بيصدّي؟ 🔩\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه الحديد بيصدّي؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("سبت مسمار في", "سبت"), props=[P("1f529", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f529", w="الحديد", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="الهوا", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f529", w="حديد", x=540, y=720, size=250, anim="bob")], labels=[("وتكشف حديد جديد يصدّي", "وتكشف", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الحديد حتة حتة", "يعني"), props=[P("1f529", w="الحديد", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f529", w=0, x=540, y=720, size=250, anim="bob")], labels=[("أو بيغطّوه بمعدن تاني", "أو", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("كريم هو كمان", "يعني"), confetti="يعني", props=[P("1f529", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
