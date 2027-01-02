# hearlist.sh BLD Q "ids": free transcription of the chosen takes, printed under the text
cd /home/user/beyond-obvious/fisabil/mechanics; O=/tmp/hl_$1.txt
HF_HUB_OFFLINE=1 python3 -u /tmp/hear.py $(python3 -c "
import json;d=json.load(open('/home/user/work/voice3/pick$1.json'));print(' '.join(d[i] for i in '$3'.split()))") > $O 2>/dev/null; echo END >> $O
