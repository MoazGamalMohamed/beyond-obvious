"""ckd.py SET SHORT(1NN) : detective clock: chosen takes trimmed -> tlx.py (voices, word times, mouths) -> fin1NN/, tlv1NN.json"""
import json,os,re,subprocess as sp,sys
S,n=sys.argv[1],int(sys.argv[2]);c=n-100;D=f'L/{S}';W=f'{D}/d{n}_';J=[l for l in json.load(open(f'L/{S}.json'))['lines'] if l[0]//100==c];P=json.load(open(D+'/pick.json'));PY='/tmp/w/vv/bin/python'
json.dump({'lines':J},open(f'{D}/d{n}.json','w'),ensure_ascii=False);os.makedirs(W+'0',exist_ok=True);os.makedirs(D+'/tr',exist_ok=True)
fs=[P[str(l[0])] for l in J];print(sp.run([PY,'trim.py',D+'/tr',*fs],capture_output=True,text=True).stdout)
for l,f in zip(J,fs): os.replace(f'{D}/tr/'+os.path.basename(f),f'{W}0/raw_{l[0]:02d}.wav')
json.dump(dict(take={str(l[0]):0 for l in J},lead=-.08,g=.18,gap={},tail=.6),open(f'{D}/pk{n}.json','w'))
r=sp.run([PY,'tlx.py',f'{D}/pk{n}.json'],env=dict(os.environ,LINES=f'{D}/d{n}.json',WP=W,OUT=f'fin{n}',TL=f'tlv{n}.json',TLTH='2',HF_HUB_OFFLINE='1'),capture_output=True,text=True);print(r.stdout[-400:],r.stderr[-500:] if r.returncode else '')
