# f4re.sh CODE OLDRUN NEWRUN[,NEWRUN2] FILMDIR SCENE.py NN : old frames + redrawn frames on top (last run wins), then finish the scene
# EXTRA=folder : more old frames put in before the redrawn ones
C=$1; D=/tmp/film/$C; mkdir -p $D/fr
[ -f $D/old.ok ] || { find $D/z -name "*.ok" -delete 2>/dev/null; for O in ${2//,/ }; do bash /tmp/tools/gha.sh $C $O; done; touch $D/old.ok; }
[ -n "$EXTRA" ] && cp -f $EXTRA/* $D/fr/
for W in ${3//,/ }; do
N=/tmp/film/${C}n; mkdir -p $N/fr
gh api "repos/moazgamalmohamed/beyond-obvious/actions/runs/$W/artifacts?per_page=100" --jq ".artifacts[]|select(.name|startswith(\"m-$C-\"))|[.id,.name]|@tsv" | while read i n; do
 gh api repos/moazgamalmohamed/beyond-obvious/actions/artifacts/$i/zip > $N/$i.zip </dev/null && unzip -qo $N/$i.zip -d $N/fr </dev/null; rm -f $N/$i.zip; done
echo "$C new $W $(ls $N/fr | grep -c png)"; [ -n "$(ls $N/fr)" ] && cp -f $N/fr/* $D/fr/ && find $N/fr -type f -delete
done
bash /tmp/finx.sh $4 $5 $C $6; echo "finx $?"; rm -f $D/old.ok
