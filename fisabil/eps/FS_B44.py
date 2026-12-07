# -*- coding: utf-8 -*-
"""FS-B44 — الإزاز ده سايل؟ (Set B; Jan 19). Facts: glass is an amorphous solid; old church panes thicker at the bottom come
from how crown/cylinder glass was made (uneven sheets, usually fitted thick edge down); at room temperature, visible
flow of medieval glass would take far longer than the age of the universe (Zanotto 1998, Am. J. Phys.)."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B44", kind="ليه", title="الإزاز ده سايل؟ 🪟", hook="الإزاز سايل؟",
          music=_m, credit=_c, lines=lines(
    ("E", "سمعت إن الإزاز ده سايل… وبيسيل ببطء!"),
    ("P", "دي إشاعة مشهورة… الإزاز صلب زي الحجر."),
    ("P", "الشبابيك القديمة تخينة من تحت… عشان الصنايعية كانوا بيركبوا الحتة التخينة تحت!"),
    ("E", "طب لو استنينا مليون سنة؟"),
    ("P", "حتى بعد عمر الكون كله… مش هتلاحظي فرق!"),
    ("E", "يبقى عذر الشباك اللي ساح… مش هينفع مع ماما!"),
))
HEADER = "الإزاز سايل؟"
TAIL = 1.4
CAPTION = "سمعت إن الإزاز سايل وبيسيل ببطء؟ الحكاية الحقيقية أغرب 🪟\n#فى_سبيل_العلم #ليه #خرافات #فيزيا"
PIN = "كنت مصدق الإشاعة دي؟ قول بصراحة 🪟👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("الإزاز سايل؟", "سايل"),
         props=[P("1fa9f", w=0, x=820, y=500, size=240, anim="pop"), P("1fae0", w="وبيسيل", x=250, y=560, size=200, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1faa8", w="الحجر", x=540, y=720, size=280, anim="pop")],
         labels=[("إشاعة!", "إشاعة", 540, 380)], kick="إشاعة"),
    dict(shot="scene", bg="ancient", who="P", props=[P("1fa9f", w="الشبابيك", x=380, y=720, size=260, anim="pop"),
         P("1f477", w="الصنايعية", x=780, y=720, size=240, anim="bob")]),
    dict(shot="react", who="E", mood="smug", bg="burst2", sticker=("مليون سنة؟", "مليون"),
         props=[P("23f3", w="استنينا", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30c", w="الكون", x=540, y=720, size=320, anim="grow")],
         labels=[("مفيش فرق!", "فرق", 540, 380)]),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("مش هينفع مع ماما!", "ماما"),
         props=[P("1f469", w="ماما", x=820, y=560, size=220, anim="shake"), P("1fa9f", w="الشباك", x=250, y=560, size=200, anim="shake")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
