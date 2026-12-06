# -*- coding: utf-8 -*-
"""FS-A06 — لو صرّخت في الفضاء؟ (Set A). Facts: sound is a pressure wave and needs a medium; space is a near
vacuum, so no one hears you. Touch helmets and the vibration travels through the visors -> astronauts can talk."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A06", kind="لو", title="لو صرّخت في الفضاء بأعلى صوتك… مين هيسمعك؟ 🚀",
          hook="لو صرّخت في الفضاء؟", music=_m, credit=_c, lines=lines(
    ("E", "لو صرّخت في الفضاء بأعلى صوتي…"),
    ("P", "محدش هيسمعك خالص."),
    ("E", "إزاي؟ أنا بزعّق أهو!"),
    ("P", "الصوت محتاج هوا يمشي فيه… والفضاء مفيهوش هوا."),
    ("P", "بس لو لزقت خوذتك في خوذة حد… هيسمعك من خلالها."),
    ("E", "يعني عشان أتخانق في الفضاء… لازم ألزق راسي في راسك؟!"),
))
HEADER = "لو صرّخت في الفضاء؟"
TAIL = 1.4
CAPTION = "صرّخت في الفضاء بأعلى صوتك… هيوصل لمين؟ 🚀\n#فى_سبيل_العلم #لو #الفضاء #علوم"
PIN = "لو اتخانقت مع حد في الفضاء… هتعمل إيه؟ 😂"
BEATS = [
    dict(shot="hook", who="E", mood="panic", bg="burst2", sticker=("بأعلى صوتي!", "بأعلى"),
         props=[P("1f680", w=0, x=820, y=520, size=220, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f468_200d_1f680", w=0, x=540, y=700, size=340, anim="bob"),
         P("1f507", w="هيسمعك", x=820, y=460, size=200, anim="pulse")]),
    dict(shot="react", who="E", mood="angry", sticker=("بزعّق أهو!", "بزعّق"),
         props=[P("1f4e2", w="بزعّق", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f50a", w="الصوت", x=330, y=640, size=240, anim="pulse"),
         P("1fa90", w="والفضاء", x=760, y=640, size=280, anim="spin")], labels=[("مفيهوش هوا", "مفيهوش", 540, 360)]),
    dict(shot="scene", bg="space", who="P", props=[P("1f468_200d_1f680", w="لزقت", x=380, y=700, size=300, anim="bob"),
         P("1f469_200d_1f680", w="خوذة", x=700, y=700, size=300, anim="bob"),
         P("1f4a5", w="هيسمعك", x=540, y=540, size=180, anim="pop")]),
    dict(shot="react", who="E", mood="smug", arms="hips", bg="burst3", sticker=("راسي في راسك!", "راسي"),
         props=[P("1f915", w="راسي", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
