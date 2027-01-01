import json,numpy as np,soundfile as sf
R=json.load(open('lines/lines.json')); T=json.load(open('tl.json'))
for i,k in (('301',8),('302',5),('303',13),('406',5),('704',4)):
    x,s=sf.read(f'lines/{i}.wav',dtype='float32'); w=R[i]['w']; a,b=w[k-1][1],w[k][0]
    n=int(.01*s); e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')); m=e[int((a-.15)*s):int((b+.1)*s)]<.006
    # longest quiet run
    best=(0,0);st=None
    for j,v in enumerate(np.append(m,False)):
        if v and st is None: st=j
        if not v and st is not None:
            if j-st>best[1]-best[0]: best=(st,j)
            st=None
    o=int((a-.15)*s); qa,qb=o+best[0],o+best[1]; q=(qb-qa)/s; cut=max(0,q-.16); print(i,'gap',round(b-a,2),'silence',round(q,2),'cut',round(cut,2))
    c=int(cut*s); mid=(qa+qb)//2; y=np.concatenate([x[:mid-c//2],x[mid-c//2+c:],np.zeros(c,'float32')]); assert len(y)==len(x); sf.write(f'lines_fixed/{i}.wav',y,s,subtype='PCM_16')
    L=T['lines'][i]
    for j in range(k,len(L['w'])): L['w'][j]=[round(v-cut,3) for v in L['w'][j]]
json.dump(T,open('tl_cap.json','w'),ensure_ascii=False)
