p='m002_button.py';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r('r = math.hypot(x * .92, y * 1.15)','r = math.hypot(x * .92, y * 1.42)'); r('scale=(1.0, .80, 1), radius=2.0','scale=(1.0, .66, 1), radius=2.0')
r('lerp(-1.05, .25, ease(u)), -2.0, 1.50','lerp(-.95, .25, ease(u)), -1.9, 1.50')
r('lerp(-2.15, -2.0, u)','lerp(-1.95, -1.88, u)'); r('lerp(26, 26, q)','24')
open(p,'w').write(s)
c=open('cast.py').read()
c=c.replace(' - .05 * abs(noise.noise(v.co * 7.))','').replace('bump=.25, bscale=5, alpha=.80','bump=.08, bscale=4, alpha=.80')
open('cast.py','w').write(c)
