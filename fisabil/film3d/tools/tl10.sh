# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F10W /tmp/film/Q$n/plan.json /tmp/film/Q$n/final FS-Q$n > /tmp/film/Q$n/scene.log 2>&1 || echo "Q$n FAILED $(tail -1 /tmp/film/Q$n/scene.log)"; tail -1 /tmp/film/Q$n/scene.log; done
