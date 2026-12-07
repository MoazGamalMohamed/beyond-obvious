# -*- coding: utf-8 -*-
"""FS-B48 — اللبانة لو بلعتها؟ (Set B; Jan 23). Facts: the "7 years in your stomach" story is a myth: gum base is not digested
but moves through the gut and leaves within days like other food; only swallowing a lot, often, can form a blockage
(rare cases in children, Milov et al. 1998, Pediatrics)."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B48", kind="ليه", title="اللبانة لو بلعتها… هتفضل في بطنك سبع سنين؟ 🍬", hook="بلعت اللبانة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بلعت اللبانة! يعني هتقعد في بطني سبع سنين بحالهم؟"),
    ("P", "دي إشاعة… المعدة مش بتهضمها، بس بتزقها لبرا."),
    ("P", "بتخرج مع باقي الأكل… في خلال كام يوم!"),
    ("E", "طب ولو بلعت عشر لبانات ورا بعض؟"),
    ("P", "ساعتها ممكن تتكتل وتسد البطن… فبلاش تتعودي تبلعيها!"),
    ("E", "خلاص… من النهارده هرمي اللبانة في الزبالة!"),
))
HEADER = "بلعت اللبانة؟"
TAIL = 1.4
CAPTION = "سمعت إن اللبانة لو بلعتها بتفضل في بطنك سبع سنين؟ الحقيقة هنا 🍬\n#فى_سبيل_العلم #ليه #خرافات #جسمك"
PIN = "صدقت حكاية السبع سنين وإنت صغير؟ 🍬👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", arms="up", sticker=("٧ سنين؟!", "سبع"),
         props=[P("1f36c", w=0, x=820, y=500, size=230, anim="drop"), P("1f631", w="بطني", x=250, y=560, size=200, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f36c", w="المعدة", x=540, y=720, size=280, anim="swing")],
         labels=[("إشاعة!", "إشاعة", 540, 380)], kick="إشاعة"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4c5", w="يوم", x=540, y=720, size=280, anim="pop")],
         number=("كام يوم", "خلال", 540, 380, 140)),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst2", sticker=("وعشرة؟", "عشر"),
         props=[P("1f36c", w="لبانات", x=820, y=560, size=200, anim="shake"), P("1f36c", w="بعض", x=250, y=560, size=180, anim="shake")]),
    dict(shot="scene", bg="burst", who="P", props=[P("26a0_fe0f", w="تتكتل", x=540, y=720, size=280, anim="pulse")],
         labels=[("بلاش تتعودي!", "تتعودي", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("في الزبالة!", "الزبالة"),
         props=[P("1f5d1_fe0f", w="الزبالة", x=820, y=560, size=220, anim="pop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
