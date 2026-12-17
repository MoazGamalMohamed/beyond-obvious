# resumable FS voicing queue: each job = CODE K OUTDIR [VARIANTS]; only lines without a final L??.json are voiced
cd /home/user/beyond-obvious/fisabil
export FS_VOICE_MODEL=/tmp/native_private/train/merged860 FS_VOICE_MODEL_E=/tmp/native_private/mtrain/mergedM3 FS_SSL_REF=1 HF_HUB_OFFLINE=1
while read code k out var lines; do
  [ -z "$code" ] && continue
  todo=$(python3 -c "
import sys,os;sys.path.insert(0,'.')
from fisabil_eps import EPS
want=[int(x) for x in '$lines'.split(',')] if '$lines' not in ('','-') else range(len(EPS['$code']['lines']))
print(','.join(str(i) for i in want if not os.path.exists('$out/L%02d.json'%i)))")
  [ -z "$todo" ] && continue
  if [ "$var" != "-" ]; then export FS_VARIANTS=$var FS_KEEP_CANDS=1; else unset FS_VARIANTS FS_KEEP_CANDS; fi
  echo "$(date -u +%H:%M) $code $todo"
  python3 -u -I fs_gate_voice.py $code $k $out $todo >> $out.log 2>&1
done < /tmp/gate/queue.txt
echo QUEUEDONE
