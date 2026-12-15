# BM25 baseline (rank_bm25, k1=1.2, b=0.75) over title + description,
# run on the raw queries and on each query-processing variant (see queryproc.py).
import pandas as pd, numpy as np, pickle, time
from rank_bm25 import BM25Okapi
from common import tok, load_postings
from queries import Q
from queryproc import VARIANTS, process
df=load_postings()
t=time.time()
corpus=[tok(a+' '+b) for a,b in zip(df.title,df.description)]
bm=BM25Okapi(corpus,k1=1.2,b=0.75)
print('index',round(time.time()-t,1),'s  avgdl',round(bm.avgdl,1))
out={}
for q,d in Q.items():
    for v in VARIANTS:
        s=bm.get_scores(tok(process(d['text'],v))); idx=np.argsort(-s,kind='stable')[:2000]; out[(q,v)]=(idx,s[idx])
pickle.dump(out,open('bm25_top2000.pkl','wb')); print('done',round(time.time()-t,1),'s')
