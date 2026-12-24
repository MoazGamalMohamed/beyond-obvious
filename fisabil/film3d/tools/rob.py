# mend: robot lines whose voice effect came out broken (ffmpeg's vibrato starts from memory it never cleared). rob.py apply CODE ... : new line wavs, vo.wav, env
import json, os, sys, subprocess, numpy as np, soundfile as sf
exec([l for l in open('/tmp/tools/scene2.py') if l.startswith('ROB=')][0])
def fx(src, out):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',ROB,'-ac','1','-ar','48000',out],check=True)
for c in sys.argv[2:]:
    o=f'/tmp/film/{c}/final'; T=json.load(open(o+'/timeline.json')); pl=json.load(open(f'/tmp/film/{c}/plan.json')); tk={s[1]:s[2] for s in pl['seq'] if s[0] not in ('gap','knock')}
    F={'M':'1','G':'2','H':'3','I':'4','J':'5','L':'6','N':'7','O':'8','P':'9','Q':'10','R':'11','S':'12','T':'13','U':'14','V':'15','W':'16'}[c[0]]; D=f'/tmp/film/F{F}W'; vo=None
    for l in T['lines']:
        w=f"{o}/line_{l['i']:02d}.wav"
        if l['who']!='B' or not os.path.exists(w): continue
        x,_=sf.read(w,dtype='float32')
        if np.sqrt((x**2).mean())<.6: continue
        src=f"{D}/t_{tk[l['i']]}/line_{l['i']:02d}.wav"; n0=len(x)
        if sys.argv[1]!='apply': print(c,l['i'],l['tts'],round(l['t0'],2),os.path.exists(src)); continue
        fx(src,w); x,_=sf.read(w,dtype='float32'); r=np.sqrt((x**2).mean())
        if vo is None: vo,_=sf.read(o+'/vo.wav',dtype='float32'); vo=vo.copy()
        j=int(l['t0']*48000); m=min(n0,len(vo)-j); y=np.zeros(m,np.float32); y[:min(m,len(x))]=x[:m]; vo[j:j+m]=y
        pk=np.percentile(np.abs(x),99); e=T['env']['B']
        for f in range(int(l['t0']*24),min(len(e),int((l['t0']+len(x)/48000)*24)+1)):
            s=x[max(0,int((f/24-l['t0']-.02)*48000)):max(0,int((f/24-l['t0']+.03)*48000))]
            if len(s): e[f]=round(float(min(1,(np.sqrt((s**2).mean())/pk)*1.9)),2)
        print(c,l['i'],l['tts'],'len',n0,len(x),'rms',round(float(r),3))
    if vo is not None:
        sf.write(o+'/vo.wav',vo,48000,subtype='PCM_16'); json.dump(T,open(o+'/timeline.json','w'),ensure_ascii=False)
