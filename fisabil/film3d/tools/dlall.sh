gh api "repos/moazgamalmohamed/beyond-obvious/actions/runs/50900277712/artifacts?per_page=100" --jq '.artifacts[]|[.id,.name]|@tsv' | xargs -P 4 -L1 bash /tmp/tools/dl.sh
ls /tmp/film/fr2/c_*.png | wc -l
