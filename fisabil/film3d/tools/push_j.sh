# push_j.sh FILE.json CAP "message" : start one drawing run from a ready job file
cd /home/user/beyond-obvious; python3 - "$1" "$2" <<'P'
import json,sys
d=json.load(open(sys.argv[1]));d["cap"]=int(sys.argv[2]);json.dump(d,open('fisabil/film3d/jobs/render.json','w'));print(sum(j['shards'] for j in d['jobs']),'shards')
P
cp /tmp/tools/push_j.sh fisabil/film3d/tools/; git add fisabil/film3d/jobs/render.json fisabil/film3d/tools/push_j.sh; git commit -qm "$3

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JeEgbpnTGhdaPyqa6mtcBK"; git push -q -u origin claude/project-thread-t2ase5 2>&1 | grep -v remote; git log --oneline -1
