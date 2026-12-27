"""get.py DIR : brings the first file of the Arabic Wikipedia (dump of 1 November 2023, CC BY-SA) from huggingface.co/datasets/wikimedia/wikipedia"""
import os, sys, urllib.request
os.makedirs(sys.argv[1], exist_ok=True); p = sys.argv[1] + '/0.parquet'
if not os.path.exists(p): urllib.request.urlretrieve('https://huggingface.co/datasets/wikimedia/wikipedia/resolve/main/20231101.ar/train-00000-of-00007.parquet', p + '.part'); os.rename(p + '.part', p)
