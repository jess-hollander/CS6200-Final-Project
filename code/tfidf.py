# TF-IDF cosine-similarity baseline over title + description (same tokenizer as BM25).
# Sublinear tf (1 + log tf), smoothed idf, L2-normalized vectors, so the dot product is the cosine.
import pandas as pd, numpy as np, pickle, time
from sklearn.feature_extraction.text import TfidfVectorizer
from common import tok, load_postings
from queries import Q
df=load_postings()
t=time.time()
vec=TfidfVectorizer(tokenizer=tok,lowercase=False,token_pattern=None,sublinear_tf=True,dtype=np.float32)
X=vec.fit_transform(df.title+' '+df.description)
print('index',round(time.time()-t,1),'s  vocab',len(vec.vocabulary_))
out={}
for q,d in Q.items():
    s=(X@vec.transform([d['text']]).T).toarray().ravel(); idx=np.argsort(-s,kind='stable')[:2000]; out[q]=(idx,s[idx])
pickle.dump(out,open('tfidf_top2000.pkl','wb')); print('done',round(time.time()-t,1),'s')
