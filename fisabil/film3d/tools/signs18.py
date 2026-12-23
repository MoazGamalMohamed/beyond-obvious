"""signs18.py : the painted words of film 18 -> img/ (run in fisabil/film3d)"""
import sys
src = open(sys.path[0] + "/signs11.py").read().split('sign("img')[0]
exec(src)
sign("img/s18_no.png", "مرفوض", (900, 420), (240, 227, 189), (160, 24, 12), 290)
sign("img/s18_form.png", "بلاغ خسارة", (1200, 330), (240, 227, 189), (60, 34, 14), 210)
sign("img/s18_shop.png", "برغي للتأمين", (1520, 330), (22, 52, 34), (246, 196, 96), 220)
