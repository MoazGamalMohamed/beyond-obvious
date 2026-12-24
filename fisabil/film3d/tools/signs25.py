"""signs24.py : the painted words of film 25 -> img/ (run in fisabil/film3d)"""
import sys
src = open(sys.path[0] + "/signs11.py").read().split('sign("img')[0]
exec(src)
sign("img/s24_sale.png", "بيت للبيع", (1200, 400), (178, 152, 92), (60, 22, 8), 250)
sign("img/s24_not.png", "ليس للبيع", (1200, 400), (178, 152, 92), (60, 22, 8), 250)
