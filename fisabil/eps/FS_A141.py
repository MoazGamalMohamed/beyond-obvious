# -*- coding: utf-8 -*-
"""FS-A141 — جوّه الشمس… يدخل كام أرض؟ ☀️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A141", kind="معلومة", title="جوّه الشمس… يدخل كام أرض؟ ☀️", hook="جوّه الشمس… يدخل كام أرض؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الشمس كبيرة… لكن تسع كام أرض جوّاها؟"),
    ("P", "الشمس أكبر من الأرض بكتير أوي في الحجم."),
    ("P", "لو فضّيتها… هتدخل جوّاها حوالي مليون أرض."),
    ("E", "مليون أرض في الشمس الواحدة؟! رهيب!"),
    ("P", "وبرضه دي نجمة متوسطة… فيه أكبر منها بكتير."),
    ("E", "يبقى إحنا نقطة صغيّرة… وسط النور!"),
))
HEADER = "جوّه الشمس… يدخل كام أرض؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "جوّه الشمس… يدخل كام أرض؟ ☀️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: جوّه الشمس… يدخل كام أرض؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الشمس كبيرة", "الشمس"), props=[P("2600_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=380, y=720, size=230, anim="bob"), P("1f30d", w="الأرض", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="مليون", number=("مليون", "مليون", 540, 380, 120), props=[P("1f30d", w="أرض", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("الشمس الواحدة رهيب", "مليون"), props=[P("1f30d", w="أرض", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2b50", w="نجمة", x=540, y=720, size=250, anim="bob")], labels=[("فيه أكبر منها بكتير", "فيه", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وسط النور", "يبقى"), confetti="يبقى", props=[P("1f4a1", w="النور", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
