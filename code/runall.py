# Builds every evaluated run (top 100 per query) and saves runs.pkl, keyed (query, system, filter):
#   BM25, TF-IDF, Dense, Hybrid (RRF of BM25 + Dense), and BM25+strip / +syn / +strip+syn (query processing).
#   BM25, Dense and Hybrid also get a 'filtered' run that drops postings whose metadata breaks a stated requirement.
import pandas as pd, numpy as np, pickle, glob
from common import load_postings
from queries import Q
from queryproc import VARIANTS
from sentence_transformers import SentenceTransformer
df=load_postings()
E=np.concatenate([np.load(f) for f in sorted(glob.glob('emb/*.npy'))]); assert len(E)==len(df)
m=SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
bm=pickle.load(open('bm25_top2000.pkl','rb')); tf=pickle.load(open('tfidf_top2000.pkl','rb'))
exp=df.formatted_experience_level.values; wt=df.formatted_work_type.values; rem=(df.remote_allowed==1).values
def ok(i,d):
    e=exp[i]; w=wt[i]
    ce = ('exp_ok' not in d) or pd.isna(e) or e in d['exp_ok']
    cw = ('wt_ok' not in d) or w in d['wt_ok']
    c = ((e in d['exp_ok']) or cw) if d.get('either') else (ce and cw)
    if d.get('remote'): c = c and rem[i]
    return c
def rrf(*lists,k=60):
    s={}
    for lst in lists:
        for r,i in enumerate(lst): s[i]=s.get(i,0)+1/(k+r+1)
    return [i for i,_ in sorted(s.items(),key=lambda x:-x[1])]
FILTERED={'BM25','Dense','Hybrid'}
runs={}
for q,d in Q.items():
    b=[int(i) for i in bm[(q,'raw')][0]]
    t=[int(i) for i in tf[q][0]]
    qe=m.encode([d['text']],normalize_embeddings=True)[0]; dn=[int(i) for i in np.argsort(-(E@qe))[:2000]]
    systems={'BM25':b,'TF-IDF':t,'Dense':dn,'Hybrid':rrf(b,dn)[:2000]}
    for v in VARIANTS:
        if v!='raw': systems['BM25+'+v]=[int(i) for i in bm[(q,v)][0]]
    for name,lst in systems.items():
        runs[(q,name,'unfiltered')]=lst[:100]
        if name in FILTERED: runs[(q,name,'filtered')]=[i for i in lst if ok(i,d)][:100]
pickle.dump(runs,open('runs.pkl','wb'))
# diagnostics that need no judgments
rows=[]
for q,d in Q.items():
    b10=set(runs[(q,'BM25','unfiltered')][:10]); d10=set(runs[(q,'Dense','unfiltered')][:10])
    for name in ['BM25','TF-IDF','Dense','Hybrid']:
        u=runs[(q,name,'unfiltered')]
        rows.append(dict(q=q,type=d['type'],system=name,
            viol10=sum(not ok(i,d) for i in u[:10]),            # top 10 whose metadata breaks a stated requirement
            missing_exp10=sum(pd.isna(exp[i]) for i in u[:10]),  # top 10 with no experience level
            pass_top100=sum(ok(i,d) for i in u),                 # top 100 that pass the filter
            overlap_bm25_10=len(set(u[:10])&b10), overlap_dense_10=len(set(u[:10])&d10)))
D=pd.DataFrame(rows); D.to_csv('diagnostics.csv',index=False); print(D.to_string())
