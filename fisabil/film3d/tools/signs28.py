"""signs28.py : the painted words of film 28 -> img/ (run in fisabil/film3d)"""
import sys
src = open(sys.path[0] + "/signs11.py").read().split('sign("img')[0]
exec(src)
sign("img/s28_dead.png", "شهادة وفاة", (1200, 420), (222, 200, 148), (60, 22, 8), 250, frame=False)
sign("img/s28_alive.png", "حية", (900, 420), (222, 200, 148), (16, 92, 60), 330, frame=False)
sign("img/s28_museum.png", "المتحف", (1200, 330), (18, 66, 48), (246, 206, 120), 220)
sign("img/s28_want.png", "مطلوبة", (1000, 360), (222, 196, 138), (84, 28, 8), 260, frame=False)
sign("img/s28_fish.png", "سمكة", (900, 360), (222, 196, 138), (84, 28, 8), 260, frame=False)
