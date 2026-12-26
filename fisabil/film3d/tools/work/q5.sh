r(){ bash /tmp/tools/f4re.sh $1 $2 $3 $4 $5 $6 > /tmp/hh/f_$1.log 2>&1; }
r I09 51552884127 51740394768 film4_scenes f409_hit.py 09
r J02 51689626491 51858458262 film5_scenes f502_colours.py 02
r J03 51689626491 51858458262 film5_scenes f503_spots.py 03
r J04 51689626491 51858458262 film5_scenes f504_door.py 04
mkdir -p /tmp/film/J01/fr; bash /tmp/tools/gha.sh J01 51689626491; bash /tmp/tools/gha.sh J01 51713377130
cp /mnt/project-files/samples/fs_films_msa/film5_scenes/j01_extra/*.png /tmp/film/J01/fr/; touch /tmp/film/J01/old.ok
r J01 0 51858458262 film5_scenes f501_june.py 01; echo ALL > /tmp/hh/q5.done
