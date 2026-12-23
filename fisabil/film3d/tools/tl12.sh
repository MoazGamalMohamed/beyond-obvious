# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F12W /tmp/film/S$n/plan.json /tmp/film/S$n/final FS-S$n > /tmp/film/S$n/scene.log 2>&1 || echo "R$n FAILED $(tail -1 /tmp/film/S$n/scene.log)"; tail -1 /tmp/film/S$n/scene.log; done
