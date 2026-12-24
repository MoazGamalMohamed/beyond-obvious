"""signs21.py : the painted words of film 21 -> img/ (run in fisabil/film3d)"""
import sys
src = open(sys.path[0] + "/signs11.py").read().split('sign("img')[0]
exec(src)
sign("img/s21_ok.png", "مقبول", (900, 420), (240, 227, 189), (160, 24, 12), 290)
sign("img/s21_job.png", "نريد مهندسا", (1500, 360), (240, 227, 189), (40, 28, 12), 250)
