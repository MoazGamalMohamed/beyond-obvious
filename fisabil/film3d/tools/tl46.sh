# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F46W /tmp/film/u$n/plan.json /tmp/film/u$n/final FS-Lr$n > /tmp/film/u$n/scene.log 2>&1 || echo "n$n FAILED $(tail -1 /tmp/film/u$n/scene.log)"; tail -1 /tmp/film/u$n/scene.log; done
