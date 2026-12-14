"""exit 0 when DIR holds finished takes of CODE voiced ONLY with the trained voices (moaz Dec 14 17:09Z):
FIXED present, every line json stamped, no line on the stock voice (the voicer refuses any
other untrained model, so a stamped model is a trained one).   python -I fs_takes_ok.py CODE DIR"""
import sys, os, json, glob
code, d = sys.argv[1], sys.argv[2]
if not os.path.exists(os.path.join(d, "FIXED")):
    sys.exit(1)
js = sorted(glob.glob(os.path.join(d, "L??.json")))
if not js:
    sys.exit(1)
for f in js:
    m = json.load(open(f)).get("model") or ""
    if not m or m == "stock":
        sys.exit(1)
sys.exit(0)
