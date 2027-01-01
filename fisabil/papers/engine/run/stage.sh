# stage.sh BLD NN : code package, notes and cover of lecture NN into work/stage/LNN (b.sh must have run)
W=/home/user/work; . $W/bld$1.sh; S=$W/stage/L$2; mkdir -p $S; cmp -s $W/n$2/notes.tex Q$2/notes/notes.tex || { echo "notes differ from the repository: build them again"; exit 1; }
cp $W/n$2/notes.pdf $S/L$2_notes.pdf; sh engine/codezip.sh Q$2 $W/n$2 $W/fonts $S/L$2_code.zip $W/res$2; node engine/poster.js $S/L$2_cover.jpg; ls -la $S
