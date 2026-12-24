#!/bin/bash
# sync.sh "message": copy the working files into the git worktree, commit, push
A=/home/user/anim; G=/home/user/sv/fisabil/anime; cp $A/src/*.js $G/src/; cp $A/{b.sh,b2.sh,tease.sh,redo.sh,render.js,render2.js,render3.js,join2.sh,chap.py,chap2.py,chap3.py,chapg.py,one.js,th.js,sheet.sh,stl2.sh,stlt.sh,stl.sh,stills.js,stills2.js,sync.sh,regroup.js,splitfilm.js,joinf.sh,swapsnd.sh} $G/ 2>/dev/null; cp $A/{stills4.js,hashp.js,serve.py,page.html} $G/ 2>/dev/null; cp $A/ep1/*.py $A/ep1/*.sh $A/ep1/*.json $G/ep1/ 2>/dev/null; mkdir -p $G/ep1/tools; cp $A/ep1/tools/* $G/ep1/tools/; for e in $(seq 2 60); do [ -d $A/ep$e ] && mkdir -p $G/ep$e && cp $A/ep$e/*.py $A/ep$e/*.json $A/ep$e/*.txt $G/ep$e/ 2>/dev/null; done; mkdir -p $G/voice/ep2; cp $A/voice/ep2/[AR]_ref.wav $G/voice/ep2/
cp $A/t[0-9]*.sh $A/shotlist.js $A/setup.sh $G/ 2>/dev/null; mkdir -p $G/pub; cp $A/pub/*.txt $G/pub/ 2>/dev/null
cd /home/user/sv && export GIT_NO_LAZY_FETCH=1 && git add fisabil/anime && git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JeEgbrPE5BNznAzThXVinM" && git push -q -u origin claude/project-thread-wp3isv 2>&1 | tail -2; git log --oneline -1
