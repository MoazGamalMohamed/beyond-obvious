# ci.sh "message" files... : copy from the working folder, commit, push
R=/home/user/beyond-obvious/fisabil/film3d; m="$1"; shift; cd /home/user/film3d; for f in "$@"; do cp $f $R/$f; done; cd $R; git add "$@"; git commit -qm "$m

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JeEgbpnTGhdaPyqa6mtcBK"; git push -q origin claude/project-thread-t2ase5 2>&1 | grep -iE "error|reject"; git log --oneline -1
