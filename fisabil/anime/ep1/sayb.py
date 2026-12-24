# sayb.py lines.json OUT takes(0,1,2) [only 3,5]  -> OUT/NNN_k.wav   Same voices as say.py, but N lines are spoken at the same time (bvox.py; env N): about 5 times faster.
import sys,os,json,time,re
V=os.environ.get('VREF','/home/user/anim/voice/');J=json.load(open(sys.argv[1]))['lines'];o=sys.argv[2];os.makedirs(o,exist_ok=True)
K=[int(x) for x in sys.argv[3].split(',')];only={int(x) for x in sys.argv[4].split(',')} if len(sys.argv)>4 else None
cap=lambda t:min(220,int(6.25*(len(re.sub('[^\u0621-\u064a]','',t))*.17+2.5)))   # stops the endless talking after a line early (leakfix.sh cuts what is left)
Q=[dict(id=(k,i),text=f"({note}){tts}",ref=V+who+'_ref.wav',max=cap(tts)) for k in K for i,who,tts,show,note in J if not(only and i not in only) and not os.path.exists(f'{o}/{i:03d}_{k}.wav')]
if not Q: print('nothing to do');sys.exit()
import soundfile as sf,bvox
def done(job,w,sr,sec):
    k,i=job['id'];p=f'{o}/{i:03d}_{k}.wav';sf.write(p+'.part',w,sr,format='WAV');os.replace(p+'.part',p);print(k,i,round(len(w)/sr,1),round(sec),'all',round(time.time()-T0),flush=True)
T0=time.time();bvox.run(Q,done,1000*K[0]+Q[0]['id'][1]);print('done',round(time.time()-T0))
