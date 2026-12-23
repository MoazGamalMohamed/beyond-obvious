# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F18W /tmp/film/Y$n/plan.json /tmp/film/Y$n/final FS-Y$n > /tmp/film/Y$n/scene.log 2>&1 || echo "Y$n FAILED $(tail -1 /tmp/film/Y$n/scene.log)"; tail -1 /tmp/film/Y$n/scene.log; done
