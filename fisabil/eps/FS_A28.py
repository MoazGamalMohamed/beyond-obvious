# -*- coding: utf-8 -*-
"""FS-A28 — لو المشتري مكان القمر؟ (Set A, what if; Jan 3). Facts: Jupiter's diameter 139,820 km vs the Moon's
3,474 km (~40x). At the Moon's distance (384,400 km) it would span ~21 degrees of sky, about an open hand at arm's
length (the Moon today ~0.5 deg). Jupiter is ~26,000x the Moon's mass, so the tide it raises would be enormous:
the sea would climb far higher than buildings, twice a day."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A28", kind="لو", title="لو المشتري مكان القمر… هنشوف إيه؟ 🪐", hook="لو المشتري مكان القمر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو كوكب المشتري بقى مكان القمر… هنشوف إيه؟"),
    ("P", "هيبان في السما كبير أوي… زي كفِّك!"),
    ("E", "ده أحلى من القمر بكتير!"),
    ("P", "بس جاذبيته هتشد البحر لفوق… أعلى من العمارات!"),
    ("E", "يعني البحر هيزورنا في البيت؟"),
    ("P", "أيوه… مرتين كل يوم، ومن غير ميعاد!"),
))
HEADER = "لو المشتري مكان القمر؟"
TAIL = 1.4
CAPTION = "لو حطينا المشتري مكان القمر… السما هتبقى شكلها إيه؟ 🪐\n#فى_سبيل_العلم #لو #المشتري #فضاء"
PIN = "مد دراعك وافرد كفك ناحية السما… ده حجم المشتري! جربت؟ 🖐️👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("المشتري!", "المشتري"),
         props=[P("jupiter", w=0, x=800, y=520, size=320, anim="pulse")]),
    dict(shot="scene", bg="night", who="P", props=[P("jupiter", w="هيبان", x=560, y=520, size=460, anim="grow"),
         P("1f590_fe0f", w="كف", x=780, y=860, size=230, anim="pop")], labels=[("كف إيدك!", "كف", 300, 880)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("أحلى من القمر!", "أحلى"),
         props=[P("1f315", w="القمر", x=820, y=560, size=210, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f30a", w="البحر", x=400, y=760, size=360, anim="grow"),
         P("1f3e2", w="العمارات", x=780, y=760, size=230, anim="pop")], arrow=("لفوق", 420, 430, 420, 760), kick="أعلى"),
    dict(shot="react", who="E", mood="panic", bg="burst2", sticker=("في البيت؟!", "البيت"),
         props=[P("1f3e0", w="البيت", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f30a", w="مرتين", x=330, y=720, size=300, anim="swing"),
         P("1f30a", w="ميعاد", x=760, y=720, size=300, anim="swing")], number=("× ٢ كل يوم", "مرتين", 540, 400, 120),
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
