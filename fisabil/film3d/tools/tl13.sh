# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F13W /tmp/film/T$n/plan.json /tmp/film/T$n/final FS-T$n > /tmp/film/T$n/scene.log 2>&1 || echo "T$n FAILED $(tail -1 /tmp/film/T$n/scene.log)"; tail -1 /tmp/film/T$n/scene.log; done
