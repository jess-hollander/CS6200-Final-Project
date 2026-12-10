import pandas as pd, numpy as np, pickle, glob, json
from queries import Q
from sentence_transformers import SentenceTransformer
df=pd.read_parquet('postings_clean.parquet')
E=np.concatenate([np.load(f) for f in sorted(glob.glob('emb/*.npy'))]); assert len(E)==len(df)
m=SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
bm=pickle.load(open('bm25_top2000.pkl','rb'))
exp=df.formatted_experience_level.values; wt=df.formatted_work_type.values; rem=(df.remote_allowed==1).values
def ok(i,d):
    e=exp[i]; w=wt[i]
    ce = ('exp_ok' not in d) or pd.isna(e) or e in d['exp_ok']
    cw = ('wt_ok' not in d) or w in d['wt_ok']
    c = ((e in d['exp_ok']) or cw) if d.get('either') else (ce and cw)
    if d.get('remote'): c = c and rem[i]
    return c
def violates(i,d):  # metadata explicitly contradicts a stated requirement (missing level is not a violation)
    return not ok(i,d)
runs={}
for q,d in Q.items():
    b=list(bm[q][0])
    qe=m.encode([d['text']],normalize_embeddings=True)[0]; s=E@qe; dn=list(np.argsort(-s)[:2000])
    rr={}
    for r,i in enumerate(b): rr[i]=rr.get(i,0)+1/(60+r+1)
    for r,i in enumerate(dn): rr[i]=rr.get(i,0)+1/(60+r+1)
    hy=[i for i,_ in sorted(rr.items(),key=lambda x:-x[1])][:2000]
    for name,lst in [('BM25',b),('Dense',dn),('Hybrid',hy)]:
        runs[(q,name,'unfiltered')]=[int(i) for i in lst[:100]]
        runs[(q,name,'filtered')]=[int(i) for i in lst if ok(i,d)][:100]
pickle.dump(runs,open('runs.pkl','wb'))
# no-judgment diagnostics
rows=[]
for q,d in Q.items():
    for name in ['BM25','Dense','Hybrid']:
        u=runs[(q,name,'unfiltered')][:10]
        rows.append(dict(q=q,type=d['type'],system=name,viol10=sum(violates(i,d) for i in u),missing_exp10=sum(pd.isna(exp[i]) for i in u)))
    b10=set(runs[(q,'BM25','unfiltered')][:10]); d10=set(runs[(q,'Dense','unfiltered')][:10]); h10=set(runs[(q,'Hybrid','unfiltered')][:10])
    rows[-1]['overlap_bm25_dense10']=len(b10&d10); rows[-1]['hyb_from_bm25']=len(h10&b10); rows[-1]['hyb_from_dense']=len(h10&d10)
    rows[-1]['filter_pass_bm25top100']=sum(ok(i,d) for i in runs[(q,'BM25','unfiltered')][:100])
pd.DataFrame(rows).to_csv('diagnostics.csv',index=False); print(pd.DataFrame(rows).to_string())
