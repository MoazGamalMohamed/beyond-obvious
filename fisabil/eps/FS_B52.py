# -*- coding: utf-8 -*-
"""FS-B52 — الرنة الوهمية (Set B; Jan 27). Facts: "phantom vibration" is felt by most heavy phone users (e.g. 89% of students,
Drouin et al. 2012, Computers in Human Behavior): the brain, primed to expect a buzz, reads small sensations like
clothing movement as the phone; it fades when the phone is kept away for a while."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B52", kind="ليه", title="حسّيت الموبايل بيرن… وهو مابيرنش؟ 📱", hook="الموبايل بيرن؟",
          music=_m, credit=_c, lines=lines(
    ("E", "حسيت الموبايل بيرن في جيبي… وهو مش معايا أصلًا!"),
    ("P", "دي اسمها الرنة الوهمية… وحصلت لأغلب الناس!"),
    ("P", "المخ اتعود يستنى الرنة… فأي حركة في الهدوم يفتكرها رسالة!"),
    ("E", "يعني الرنة دي من دماغي أنا؟!"),
    ("P", "أيوه… ولو حطيتي الموبايل بعيد شوية، الإحساس ده بيختفي مع الوقت!"),
    ("E", "خلاص… هسيبه في الأوضة التانية!"),
))
HEADER = "الموبايل بيرن؟"
TAIL = 1.4
CAPTION = "حسيت الموبايل بيهز في جيبك… وطلع مش معاك أصلًا؟ مخك هو اللي بيعمل كده 📱\n#فى_سبيل_العلم #ليه #موبايل #مخ"
PIN = "حصلتلك الرنة الوهمية النهارده؟ اعترف 📱👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("مش معايا!", "معايا"),
         props=[P("1f4f3", w=0, x=820, y=500, size=240, anim="shake"), P("1f456", w="جيبي", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4f3", w="الرنة", x=540, y=720, size=280, anim="shake")],
         labels=[("الرنة الوهمية", "الوهمية", 540, 380)], kick="لأغلب"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w="المخ", x=380, y=720, size=250, anim="pulse"),
         P("1f456", w="الهدوم", x=780, y=720, size=230, anim="shake")], arrow=("يفتكرها", 470, 720, 700, 720)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("من دماغي؟!", "دماغي"),
         props=[P("1f9e0", w="دماغي", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4f1", w="الموبايل", x=540, y=720, size=280, anim="fade")],
         labels=[("بيختفي", "بيختفي", 540, 380)]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("في الأوضة التانية!", "التانية"),
         props=[P("1f4f1", w="هسيبه", x=820, y=560, size=210, anim="fly")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
