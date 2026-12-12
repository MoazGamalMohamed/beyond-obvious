# -*- coding: utf-8 -*-
"""FS-B60 — ليه العيش بيقدد في التلاجة أسرع؟ 🍞 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B60", kind="ليه", title="ليه العيش بيقدد في التلاجة أسرع؟ 🍞", hook="ليه العيش بيقدد في التلاجة أسرع؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بحط العيش في التلاجة عشان مايبوظش… بيطلع ناشف!"),
    ("P", "النشا اللي في العيش بيرجع يترص ويطرد المَيَّة لما يبرد."),
    ("P", "والتلاجة بتسرّع ده… أسرع من برّه بكتير."),
    ("E", "أمال أحفظه إزاي؟"),
    ("P", "في الفريزر… البرد الشديد بيوقف ده خالص، وسخّنيه لما تحتاجيه."),
    ("E", "يعني الفريزر صاحب العيش… والتلاجة عدوته!"),
))
HEADER = "ليه العيش بيقدد في التلاجة أسرع؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه العيش بيقدد في التلاجة أسرع؟ 🍞\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه العيش بيقدد في التلاجة أسرع؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بحط العيش في", "بحط"), props=[P("1f35e", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f35e", w="العيش", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f35e", w=0, x=540, y=720, size=250, anim="bob")], labels=[("أسرع من برّه بكتير", "أسرع", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("أمال أحفظه إزاي", "أمال"), props=[P("1f35e", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f35e", w=0, x=540, y=720, size=250, anim="bob")], labels=[("وسخّنيه لما تحتاجيه", "وسخّنيه", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("والتلاجة عدوته", "يعني"), confetti="يعني", props=[P("1f35e", w="العيش", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
