# independent checks of film 4: tables of the paper in, size of the wave out; the expected wave from following the light step by step through the "wind"
import numpy as np
noon=[[44.7,44.0,43.5,39.7,35.2,34.7,34.3,32.5,28.2,26.2,23.8,23.2,20.3,18.7,17.5,16.8,13.7],[57.4,57.3,58.2,59.2,58.7,60.2,60.8,62.0,61.5,63.3,65.8,67.3,69.7,70.7,73.0,70.2,72.2],[27.3,23.5,22.0,19.3,19.2,19.3,18.7,18.8,16.2,14.3,13.3,12.8,13.3,12.3,10.2,7.3,6.5]]
pm=[[61.2,63.3,63.3,68.2,67.7,69.3,70.3,69.8,69.0,71.3,71.3,70.5,71.2,71.2,70.5,72.5,75.7],[26.0,26.0,28.2,29.2,31.5,32.0,31.3,31.7,33.0,35.8,36.5,37.3,38.8,41.0,42.7,43.7,44.0],[66.8,66.5,66.0,64.3,62.2,61.0,61.3,59.7,58.2,55.7,53.7,54.7,55.0,58.2,58.5,57.0,56.0]]
x=np.arange(17); A=np.c_[np.ones(17),x,np.cos(x*np.pi/4),np.sin(x*np.pi/4)]
def pp(y): return 2*np.hypot(*np.linalg.lstsq(A,y,rcond=None)[0][2:])
n,e=np.mean(noon,0)*.02,np.mean(pm,0)*.02; print('means of the noon table',n.round(3)); print('full height of the wave: noon %.4f, evening %.4f, both %.4f'%(pp(n),pp(e),pp((n+e)/2)))
# expected: time of a round trip at angle q when the ether moves with v (exact, from |c| = 1 in the ether), in 40-digit numbers
from mpmath import mp, mpf, sqrt, cos, sin; mp.dps=40
c,v,D,lam=mpf(299792458),mpf(29780),mpf(11),mpf('589e-9')
def trip(q):                       # light must aim so that it moves along the arm: speed along the arm = sqrt(c2 - v2 sin2) +- v cos
    s=sqrt(c*c-(v*sin(q))**2); return D/(s-v*cos(q))+D/(s+v*cos(q))
H=mp.pi/2; f=[float((trip(q)-trip(q+H))*c/lam) for q in np.linspace(0,np.pi,9)]; print('expected shift over half a turn',np.round(f,3),'full height %.3f'%(max(f)-min(f))); print('measured / expected = 1 /',round((max(f)-min(f))/pp((n+e)/2),1))
print('shrinking 1/2 v2/c2 = 1 part in',round(float(2*c*c/v/v)/1e6),'million; swimmers at half speed:',2/np.sqrt(.75),2/.75)
