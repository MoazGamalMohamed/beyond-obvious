# swap.sh BLD Q ID TAKE TAG : use another take of one line
cd /home/user/work/voice3; F=$(ls $PWD/dl/*/$2/$3_$4.flac | tail -1); python3 - $1 $3 $F <<'P'
import json,sys
b,i,f=sys.argv[1:]; p=f'pick{b}.json'; d=json.load(open(p)); k=[x for x in d if int(x)==int(i)][0]; print(d[k],'->',f); d[k]=f; json.dump(d,open(p,'w'),ensure_ascii=False); json.dump({k:f},open(f'pick{b}_s.json','w'))
P
. /home/user/work/bld$1.sh; HOWPUZZLE=$PWD/engine/voice HF_HUB_OFFLINE=1 TH=4 python3 engine/lines.py $TMPD/full.json /home/user/work/voice3/pick$1_s.json $TMPD/lines_$5 2>&1 | tail -1
