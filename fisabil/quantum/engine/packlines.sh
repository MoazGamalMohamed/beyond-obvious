#!/bin/sh
# packlines.sh LNN: the voice lines and the clock of a finished lecture in one file, without loss at less than half the size.
# Run it beside the folder LNN_build (tl.json, lines/*.wav, lines/lines.json); it writes LNN_build.tar with FLAC lines and compares every line with its original.
# To film again from it: tar xf LNN_build.tar; for f in LNN_build/lines/*.flac; do ffmpeg -v error -i $f ${f%.flac}.wav; done  (after slim.sh the lines are .opus: same command with .opus)
set -e
D=$1_build; T=$(mktemp -d); mkdir -p $T/$D/lines; cp $D/*.json $T/$D/; cp $D/lines/lines.json $T/$D/lines/
export D T
ls $D/lines | grep '\.wav$' | xargs -P 4 -I{} sh -c 'o=$T/$D/lines/$(basename {} .wav).flac; ffmpeg -v error -y -i $D/lines/{} -c:a flac -compression_level 8 $o
 [ "$(ffmpeg -v error -i $D/lines/{} -f md5 -)" = "$(ffmpeg -v error -i $o -c:a pcm_s16le -f md5 -)" ] || { echo "DIFFERENT {}"; exit 255; }'
tar cf $1_build.tar -C $T $D; rm -r $T; ls -la $1_build.tar
