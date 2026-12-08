# -*- coding: utf-8 -*-
"""FS-B46 — ريحة الكتب القديمة (Set B; Jan 21). Facts (Strlic et al. 2009, Analytical Chemistry): as old paper ages its
cellulose and lignin break down into volatile compounds, among them vanillin (vanilla scent) and benzaldehyde
(almond scent); paper is made from wood pulp."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B46", kind="ليه", title="ريحة الكتب القديمة جاية منين؟ 📚", hook="ريحة الكتب القديمة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "ريحة الكتاب القديم ده… زي الفانيليا!"),
    ("P", "عشان الصفحات بتتحلل بالراحة مع السنين… ويبقى فيها نَفْس المادة اللي في الفانيليا!"),
    ("P", "وكمان ريحة زي اللوز… عشان الصفحات أصلها خشب شجر!"),
    ("E", "يعني الكتاب ده… كان شجرة؟!"),
    ("P", "أيوه… وكل ما يقدم، ريحته بتحلى أكتر!"),
    ("E", "خلاص… هشم الكتاب بدل ما أذاكره!"),
))
HEADER = "ريحة الكتب القديمة؟"
TAIL = 1.4
CAPTION = "ريحة الكتب القديمة الحلوة دي… جاية من حاجة موجودة في مطبخك 📚🍦\n#فى_سبيل_العلم #ليه #كتب #كيميا"
PIN = "بتحب ريحة الكتب القديمة ولا الجديدة؟ 📚👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("ريحة فانيليا!", "الفانيليا"),
         props=[P("1f4da", w=0, x=820, y=500, size=240, anim="pop"), P("1f366", w="الفانيليا", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4d6", w="الصفحات", x=380, y=720, size=260, anim="pop"),
         P("1f366", w="الفانيليا", x=780, y=720, size=230, anim="bob")], labels=[("نَفْس المادة!", "المادة", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f330", w="اللوز", x=380, y=720, size=230, anim="pop"),
         P("1f333", w="خشب", x=780, y=720, size=260, anim="grow")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("كان شجرة؟!", "شجرة"),
         props=[P("1f333", w="شجرة", x=820, y=560, size=230, anim="grow")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4da", w="ريحته", x=540, y=720, size=300, anim="pulse")],
         labels=[("كل ما يقدم… أحلى", "بتحلى", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("هشم بس!", "هشم"),
         props=[P("1f443", w="هشم", x=820, y=560, size=220, anim="pulse"), P("1f4d6", w="أذاكره", x=250, y=560, size=200, anim="bob")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
