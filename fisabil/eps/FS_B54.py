# -*- coding: utf-8 -*-
"""FS-B54 — ليه القهوة بتوديك الحمام؟ (Set B; Jan 29). Facts (Rao et al. 1998, Eur J Gastroenterol Hepatol): coffee stimulates
the colon within minutes in about 29% of people; decaf does it too, less strongly, so caffeine is not the only cause
(other compounds trigger gut hormones)."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B54", kind="ليه", title="ليه القهوة بتوديك الحَمَّام؟ ☕", hook="ليه القهوة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أول ما أشرب القهوة… لازم أجري على الحَمَّام!"),
    ("P", "القهوة بتشغل المصارين بسرعة… عند حوالي تلت الناس!"),
    ("P", "والغريب إن القهوة اللي من غير كافيين… بتأثر برضه!"),
    ("E", "يعني مش الكافيين هو السبب؟"),
    ("P", "مش بس… في القهوة مواد تانية بتنبه المعدة!"),
    ("E", "خلاص… هشرب القهوة جنب الحَمَّام!"),
))
HEADER = "ليه القهوة؟"
TAIL = 1.4
CAPTION = "أول ما تشرب القهوة بتجري على الحمام؟ إنت مش لوحدك… والسبب مش الكافيين بس ☕\n#فى_سبيل_العلم #ليه #جسمك #قهوة"
PIN = "إنت من فريق القهوة ولا الشاي؟ ☕🍵👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", arms="up", sticker=("على الحمام!", "الحَمَّام"),
         props=[P("2615", w=0, x=820, y=500, size=240, anim="shake"), P("1f3c3", w="أجري", x=250, y=560, size=200, anim="fly")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2615", w="القهوة", x=380, y=720, size=240, anim="pop"),
         P("1f465", w="الناس", x=780, y=720, size=240, anim="pop")], number=("٣ من ١٠", "تلت", 540, 380, 140)),
    dict(shot="scene", bg="sky", who="P", props=[P("2615", w="القهوة", x=540, y=720, size=280, anim="pulse")],
         labels=[("من غير كافيين!", "كافيين", 540, 380)], kick="بتأثر"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("مش الكافيين؟!", "الكافيين"),
         props=[P("1f914", w="السبب", x=820, y=560, size=220, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ea", w="مواد", x=380, y=720, size=230, anim="pop"),
         P("2615", w="القهوة", x=780, y=720, size=230, anim="bob")], labels=[("مواد تانية", "تانية", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("جنب الحمام!", "جنب"),
         props=[P("2615", w="هشرب", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
