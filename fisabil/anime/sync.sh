#!/bin/bash
# sync.sh "message": copy the working files into the git worktree, commit, push
A=/home/user/anim; G=/home/user/sv/fisabil/anime; cp $A/src/*.js $G/src/; cp $A/{b.sh,b2.sh,tease.sh,redo.sh,render.js,render2.js,render3.js,join2.sh,chap.py,stills.js,stills2.js,sync.sh} $G/ 2>/dev/null; cp $A/ep1/*.py $A/ep1/*.sh $A/ep1/*.json $G/ep1/ 2>/dev/null
cd /home/user/sv && git add fisabil/anime && git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JeEgbrPE5BNznAzThXVinM" && git push -q -u origin claude/project-thread-wp3isv 2>&1 | tail -2; git log --oneline -1
