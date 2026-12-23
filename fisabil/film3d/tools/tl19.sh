# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F19W /tmp/film/A$n/plan.json /tmp/film/A$n/final FS-A$n > /tmp/film/A$n/scene.log 2>&1 || echo "A$n FAILED $(tail -1 /tmp/film/A$n/scene.log)"; tail -1 /tmp/film/A$n/scene.log; done
