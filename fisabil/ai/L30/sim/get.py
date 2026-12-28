"""get.py DIR : brings the texts of Lecture 30: the first file of the Arabic Wikipedia (dump of 1 November 2023, CC BY-SA, huggingface.co/datasets/wikimedia/wikipedia)
and the questions of TyDi QA (Clark et al., TACL 2020, Apache 2.0, huggingface.co/datasets/google-research-datasets/tydiqa)"""
import os, sys, urllib.request
os.makedirs(sys.argv[1], exist_ok=True); H = 'https://huggingface.co/datasets/'
for name, url in (('0.parquet', 'wikimedia/wikipedia/resolve/main/20231101.ar/train-00000-of-00007.parquet'),
                  *((f'secondary_task_{p}-00000-of-00001.parquet', f'google-research-datasets/tydiqa/resolve/main/secondary_task/{p}-00000-of-00001.parquet') for p in ('train', 'validation'))):
    p = os.path.join(sys.argv[1], name)
    if not os.path.exists(p): urllib.request.urlretrieve(H + url, p + '.part'); os.rename(p + '.part', p); print(name, os.path.getsize(p), flush=True)
