# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F20W /tmp/film/B$n/plan.json /tmp/film/B$n/final FS-B$n > /tmp/film/B$n/scene.log 2>&1 || echo "B$n FAILED $(tail -1 /tmp/film/B$n/scene.log)"; tail -1 /tmp/film/B$n/scene.log; done
