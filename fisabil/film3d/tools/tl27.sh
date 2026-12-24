# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F27W /tmp/film/b$n/plan.json /tmp/film/b$n/final FS-B$n > /tmp/film/b$n/scene.log 2>&1 || echo "b$n FAILED $(tail -1 /tmp/film/b$n/scene.log)"; tail -1 /tmp/film/b$n/scene.log; done
