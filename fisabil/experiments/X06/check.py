# independent checks of film 6: clocks carried around a turning Earth in small steps, full metric (no expansion), 50-digit numbers
import numpy as np
from mpmath import mp, mpf, sqrt, cos, pi; mp.dps=50
c,GM,Om,R=mpf(299792458),mpf('3.986004418e14'),mpf('7.2921159e-5'),mpf(6371000)
def rate(r,v): return sqrt(1-2*GM/(r*c*c)-v*v/(c*c))           # proper time per coordinate time around the Earth
def gain(h,lat,v,T):                                          # flying clock minus ground clock at the same latitude; the ground pole-equator cancelling is kept by using the same latitude
    L=lat*pi/180; g=rate(R,Om*R*cos(L)); f=rate(R+h,Om*(R+h)*cos(L)+v); return (f/g-1)*T*mpf(10)**9, (rate(R+h,Om*R*cos(L))/g-1)*T*mpf(10)**9
# averages of the trips (table of the 1971 meeting report): speed, height, latitude; hours in the air. The eastward part of the speed is (360 deg of longitude at that latitude) / time
for n,s,h,lat,T,pr,er,M in (('east',1,8900,34,mpf('41.2')*3600,-40,23,[-57,-74,-55,-51]),('west',-1,9360,31,mpf('48.6')*3600,275,21,[277,284,266,266])):
    v=s*2*pi*R*cos(lat*pi/180)/T; tot,gr=gain(h,lat,v,T); print('%s: ground speed along the parallel %.0f m/s; height %+.0f ns, speed %+.0f ns, sum %+.0f ns; paper predicts %d +- %d; measured mean %.1f, spread %.1f; distance from the prediction %.2f sigma'%(n,v,gr,tot-gr,tot,pr,er,np.mean(M),np.std(M,ddof=1),abs(np.mean(M)-pr)/np.hypot(er,np.std(M,ddof=1))))
print('speed of the ground at 34 and 31 degrees: %.0f, %.0f m/s; sums %.0f and %.0f'%(Om*R*cos(34*pi/180),Om*R*cos(31*pi/180),Om*R*cos(34*pi/180)+243,Om*R*cos(31*pi/180)-218))
a=mpf(26561750); vs=sqrt(GM/a); W=mpf('6.96928e-10')             # ground: constant rate on the geoid
d=(rate(a,vs)-(1-W))*86400; print('satellite clock: %+.1f us a day; light travels %.1f km in that time; frequency set to %.8f MHz'%(d*10**6,d*c/1000,10.23*(1-float(d)/86400)))
print('33 cm higher: %.1e faster; head of a 1.7 m person gains %.0f ns in 80 years'%(9.81*.33/float(c)**2,9.81*1.7/float(c)**2*80*3.156e7*1e9))
