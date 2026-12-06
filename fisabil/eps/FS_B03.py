# -*- coding: utf-8 -*-
"""FS-B03 — ليه صوابعنا بتتكرمش في المية؟ (Set B). Facts: water-wrinkling is an active reflex: sympathetic nerves
constrict blood vessels in the fingertips (it does not happen if the finger's nerve is cut, a known clinical test).
A 2013 experiment found wrinkled fingers handle wet objects better (tyre-tread idea); later studies are mixed."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B03", kind="ليه", title="صوابعك بتتكرمش في المية… بس مش عشان المية 🖐️",
          hook="ليه صوابعنا بتتكرمش؟", music=_m, credit=_c, lines=lines(
    ("E", "صوابعي بقت زي البلحة الناشفة!"),
    ("E", "عشان المية دخلت فيها؟"),
    ("P", "لأ… دي أوامر من أعصابك."),
    ("P", "الأعصاب بتقلّل الدم في العروق… فالجلد يتكرمش. ولو العصب مقطوع، مبيتكرمش أصلًا."),
    ("P", "وفيه تجارب لقت إنها بتخلي مسكتك للحاجات المبلولة أقوى… زي كاوتش العربية."),
    ("E", "يعني أعصابي بتركّب كاوتش… من غير ما تستأذن؟!"),
))
HEADER = "ليه صوابعنا بتتكرمش؟"
TAIL = 1.4
CAPTION = "صوابعك بتتكرمش في المية… بس مش عشان المية 🖐️\n#فى_سبيل_العلم #هل_تعلم #علوم #جسم_الإنسان"
PIN = "جرّبت تمسك حاجة مبلولة بصوابع مكرمشة؟ 🖐️💧"
BEATS = [
    dict(shot="hook", who="E", mood="shock", bg="burst2", sticker=("بلحة ناشفة!", "البلحة"),
         props=[P("1f590_fe0f", w=0, x=800, y=560, size=240, anim="shake"),
                P("1f334", w="البلحة", x=280, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="E", props=[P("1f6c1", w="المية", x=560, y=720, size=380, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w="أوامر", x=560, y=680, size=360, anim="pulse")],
         labels=[("أوامر من أعصابك", "أوامر", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w=0, x=300, y=580, size=220, anim="pulse"),
         P("1f590_fe0f", w="العروق", x=760, y=700, size=300, anim="squash")],
         labels=[("العصب مقطوع", "العصب", 540, 330)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f590_fe0f", w="مسكتك", x=320, y=680, size=260, anim="pop"),
         P("1f4a7", w="المبلولة", x=320, y=460, size=140, anim="bob"),
         P("1f6de", w="كاوتش", x=770, y=660, size=280, anim="spin")]),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("من غير ما تستأذن!", "تستأذن"),
         props=[P("1f6de", w="كاوتش", x=820, y=560, size=200, anim="spin")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
