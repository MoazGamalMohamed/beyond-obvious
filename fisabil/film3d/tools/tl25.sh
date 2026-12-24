# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F25W /tmp/film/V$n/plan.json /tmp/film/V$n/final FS-V$n > /tmp/film/V$n/scene.log 2>&1 || echo "V$n FAILED $(tail -1 /tmp/film/V$n/scene.log)"; tail -1 /tmp/film/V$n/scene.log; done
