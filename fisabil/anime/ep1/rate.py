# rate.py: is a line said too fast to be understood?   (moaz, Dec 25, frog film 4:27: "this sentence was not clear at all" = 16 syllables a second in one word)
#   timeline:  python3 ep1/rate.py epN [tl.json]            -> phrases over 8.2 syllables a second, words of 4+ syllables over 12.5, words of 3 over 13.5
#   raw takes: python3 ep1/rate.py epN raw FILE.wav:LINE ... -> syllables a second of the spoken part (pauses taken out)
import json,re,sys
V='\u064e\u064f\u0650\u064b\u064c\u064d'
syl=lambda w:max(1,sum(c in V for c in w)+w.count('آ'))
def main():
    n=sys.argv[1];J={l[0]:l for l in json.load(open(f'{n}/full.json'))['lines']}
    if len(sys.argv)>2 and sys.argv[2]=='raw':
        import soundfile as sf,numpy as np
        for a in sys.argv[3:]:
            f,i=a.rsplit(':',1);x,s=sf.read(f);x=x if x.ndim==1 else x.mean(1);h=s//100;m=len(x)//h;e=np.sqrt((x[:m*h].reshape(m,h)**2).mean(1));on=e>np.percentile(e,95)*.06
            d=on.sum()/100;k=sum(syl(w) for w in J[int(i)][2].split());print(f.split('/')[-2]+'/'+f.split('/')[-1],'line',i,'%.1f a second'%(k/max(d,.05)),'spoken %.2f'%d,'<<< too fast' if k/max(d,.05)>8 else '')
        return
    T=json.load(open(f'{n}/'+(sys.argv[2] if len(sys.argv)>2 else 'tl.json')));bad=0
    for l in sorted(T['lines'],key=lambda l:l['i']):
        t=J[l['i']][2].split();W=l['words'];S=l['show'].split()
        if len(t)!=len(W): continue
        a=0
        for k,w in enumerate(t):
            s=syl(w);d=max(.03,W[k][1]-W[k][0]-.06)
            if s/d>(12.5 if s>3 else 13.5) and s>2: bad+=1;print(l['i'],l['who'],'word',S[k],'%.1f'%(s/d),'|',l['show'])
            if re.search('[،.!؟:]$',w) or k==len(t)-1:
                s=sum(map(syl,t[a:k+1]));d=W[k][1]-W[a][0]
                if s>3 and s/max(d,.05)>8.2: bad+=1;print(l['i'],l['who'],'phrase',' '.join(S[a:k+1]),'%.1f'%(s/d),'|',l['show'])
                a=k+1
    print('too fast:',bad)
if __name__=="__main__": main()
