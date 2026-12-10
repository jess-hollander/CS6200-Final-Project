import pandas as pd, numpy as np, re, pickle, time
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS as SW
df=pd.read_parquet('postings_clean.parquet')
def tok(s): return [w for w in re.findall(r"[a-z0-9+#]+",s.lower()) if w not in SW]
t=time.time()
corpus=[tok(a+' '+b) for a,b in zip(df.title,df.description)]
bm=BM25Okapi(corpus,k1=1.2,b=0.75)
print('index',time.time()-t, 'avgdl',bm.avgdl)
from queries import Q
out={}
for q,d in Q.items():
    s=bm.get_scores(tok(d['text'])); idx=np.argsort(-s)[:2000]; out[q]=(idx,s[idx])
pickle.dump(out,open('bm25_top2000.pkl','wb')); print('done',time.time()-t)
