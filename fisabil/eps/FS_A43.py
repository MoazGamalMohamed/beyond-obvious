# -*- coding: utf-8 -*-
"""FS-A43 — أكبر كائن حي على الأرض (Set A; Jan 18). Facts: the "humongous fungus" (Armillaria ostoyae) in Oregon's Malheur
National Forest is one organism spread underground over ~965 hectares (~9.6 km2, more than 1,000 football pitches),
estimated 2,400-8,650 years old; mushrooms are the fruiting bodies of the same group of fungi."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A43", kind="لو", title="أكبر كائن حي على الأرض… مش حوت! 🍄", hook="أكبر كائن حي؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أكبر كائن حي على الأرض… أكيد الحوت الأزرق!"),
    ("P", "لأ… أكبر منه كائن عايش تحت الأرض في أمريكا!"),
    ("P", "خيوطه ممتدة تحت الغابة… مساحتها أكبر من ألف ملعب كورة!"),
    ("E", "تحت الأرض؟! زي اللي في البيتزا؟"),
    ("P", "هو قريبه فعلًا… وعمره أكتر من ألفين سنة!"),
    ("E", "ألفين سنة ومستخبي؟! ده بطل الاستغماية!"),
))
HEADER = "أكبر كائن حي؟"
TAIL = 1.4
CAPTION = "أكبر كائن حي على الأرض مش الحوت الأزرق… ومستخبي تحت رجلينا 🍄\n#فى_سبيل_العلم #طبيعة #غرائب #فطر"
PIN = "تفتكر عمره كام سنة؟ خمّن قبل النهاية 🍄👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("الحوت؟", "الحوت"),
         props=[P("1f40b", w=0, x=820, y=500, size=260, anim="swing")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f344", w="كائن", x=540, y=720, size=340, anim="grow")],
         labels=[("فطر!", "كائن", 540, 380)], kick="كائن"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f332", w="الغابة", x=320, y=720, size=230, anim="pop"),
         P("1f332", w="الغابة", x=540, y=700, size=210, anim="pop"), P("26bd", w="ملعب", x=800, y=740, size=200, anim="pop")],
         number=("+١٠٠٠ ملعب", "ألف", 540, 380, 120)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("زي البيتزا؟!", "البيتزا"),
         props=[P("1f355", w="البيتزا", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f344", w="قريبه", x=380, y=720, size=240, anim="bob"),
         P("23f3", w="وعمره", x=780, y=720, size=230, anim="pulse")], number=("+٢٠٠٠ سنة", "ألفين", 540, 380, 130)),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("بطل الاستغماية!", "بطل"),
         props=[P("1f648", w="ومستخبي", x=820, y=560, size=220, anim="bob"), P("1f947", w="بطل", x=250, y=560, size=200, anim="pop")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
