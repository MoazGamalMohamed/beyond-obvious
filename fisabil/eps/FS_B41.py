# -*- coding: utf-8 -*-
"""FS-B41 — عسل من مقابر الفراعنة (Set B; Jan 16). Facts: pots of honey found in ancient Egyptian tombs, ~3,000 years old, were
still edible; honey holds only ~17% water and pulls water out of microbes (osmosis), is acidic, and bees add an
enzyme (glucose oxidase) that releases hydrogen peroxide, which kills microbes."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B41", kind="ليه", title="عسل من مقابر الفراعنة… لسه ما باظش؟ 🍯", hook="عسل الفراعنة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لقوا عسل في مقبرة فرعونية… ولسه ينفع يتاكل!"),
    ("P", "العسل بيعيش آلاف السنين من غير ما يبوظ!"),
    ("P", "فيه مَيَّة قليلة أوي… فالبكتيريا اللي تقرب منه بتموت عطشانة!"),
    ("E", "يعني عسل المطبخ ده… عمره ما بيبوظ؟"),
    ("P", "طول ما هو مقفول كويس… والنحل كمان بيحط فيه مادة بتقتل الميكروبات!"),
    ("E", "يا سلام على النحل… وأنا الطبيخ بيبوظ مني في يوم!"),
))
HEADER = "عسل الفراعنة؟"
TAIL = 1.4
CAPTION = "لقوا عسل في مقابر الفراعنة عمره آلاف السنين… ولسه ينفع يتاكل! 🍯\n#فى_سبيل_العلم #ليه #مصر #الفراعنة"
PIN = "عندك برطمان عسل في المطبخ؟ هيعيش أكتر من أي أكل عندك 😅🍯👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("عسل فرعوني!", "عسل"),
         props=[P("1f36f", w=0, x=820, y=500, size=240, anim="pop"), P("1f3fa", w="مقبرة", x=250, y=560, size=210, anim="bob")]),
    dict(shot="scene", bg="ancient", who="P", props=[P("1f36f", w="العسل", x=540, y=720, size=300, anim="pulse")],
         number=("+٣٠٠٠ سنة", "آلاف", 540, 380, 130)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9a0", w="فالبكتيريا", x=380, y=720, size=240, anim="shake"),
         P("1f480", w="بتموت", x=780, y=720, size=220, anim="pop")], labels=[("عطشانة!", "عطشانة", 540, 380)], kick="عطشانة"),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst2", sticker=("عمره ما بيبوظ؟!", "عمره"),
         props=[P("1f36f", w="عسل", x=820, y=560, size=220, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f41d", w="والنحل", x=380, y=720, size=240, anim="fly"),
         P("1f9ea", w="مادة", x=780, y=720, size=220, anim="pop")], labels=[("ضد الميكروبات", "الميكروبات", 540, 380)]),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("النحل عبقري!", "النحل"),
         props=[P("1f41d", w="النحل", x=820, y=560, size=220, anim="bob"), P("1f372", w="الطبيخ", x=250, y=560, size=200, anim="shake")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
