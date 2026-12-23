# kg.sh push '{"fs-draw-1": [["G13","f213_family.py",360,600,16]], ...}' | kg.sh status "a b" | kg.sh fetch "a b"   (Kaggle processors, see kaggle_cpu.py)
cd /home/user/beyond-obvious; python3 - "$1" "$2" "$(git rev-parse HEAD)" <<'P'
import json,sys,time
a,s,h=sys.argv[1:]
json.dump(dict(act=a,sha=h,at=int(time.time()),sessions=json.loads(s) if a=="push" else s.split()),open('fisabil/film3d/jobs/kaggle.json','w'))
P
git add fisabil/film3d/jobs/kaggle.json; git commit -qm "Kaggle processors: $1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JeEgbpnTGhdaPyqa6mtcBK"; git push -q origin claude/project-thread-t2ase5 2>&1 | grep -v remote; git log --oneline -1
