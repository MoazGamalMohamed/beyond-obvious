# f4re.sh CODE OLDRUN NEWRUN FILMDIR SCENE.py NN : old frames + redrawn frames on top, then finish the scene
C=$1; D=/tmp/film/$C; mkdir -p $D/fr
[ -f $D/old.ok ] || { find $D/z -name "*.ok" -delete 2>/dev/null; bash /tmp/tools/gha.sh $C $2; touch $D/old.ok; }
N=/tmp/film/${C}n; mkdir -p $N
gh api "repos/moazgamalmohamed/beyond-obvious/actions/runs/$3/artifacts?per_page=100" --jq ".artifacts[]|select(.name|startswith(\"m-$C-\"))|[.id,.name]|@tsv" | while read i n; do
 gh api repos/moazgamalmohamed/beyond-obvious/actions/artifacts/$i/zip > $N/$i.zip </dev/null && unzip -qo $N/$i.zip -d $N/fr </dev/null; rm -f $N/$i.zip; done
echo "$C new $(ls $N/fr | grep -c png)"; cp -f $N/fr/* $D/fr/ && find $N/fr -type f -delete
bash /tmp/finx.sh $4 $5 $C $6; echo "finx $?"; rm -f $D/old.ok
