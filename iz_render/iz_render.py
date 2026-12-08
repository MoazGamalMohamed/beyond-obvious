import sys, os, json, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iz_engine
ap = argparse.ArgumentParser()
ap.add_argument("audio"); ap.add_argument("--aligned", required=True)
ap.add_argument("--config", required=True); ap.add_argument("--out", required=True)
a = ap.parse_args()
iz_engine.build(a.audio, a.aligned, json.load(open(a.config)), a.out)
