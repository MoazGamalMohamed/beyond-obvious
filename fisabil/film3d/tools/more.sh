# more.sh TAKES : record only the lines that still have no clean take
L=$(python3 -c "
import json;b=json.load(open('/tmp/film/F2W/best.json'));print(','.join(str(1001+i) for i in range(178) if str(i) not in b))")
LINES_=$L HF_HOME=/tmp/hfv HF_HUB_OFFLINE=1 /tmp/vx/bin/python /tmp/vcpu.py ${JOB:-/home/user/beyond-obvious/fisabil/film3d/jobs/F2/voice_job.json} /tmp/vout $1 999 > /tmp/vcpu_$1.log 2>&1
