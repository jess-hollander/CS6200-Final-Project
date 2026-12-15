# usage: python code/evaluate.py judging.xlsx [--runs runs.pkl tuning_runs.pkl] [--out per_query_metrics.csv] [--md results.md]
# nDCG@10, P@10 and AP (MAP when averaged) per query, system and filter setting. Grades 1 and 2 count as relevant
# for P@10 and AP; nDCG uses the graded gain 2^g - 1. Unjudged postings count as not relevant; unjudged10 shows how
# many of each top 10 are unjudged, and nDCG10_cond is nDCG@10 on the list with unjudged postings removed
# (condensed list), a check for runs that were not pooled (query processing and tuning runs).
# Queries with no relevant judged posting are left out of the averages.
# It first checks that every pooled posting (pooling.py) is judged, and lists the queries where some are not.
import argparse, os, pickle
import numpy as np, pandas as pd
from common import load_postings, load_qrels
from queries import Q, has_filter
from pooling import pool_ids, needs_deep

ap=argparse.ArgumentParser(); ap.add_argument('judged')
ap.add_argument('--runs',nargs='+',default=['runs.pkl']); ap.add_argument('--out',default='per_query_metrics.csv')
ap.add_argument('--md',help='also write the summary tables as Markdown to this file')
a=ap.parse_args()
df=load_postings(); qrels=load_qrels(a.judged,df)
byq={}
for (q,i),g in qrels.items(): byq.setdefault(q,{})[i]=g

def ndcg(lst,q,k=10):
    J=byq.get(q,{}); dcg=sum((2**J.get(i,0)-1)/np.log2(r+2) for r,i in enumerate(lst[:k]))
    ideal=sorted(J.values(),reverse=True)[:k]; idcg=sum((2**g-1)/np.log2(r+2) for r,g in enumerate(ideal))
    return dcg/idcg if idcg else np.nan
def p10(lst,q): J=byq.get(q,{}); return np.mean([J.get(i,0)>=1 for i in lst[:10]])
def ap_(lst,q,depth=100):
    J=byq.get(q,{}); R=sum(g>=1 for g in J.values()); h=s=0
    for r,i in enumerate(lst[:depth]):
        if J.get(i,0)>=1: h+=1; s+=h/(r+1)
    return s/R if R else np.nan

pd.set_option('display.width',200); pd.set_option('display.max_columns',None)
tables=[]   # (title, DataFrame) for --md

# 1. is the pool fully judged?
if os.path.exists('runs.pkl'):
    main=pickle.load(open('runs.pkl','rb'))
    comp=[]
    for q in Q:
        J=byq.get(q,{}); deep=needs_deep(list(J.values())); ids=pool_ids(main,q,deep)
        comp.append(dict(query=q,pooled=len(ids),judged=sum(i in J for i in ids),unjudged=sum(i not in J for i in ids),deep_judging=deep))
    C=pd.DataFrame(comp)
    todo=C[C.unjudged>0]
    if len(todo):
        print(f'POOL NOT FULLY JUDGED: {int(todo.unjudged.sum())} pooled postings in {len(todo)} queries have no grade.')
        print('Run sheet.py --prev with your graded workbook, grade the new rows, and evaluate again.')
        print(todo.to_string(index=False))
    else:
        print(f'pool fully judged: {int(C.pooled.sum())} postings across {len(C)} queries ({int(C.deep_judging.sum())} with deeper judging)')
    tables.append(('Judging pool',C.set_index('query')))

# 2. metrics
rows=[]
for path in a.runs:
    for (q,sysn,f),lst in pickle.load(open(path,'rb')).items():
        J=byq.get(q,{})
        rows.append(dict(query=q,type=Q[q]['type'],level=Q[q]['level'],has_filter=has_filter(Q[q]),system=sysn,filter=f,
            nDCG10=ndcg(lst,q),P10=p10(lst,q),AP=ap_(lst,q),nDCG10_cond=ndcg([i for i in lst if i in J],q),
            unjudged10=sum(i not in J for i in lst[:10]),judged=any(g>=1 for g in J.values())))
R=pd.DataFrame(rows); R.to_csv(a.out,index=False)
E=R[R.judged]
skipped=sorted(set(R['query'])-set(E['query']),key=lambda q:int(q[1:]))
if skipped: print('no relevant judgments yet, left out of averages:',', '.join(skipped))
if E.empty: raise SystemExit('no judged queries to evaluate')
cols=['nDCG10','P10','AP','nDCG10_cond','unjudged10']
T=E.groupby(['system','filter'])[cols].mean().sort_values('nDCG10',ascending=False).round(3).rename(columns={'AP':'MAP'})
tables.append((f'All systems, mean over {E["query"].nunique()} queries',T))
tables.append(('nDCG@10 by query type',E.pivot_table(index=['system','filter'],columns='type',values='nDCG10',aggfunc='mean').round(3)))
tables.append(('nDCG@10 by level the candidate wants',E.pivot_table(index=['system','filter'],columns='level',values='nDCG10',aggfunc='mean').round(3)))
F=E[E.has_filter & E.system.isin(set(E[E['filter']=='filtered'].system))]
if len(F):
    FT=F.pivot_table(index='system',columns='filter',values=['nDCG10','P10'],aggfunc='mean').round(3)
    FT.columns=[f'{m} {f}' for m,f in FT.columns]
    tables.append(('Filtered vs unfiltered (queries that state a level, work type or remote requirement)',FT))
if E.system.isin(['BM25','TF-IDF','Dense','Hybrid']).any():
    PQ=E[E['filter']=='unfiltered'].pivot_table(index='query',columns='system',values='nDCG10').round(3)
    PQ=PQ.reindex(sorted(PQ.index,key=lambda q:int(q[1:])))
    tables.append(('Per-query nDCG@10 (unfiltered)',PQ))
for title,t in tables[1:]:
    print(f'\n== {title} ==\n{t}')
print('\nper-query table ->',a.out)

def md(t):
    t=t.reset_index() if not isinstance(t.index,pd.RangeIndex) else t
    head='| '+' | '.join(map(str,t.columns))+' |\n|'+'---|'*len(t.columns)+'\n'
    return head+''.join('| '+' | '.join('' if pd.isna(v) else str(v) for v in r)+' |\n' for r in t.itertuples(index=False))
if a.md:
    with open(a.md,'w',encoding='utf-8') as f:
        f.write(f'# Results\n\nJudgments: `{a.judged}`. Runs: {", ".join(a.runs)}. MAP is the mean of AP cut off at rank 100.\n')
        for title,t in tables: f.write(f'\n## {title}\n\n{md(t)}')
    print('summary tables ->',a.md)
