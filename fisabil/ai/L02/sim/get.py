"""get.py OUTDIR : brings the handwritten Arabic digits MADBase (S. Abdelazeem, E. El-Sherif, The American University in Cairo; 700 writers, the writers of the
test do not appear in the training) from huggingface.co/datasets/MagedSaeed/MADBase and stores them as train.npz and test.npz (X = pictures of 28 x 28, y = digit)."""
import io, os, sys, urllib.request
import numpy as np, pyarrow.parquet as pq
from PIL import Image

out = sys.argv[1]; os.makedirs(out, exist_ok=True); U = 'https://huggingface.co/datasets/MagedSaeed/MADBase/resolve/main/data/'
for s, name in dict(train='train-00000-of-00001-360de881cb44d5d5', test='test-00000-of-00001-4fb8430c739afd62').items():
    p = f'{out}/{s}.parquet'
    if not os.path.exists(p): urllib.request.urlretrieve(U + name + '.parquet', p)
    t = pq.read_table(p).to_pydict(); X = np.array([np.array(Image.open(io.BytesIO(d['bytes'])).convert('L')) for d in t['image']], np.uint8); y = np.array(t['label'], np.uint8)
    np.savez_compressed(f'{out}/{s}.npz', X=X, y=y); print(s, X.shape, np.bincount(y))
