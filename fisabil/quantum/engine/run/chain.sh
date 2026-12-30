# chain.sh BLD Q JOB TAG SHARE... : listen to these shares, then part.sh; ends with END in /tmp/part_BLD.txt
cd /home/user/work/voice3; B=$1; Q=$2; J=$3; T=$4; shift 4; rm -f /tmp/part_$B.txt; L=$(for i in "$@"; do echo $PWD/dl/$J-$i/$Q; done)
TH=4 bash ears2.sh $Q - $L > ears_$B$T.log 2>&1; bash /tmp/part.sh $B $Q $J $T > /tmp/part_$B.txt 2>&1; echo END >> /tmp/part_$B.txt
