# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F44W /tmp/film/s$n/plan.json /tmp/film/s$n/final FS-Lp$n > /tmp/film/s$n/scene.log 2>&1 || echo "n$n FAILED $(tail -1 /tmp/film/s$n/scene.log)"; tail -1 /tmp/film/s$n/scene.log; done
