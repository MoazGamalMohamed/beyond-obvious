# onefix.py CASE TL VOD MIX NEWMIX SOUND.py LINE=RAW.wav [LINE=RAW.wav ...]   (run from anim/)
# Puts newly recorded lines into a finished film WITHOUT moving it: same start. With MOVE=1 a longer clip pushes everything after it by whole frames (then regroup.js OLD_TL NEW_TL); else it must fit before the next line.
# Changes VOD/NN.wav, VOD/vo.wav, TL (words, mouths; the old one is kept as TL.bak) and writes NEWMIX = old MIX, new only around the lines.
# Film 1: OFF=66.9166667 (exactly 1606 frames).
# Then: splitfilm.js, delete the printed groups' files, render3.js, joinf.sh, chkmix.py on the delivered copy.
import sys,json,os,math,subprocess,shutil,numpy as np,soundfile as sf
C,TL,VOD,MIX,NEW,SND=sys.argv[1:7];OFF=float(os.environ.get('OFF',0));FEM=os.environ.get('FEM','T');PY=sys.executable
J=json.load(open(f'{C}/full.json'));T=json.load(open(f'{C}/{TL}'));D={l['i']:l for l in T['lines']};O=sorted(T['lines'],key=lambda l:l['t0']);vo,S=sf.read(f'{C}/{VOD}/vo.wav',dtype='float32');win=[];new=[];moved=0
mu=f'{C}/mute.json'
if os.path.exists(mu): # an old end cut must not hit the new clip
    q=json.load(open(mu));z=[a.split('=')[0] for a in sys.argv[7:] if a.split('=')[0] in q]
    if z: json.dump({k:v for k,v in q.items() if k not in z},open(mu,'w'));print('old end cuts dropped',z)
for a in sorted(sys.argv[7:],key=lambda a:D[int(a.split('=')[0])]['t0']):
    i,raw=a.split('=');i=int(i);l=[x for x in J['lines'] if x[0]==i][0];w=f'/tmp/fx_{C}_{i}';shutil.rmtree(w,ignore_errors=True);os.makedirs(w+'/w0')
    shutil.copy(raw,f'{w}/w0/raw_{i:02d}.wav');json.dump({'lines':[l],'scene':[],'order':[0]},open(w+'/full.json','w'),ensure_ascii=False);json.dump(dict(take={},lead=D[i]['t0'],g=0,gap={},tail=1,mus0=0),open(w+'/picks.json','w'))
    subprocess.run([PY,os.path.abspath('ep1/tl.py'),'picks.json'],cwd=w,check=True,stdout=subprocess.DEVNULL,env=dict(os.environ,LINES='full.json',FEM=FEM,WP='w',OUT='final',TL='tl.json'))
    if 'old_ep' in raw: shutil.copy(raw,f'{w}/final/{i:02d}.wav')  # a clip taken back from a finished film has the voice effect already: never apply it twice (8:1 came out 2 semitones too high)
    t=json.load(open(w+'/tl.json'));n=t['lines'][0];o=D[i];k=[x['i'] for x in O].index(i);nx=O[k+1]['t0'] if k+1<len(O) else T['end'];assert abs(n['t0']-o['t0'])<.002
    keep=min(.34,nx-o['t1'])
    if n['t1']>nx-keep+.002 and os.environ.get('MOVE'):
        q=math.ceil((n['t1']+keep-nx)*24-1e-6);sec=q/24;moved+=q;at=int(round((nx-.02)*S));z=np.zeros(q*2000,np.float32);assert S==48000;vo=np.concatenate([vo[:at],z,vo[at:]]);fr=int((nx-.02)*24)
        for e in ('env','vis'):
            for who_ in T[e]: T[e][who_][fr:fr]=[0]*q
        for l_ in O[k+1:]: l_['t0']=round(l_['t0']+sec,3);l_['t1']=round(l_['t1']+sec,3);l_['words']=[[round(a_+sec,3),round(b_+sec,3)] for a_,b_ in l_['words']]
        T['end']=round(T['end']+sec,3);nx+=sec;print(i,'moves the rest by',q,'frames')
    assert n['t1']<=nx-.04,(i,'does not fit',n['t1'],nx)
    x,s=sf.read(f'{w}/final/{i:02d}.wav',dtype='float32');assert s==S;y,_=sf.read(f'{C}/{VOD}/{i:02d}.wav',dtype='float32');cor=lambda a:float((vo[a:a+len(y)]*y).sum()/np.sqrt((vo[a:a+len(y)]**2).sum()*(y**2).sum()+1e-9));a0=max(range(int(o['t0']*S)-300,int(o['t0']*S)+301),key=cor);r=cor(a0)  # times are rounded to 1 ms
    print(i,'old clip found in vo.wav %.2f'%r,'old',round(o['t1']-o['t0'],2),'new',round(n['t1']-n['t0'],2),'free after',round(nx-n['t1'],2));assert r>.98
    vo[a0:a0+len(y)]=0;vo[a0:a0+len(x)]+=x;who=o['who'];z0,z1=int(o['t0']*24),int(max(o['t1'],n['t1'])*24)+1
    for e in ('env','vis'):
        q=T[e][who]
        for f in range(z0,z1+1): q[f]=t[e][who][f] if f<len(t[e][who]) else 0
    win.append((o['t0']-.35,max(o['t1'],n['t1'])+.5));o.update(t1=n['t1'],words=n['words'],show=n.get('show',o.get('show')));new.append((i,f'{w}/final/{i:02d}.wav'))
if not os.path.exists(f'{C}/{TL}.bak'): shutil.copy(f'{C}/{TL}',f'{C}/{TL}.bak')
if not os.path.exists(f'{C}/{VOD}/vo_bak.wav'): shutil.copy(f'{C}/{VOD}/vo.wav',f'{C}/{VOD}/vo_bak.wav')
json.dump(T,open(f'{C}/{TL}','w'),ensure_ascii=False);sf.write(f'{C}/{VOD}/vo.wav',vo,S,subtype='PCM_16')
for i,f in new: shutil.copy(f'{C}/{VOD}/{i:02d}.wav',f'/tmp/old_{C}_{i}.wav');shutil.copy(f,f'{C}/{VOD}/{i:02d}.wav')
m0,sr=sf.read(f'{C}/{MIX}',dtype='float32');out='mix2.wav' if SND=='sound2.py' else 'mix.wav';keep=f'/tmp/oldmix_{C}.wav';sf.write(keep,m0,sr,subtype='PCM_16')
print(subprocess.run([PY,SND,TL,VOD],cwd=C,check=True,capture_output=True,text=True).stdout[-300:])
m1,_=sf.read(f'{C}/{out}',dtype='float32')
if moved: assert OFF==0;shutil.copy(f'{C}/{out}',f'{C}/{NEW}') if out!=NEW else None;print('film longer by',moved,'frames: whole new mix');sys.exit()
h=int(OFF*sr);M=m0[h:];n=min(len(M),len(m1));fr=np.ones(n,bool)
for a,b in win: fr[max(0,int((a-1)*sr)):int((b+1)*sr)]=0
x,y=M[:n][fr].ravel(),m1[:n][fr].ravel();g=float((x*y).sum()/(y*y).sum());print('new mix against the old one outside the lines: likeness %.3f'%float((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum())),'gain %.3f'%g)
R=m0.copy();k=int(.06*sr)
for a,b in win:
    p,q=int(a*sr),min(n,int(b*sr));f=np.ones(q-p);f[:k]=np.linspace(0,1,k);f[-k:]=np.linspace(1,0,k);R[h+p:h+q]=M[p:q]*(1-f[:,None])+g*m1[p:q]*f[:,None]
sf.write(f'{C}/{NEW}',R,sr,subtype='PCM_16');print('changed seconds',[(round(a+OFF,2),round(b+OFF,2)) for a,b in win],'frames',[(int((a+OFF)*24),int((b+OFF)*24)+1) for a,b in win])
