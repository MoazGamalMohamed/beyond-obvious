import soundfile as sf,numpy as np,shutil,os,sys
H='/home/user/anim/ep2/'
def cut(i,k,a,b,out=None,mute=None):
    f=f'{H}w{k}/raw_{i:02d}.wav'; o=f+'.orig'
    if not os.path.exists(o): shutil.copy(f,o)
    x,s=sf.read(o); x=x.copy()
    if mute:
        m0,m1=int(mute[0]*s),int(mute[1]*s);x[m0:m1]=0
    y=x[int(a*s):int((b or 1e9)*s) if b else len(x)].copy(); n=int(.03*s); y[-n:]*=np.linspace(1,0,n); n=int(.006*s); y[:n]*=np.linspace(0,1,n)
    sf.write(out or f,y,s); print(i,round(len(y)/s,2))
cut(42,4,.98,None); cut(72,4,0,1.62)
cut(4,9,0,2.52); cut(37,2,0,1.32); cut(128,1,0,2.08)
