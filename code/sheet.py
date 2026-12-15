# Builds the blind judging workbook from the pooled results.
#
#   python code/sheet.py judging.xlsx                         first pool
#   python code/sheet.py judging2.xlsx --prev judging.xlsx    keep every grade from judging.xlsx, add new postings,
#                                                             and add BM25 ranks 31-50 for any query where more than
#                                                             half of the judged pool is relevant (grade 1 or 2)
#   python code/sheet.py second.xlsx --prev judging.xlsx --second Q1,Q3
#                                                             blank sheet with only those queries, for the second
#                                                             annotator (agreement / Cohen's kappa, see kappa.py)
#
# Pool per query (POOL below): BM25 top 30, TF-IDF top 15, Dense top 20, Hybrid top 10, and the top 10 of each
# filtered run. Postings are shuffled within each query and nothing shows which system found them.
import argparse, random
import pandas as pd
from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import Font, Alignment, PatternFill
from common import load_postings, GRADE
from queries import Q
from narr import N
from pooling import pool_ids, needs_deep
import pickle

HDR=['Query','Job ID','Title','Company','Location','Level (dataset)','Work type (dataset)','Remote (dataset)',
     'Description (first 1,500 chars)','LinkedIn link',GRADE,'Notes','Status']

ap=argparse.ArgumentParser()
ap.add_argument('out'); ap.add_argument('--prev',help='earlier judging workbook whose grades are kept')
ap.add_argument('--second',help='comma-separated queries for a blank second-annotator sheet')
a=ap.parse_args()

df=load_postings(); runs=pickle.load(open('runs.pkl','rb'))
jid=dict(zip(df.job_id.astype(int),range(len(df))))

prev={}   # (query, job id) -> row as a list in HDR order
if a.prev:
    P=pd.read_excel(a.prev,sheet_name='Judge here')
    for c in HDR:
        if c not in P: P[c]=None
    for _,r in P.iterrows():
        prev[(r.Query,int(r['Job ID']))]=[None if pd.isna(r[c]) else r[c] for c in HDR]

def pool(q):
    graded=[r[10] for (qq,_),r in prev.items() if qq==q and r[10] is not None]
    deep=needs_deep(graded)
    return pool_ids(runs,q,deep),deep,len(graded)

def row(q,i):
    x=df.iloc[i]
    return [q,int(x.job_id),x.title,x.company_name,x.location,
            x.formatted_experience_level if pd.notna(x.formatted_experience_level) else '',
            x.formatted_work_type,'Yes' if x.remote_allowed==1 else '',x.description[:1500],x.job_posting_url,None,None,'new']

queries=[s.strip() for s in a.second.split(',')] if a.second else list(Q)
random.seed(7 if not a.second else 11)
rows=[]; report=[]
for q in queries:
    ids,deep,ngraded=pool(q)
    old=[r[:] for (qq,_),r in prev.items() if qq==q]
    for r in old: r[12]=''
    oldids={r[1] for r in old}
    new=[row(q,i) for i in ids if int(df.job_id.iat[i]) not in oldids]
    random.shuffle(new)
    if a.second:            # second annotator: same postings, no grades or notes, own shuffle
        allr=old+new
        for r in allr: r[10]=None; r[11]=None; r[12]=''
        random.shuffle(allr); rows+=allr
    else:
        rows+=old+new
    report.append(dict(query=q,already_judged=ngraded,new_rows=len(new),deep_judging=deep))

wb=Workbook(); ws=wb.active; ws.title='Judge here'; ws.append(HDR)
for r in rows: ws.append(r)
n=len(rows)
dv=DataValidation(type='list',formula1='"0,1,2"',allow_blank=True); ws.add_data_validation(dv); dv.add(f'K2:K{n+1}')
for c,w in zip('ABCDEFGHIJKLM',[6,12,34,22,18,14,12,9,80,24,10,24,8]): ws.column_dimensions[c].width=w
for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='12343B')
for r in ws.iter_rows(min_row=2):
    for c in r: c.alignment=Alignment(wrap_text=(c.column==9),vertical='top')
    if r[10].value is None: r[10].fill=PatternFill('solid',fgColor='FFF4D6')
ws.freeze_panes='C2'; ws.auto_filter.ref=f'A1:M{n+1}'
q2=wb.create_sheet('Queries'); q2.append(['Query','Text','Narrative (how to grade)'])
for q in queries: q2.append([q,Q[q]['text'],N[q]])
for c,w in zip('ABC',[6,60,110]): q2.column_dimensions[c].width=w
for r in q2.iter_rows(min_row=2):
    for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
g=wb.create_sheet('Scale')
for r in [['Grade','Meaning'],[2,'Highly relevant: matches skills, experience level and stated preferences'],
          [1,'Partially relevant: right field, weaker skill match or borderline level'],
          [0,'Not relevant: wrong field or breaks a stated requirement'],[],
          ['Postings are shuffled within each query and do not show which system found them, so judging stays blind.'],
          ['Status "new" marks postings added since the previous workbook. Yellow grade cells still need a grade.']]: g.append(r)
g.column_dimensions['B'].width=90
wb.save(a.out)
R=pd.DataFrame(report); print(R.to_string(index=False)); print(n,'rows ->',a.out,'|',sum(r[10] is None for r in rows),'need grading')
