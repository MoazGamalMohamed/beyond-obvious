# stagep.sh BLD PNN : run the ten tests again, code package and cover of a solution video into work/stage/PNN
W=/home/user/work; . $W/bld$1.sh; S=$W/stage/$2; O=$W/runs/$2; mkdir -p $S $O; python3 $2/run_all.py $O | tail -13; sh engine/codezip.sh $2 $O $W/fonts $S/$2_code.zip; node engine/poster.js $S/$2_cover.jpg; ls -la $S; unzip -l $S/$2_code.zip | awk '{print $4}' | tr '\n' ' '
