# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F22W /tmp/film/D$n/plan.json /tmp/film/D$n/final FS-D$n > /tmp/film/D$n/scene.log 2>&1 || echo "D$n FAILED $(tail -1 /tmp/film/D$n/scene.log)"; tail -1 /tmp/film/D$n/scene.log; done
