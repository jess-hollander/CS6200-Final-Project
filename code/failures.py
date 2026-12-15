# Error analysis (A): pulls out failure cases to examine and explain.
#   python code/failures.py judging.xlsx [--systems BM25 Dense Hybrid] [--n 10]
# failure_cases.csv lists, for each query and system (unfiltered runs):
#   false positive: a posting graded 0 in the top 5
#   miss:           a posting graded 2 that is not in the top 10 (with its rank, or >100)
# with the posting's metadata and the grader's notes, plus an empty 'why' column to fill in.
# It also prints a shortlist of about n cases to explain: the highest-ranked false positives from the
# lowest-scoring query/system pairs, one per query, then the misses of those queries.
import argparse, pickle
import numpy as np, pandas as pd
from common import load_postings, load_qrels
from queries import Q

ap=argparse.ArgumentParser(); ap.add_argument('judged')
ap.add_argument('--systems',nargs='+',default=['BM25','Dense','Hybrid']); ap.add_argument('--n',type=int,default=10)
a=ap.parse_args()
df=load_postings(); qrels=load_qrels(a.judged,df); runs=pickle.load(open('runs.pkl','rb'))
J=pd.read_excel(a.judged,sheet_name='Judge here'); notes={(r.Query,int(r['Job ID'])):r.Notes for _,r in J.iterrows() if pd.notna(r.Notes)}

def ndcg(lst,q,k=10):
    G={i:g for (qq,i),g in qrels.items() if qq==q}
    dcg=sum((2**G.get(i,0)-1)/np.log2(r+2) for r,i in enumerate(lst[:k]))
    ideal=sorted(G.values(),reverse=True)[:k]; idcg=sum((2**g-1)/np.log2(r+2) for r,g in enumerate(ideal))
    return dcg/idcg if idcg else np.nan

rows=[]
for q in Q:
    rel2=[i for (qq,i),g in qrels.items() if qq==q and g==2]
    for s in a.systems:
        lst=runs.get((q,s,'unfiltered'))
        if lst is None: continue
        nd=ndcg(lst,q)
        def info(i,kind,rank):
            x=df.iloc[i]
            return dict(query=q,type=Q[q]['type'],system=s,run_nDCG10=round(nd,3) if nd==nd else None,kind=kind,rank=rank,
                        grade=qrels.get((q,i)),job_id=int(x.job_id),title=x.title,company=x.company_name,location=x.location,
                        level=x.formatted_experience_level,work_type=x.formatted_work_type,remote=x.remote_allowed==1,
                        grader_notes=notes.get((q,int(x.job_id)),''),why='')
        for r,i in enumerate(lst[:5]):
            if qrels.get((q,i))==0: rows.append(info(i,'false positive',r+1))
        for i in rel2:
            if i not in lst[:10]: rows.append(info(i,'miss',lst.index(i)+1 if i in lst else '>100'))
C=pd.DataFrame(rows)
if C.empty: raise SystemExit('no failure cases found (are there judgments?)')
C.to_csv('failure_cases.csv',index=False)
fp=C[C.kind=='false positive'].sort_values(['run_nDCG10','rank'])
short=fp.drop_duplicates('query').head(a.n)
if len(short)<a.n:
    short=pd.concat([short,C[(C.kind=='miss')&C['query'].isin(short['query'])].drop_duplicates('query').head(a.n-len(short))])
pd.set_option('display.width',200); pd.set_option('display.max_colwidth',40)
print(short[['query','type','system','run_nDCG10','kind','rank','title','level','work_type','grader_notes']].to_string(index=False))
print(len(C),'cases -> failure_cases.csv')
