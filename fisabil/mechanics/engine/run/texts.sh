# texts.sh BLD Q LNN : captions, chapters, sound mix
. /home/user/work/bld$1.sh; W=/home/user/work; S=$W/stage/$3; mkdir -p $S; python3 engine/srt.py $TMPD/full.json $TMPD/tl.json $S/$3_ar.srt | tail -1; python3 engine/srt.py $TMPD/full.json $TMPD/tl.json $S/$3_en.srt $2/en.txt | tail -1
python3 engine/chapters.py $TMPD/tl.json $2/publish.txt > $S/$3_publish.txt; grep -E "^[0-9]+:[0-9]" $S/$3_publish.txt; cp $2/script.txt $2/en.txt $S/; python3 engine/mix.py $2 $TMPD/tl.json $TMPD/lines $W/music $W/mix_$1.wav 2>&1 | tail -3
