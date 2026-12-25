# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F52W /tmp/film/M$n/plan.json /tmp/film/M$n/final FS-Lw$n > /tmp/film/M$n/scene.log 2>&1 || echo "n$n FAILED $(tail -1 /tmp/film/M$n/scene.log)"; tail -1 /tmp/film/M$n/scene.log; done
