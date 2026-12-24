"""signs25.py : the painted words of film 25 -> img/ (run in fisabil/film3d)"""
import sys
src = open(sys.path[0] + "/signs11.py").read().split('sign("img')[0]
exec(src)
sign("img/s25_office.png", "مكتب المفقودات", (1500, 330), (12, 62, 36), (226, 178, 84), 210)
sign("img/s25_found.png", "عثر عليه", (900, 400), (206, 188, 142), (18, 92, 54), 250)
sign("img/s25_lost.png", "ضائع", (900, 400), (206, 188, 142), (150, 44, 14), 280)
sign("img/s25_notyet.png", "لا نعرف بعد", (1200, 400), (206, 188, 142), (112, 62, 12), 250)
