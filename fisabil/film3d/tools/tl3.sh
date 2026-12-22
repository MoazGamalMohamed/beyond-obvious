# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F3W /tmp/film/H$n/plan.json /tmp/film/H$n/final FS-H$n > /tmp/film/H$n/scene.log 2>&1 || echo "H$n FAILED $(tail -1 /tmp/film/H$n/scene.log)"; tail -1 /tmp/film/H$n/scene.log; done
