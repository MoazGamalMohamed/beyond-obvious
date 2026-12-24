import numpy as np, json
Z=np.load('/tmp/w/sim/tdse.npz'); t=Z['t'];TC=float(Z['TC']);F=Z['F'];dx=float(Z['dx']); d=Z['d'].astype(np.float32); ph=Z['ph'].astype(np.float32)/40
w=2*np.pi/TC;E0=.0755
def f(u): e=np.sin(np.pi/2*u/(TC*.25))**2 if u<TC*.25 else 1.; return E0*e*np.sin(w*u)
best=None
for ti in np.arange(.255,.34,.002):        # classical electron born at rest at ti: comes back with the most energy
    x=v=0.;u=ti*TC;h=.05;tr=[(u,0.)]
    while u<1.4*TC:
        v+=-f(u)*h; x+=v*h; u+=h; tr.append((u,x))
        if x>-0. and u>ti*TC+20 and tr[-2][1]*x<=0: break
    if best is None or v*v>best[0]: best=(v*v,ti,u/TC,np.array(tr))
_,ti,tr_,X=best; print('leaves at %.3f T, back at %.3f T, farthest %.1f a.u. = %.2f nm, energy %.1f eV, Up %.1f eV'%(ti,tr_,abs(X[:,1]).max(),abs(X[:,1]).max()*.0529,best[0]/2*27.2,(E0/2/w)**2*27.2), 'time away %.0f as'%((tr_-ti)*TC*24.19))
a,b=np.searchsorted(t,.16*TC),np.searchsorted(t,1.12*TC); n=b-a; print(n,'frames'); 
q=np.clip((np.log10(d[a:b]+1e-9)+6.2)/5.4,0,1); O=np.stack([(q*255).astype(np.uint8),((ph[a:b]/(2*np.pi)%1)*255).astype(np.uint8)],-1); O=O.transpose(0,2,1,3); O.tofile('/tmp/w/r/tdse.bin')   # frames x Ny x Nx x 2
tt=t[a:b]; json.dump({'n':int(n),'nx':512,'ny':224,'dx':dx,'t':[round(float(x/TC),5) for x in tt],'F':[round(float(x/E0),4) for x in F[a:b]],'x':[round(float(np.interp(u,X[:,0],X[:,1],0,0)),3) for u in tt],'ti':ti,'tr':tr_},open('/tmp/w/r/tdse.json','w')); print(O.nbytes/1e6,'MB')
from PIL import Image as I
im=[I.fromarray(O[int(k*(n-1)),:,:,0]) for k in (0,.15,.3,.45,.6,.75,.85,.95)]; o=I.new('L',(1024,896)); [o.paste(x,(i%2*512,i//2*224)) for i,x in enumerate(im)]; o.save('/tmp/w/tdse.png')
