# BM25 tuning (B+): title weight x k1 x b grid.
# Rebuilding rank_bm25 for every setting is slow, so this uses a sparse-matrix BM25 with the same
# formula as rank_bm25's BM25Okapi (same idf with the epsilon floor, same length normalization).
# With title weight 1, k1=1.2, b=0.75 it reproduces the baseline; the script checks this against
# bm25_top2000.pkl when that file exists.
# Title weight w counts every title token w times (the description counts once).
import pandas as pd, numpy as np, pickle, time, os
from sklearn.feature_extraction.text import CountVectorizer
from common import tok, load_postings
from queries import Q
TITLE_W=[1,2,3]; K1=[0.6,0.9,1.2,1.5,2.0]; B=[0.3,0.5,0.75,0.9]
df=load_postings(); t=time.time()
cv=CountVectorizer(tokenizer=tok,lowercase=False,token_pattern=None,dtype=np.float32)
A=cv.fit_transform(df.title+' '+df.description).tocsc()   # title + description counts
Tt=cv.transform(df.title).tocsc()                          # title counts
Td=(A-Tt).tocsc(); Td.eliminate_zeros()                    # description counts
V=cv.vocabulary_; N=A.shape[0]
dfreq=np.diff(A.indptr); del A
idf=np.log(N-dfreq+0.5)-np.log(dfreq+0.5)
idf[idf<0]=0.25*idf.mean()          # rank_bm25: negative idf -> epsilon * average idf
print('index',round(time.time()-t,1),'s')

def scores(TF,dl,avgdl,qt,k1,b):
    s=np.zeros(N); norm=k1*(1-b+b*dl/avgdl)
    for w in qt:
        j=V.get(w)
        if j is None: continue
        lo,hi=TF.indptr[j],TF.indptr[j+1]; rows=TF.indices[lo:hi]; tf=TF.data[lo:hi]
        s[rows]+=idf[j]*tf*(k1+1)/(tf+norm[rows])
    return s

qtok={q:tok(d['text']) for q,d in Q.items()}
runs={}
for w in TITLE_W:
    TF=(Td+w*Tt).tocsc(); dl=np.asarray(TF.sum(axis=1)).ravel(); avgdl=dl.mean()
    for k1 in K1:
        for b in B:
            name=f'BM25 tw={w} k1={k1} b={b}'
            for q in Q:
                runs[(q,name,'unfiltered')]=[int(i) for i in np.argsort(-scores(TF,dl,avgdl,qtok[q],k1,b),kind='stable')[:100]]
pickle.dump(runs,open('tuning_runs.pkl','wb'))
print(len(runs)//len(Q),'settings x',len(Q),'queries -> tuning_runs.pkl',round(time.time()-t,1),'s')

if os.path.exists('bm25_top2000.pkl'):
    # same top-100 scores as rank_bm25 (tied postings may swap places, so compare scores, not ids)
    base=pickle.load(open('bm25_top2000.pkl','rb'))
    TF=(Td+Tt).tocsc(); dl=np.asarray(TF.sum(axis=1)).ravel()
    same=[np.allclose(np.sort(scores(TF,dl,dl.mean(),qtok[q],1.2,0.75))[::-1][:100],base[(q,'raw')][1][:100]) for q in Q]
    print(f'check vs rank_bm25 baseline (tw=1 k1=1.2 b=0.75): same top-100 scores for {sum(same)}/{len(Q)} queries')
