# dhback.py epN TL VOD "lines" : takes cleaned clips back (the old clip and its place in vo.wav)
import sys,json,os,shutil,numpy as np,soundfile as sf
E,TL,V,L=sys.argv[1:5];T={l['i']:l for l in json.load(open(f'{E}/{TL}'))['lines']};D=f'{E}/{V}';vo,S=sf.read(D+'/vo.wav',dtype='float32')
for i in map(int,L.split()):
    y,_=sf.read(f'{D}/pre_dh/{i:02d}.wav',dtype='float32');z,_=sf.read(f'{D}/{i:02d}.wav',dtype='float32');c=int(T[i]['t0']*S);q=lambda a:float((vo[a:a+len(z)][::7]*z[::7]).sum()/np.sqrt((vo[a:a+len(z)][::7]**2).sum()*(z[::7]**2).sum()+1e-12))
    a=max(range(max(0,c-400),c+401),key=q);assert q(a)>.97,i;k=float((vo[a:a+len(z)]*z).sum()/(z*z).sum());vo[a:a+len(z)]+=k*(y-z);shutil.move(f'{D}/pre_dh/{i:02d}.wav',f'{D}/{i:02d}.wav');print('back',i)
sf.write(D+'/vo.wav',vo,S,subtype='PCM_16')
