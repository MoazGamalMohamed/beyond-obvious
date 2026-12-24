"""signs29.py : the painted words of film 29 -> img/ (run in fisabil/film3d)"""
import sys
src = open(sys.path[0] + "/signs11.py").read().split('sign("img')[0]
exec(src)
sign("img/s29_open.png", "يفتح", (900, 380), (20, 84, 58), (246, 206, 120), 250)
sign("img/s29_shut.png", "يغلق", (900, 380), (96, 40, 12), (246, 206, 120), 250)
sign("img/s29_rest.png", "مطعم", (1200, 380), (18, 60, 44), (246, 206, 120), 270)
sign("img/s29_recipe.png", "الوصفة", (900, 340), (208, 180, 118), (70, 26, 8), 230, frame=False)
sign("img/s29_water.png", "ماء", (700, 340), (208, 180, 118), (14, 86, 58), 260, frame=False)
sign("img/s29_uran.png", "يورانيوم", (1200, 340), (208, 180, 118), (70, 26, 8), 230, frame=False)
sign("img/s29_720.png", "٧٢٠", (900, 400), (20, 62, 46), (246, 206, 120), 300)
sign("img/s29_717.png", "٧١٧", (900, 400), (96, 40, 12), (246, 206, 120), 300)
sign("img/s29_440.png", "٤٤٠", (900, 400), (96, 40, 12), (246, 206, 120), 300)
sign("img/s29_closed.png", "قضية مغلقة", (1300, 380), (208, 180, 118), (120, 34, 8), 230, frame=False)
