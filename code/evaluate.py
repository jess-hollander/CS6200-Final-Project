# usage: python evaluate.py judged.xlsx  -> metrics per system x filter, unjudged counted as 0
import pandas as pd, numpy as np, pickle, sys
from queries import Q
df=pd.read_parquet('postings_clean.parquet'); runs=pickle.load(open('runs.pkl','rb'))
J=pd.read_excel(sys.argv[1],sheet_name='Judge here').dropna(subset=['Grade (0/1/2)'])
jid=dict(zip(df.job_id.astype(int),range(len(df))))
qrels={(r.Query,jid[int(r['Job ID'])]):int(r['Grade (0/1/2)']) for _,r in J.iterrows()}
def ndcg(lst,q,k=10):
    g=[qrels.get((q,i),0) for i in lst[:k]]; dcg=sum((2**x-1)/np.log2(r+2) for r,x in enumerate(g))
    ideal=sorted([v for (qq,_),v in qrels.items() if qq==q],reverse=True)[:k]; idcg=sum((2**x-1)/np.log2(r+2) for r,x in enumerate(ideal))
    return dcg/idcg if idcg else 0
def p10(lst,q): return np.mean([qrels.get((q,i),0)>=1 for i in lst[:10]])
def ap(lst,q):
    R=sum(1 for (qq,_),v in qrels.items() if qq==q and v>=1); h=0; s=0
    for r,i in enumerate(lst[:100]):
        if qrels.get((q,i),0)>=1: h+=1; s+=h/(r+1)
    return s/R if R else 0
rows=[]
for (q,sysn,f),lst in runs.items():
    rows.append(dict(query=q,type=Q[q]['type'],system=sysn,filter=f,nDCG10=ndcg(lst,q),P10=p10(lst,q),AP=ap(lst,q),unjudged10=sum((q,i) not in qrels for i in lst[:10])))
R=pd.DataFrame(rows); R.to_csv('per_query_metrics.csv',index=False)
print(R.groupby(['system','filter'])[['nDCG10','P10','AP','unjudged10']].mean().round(3))
print(R.groupby(['type','system','filter'])['nDCG10'].mean().unstack().round(3))
