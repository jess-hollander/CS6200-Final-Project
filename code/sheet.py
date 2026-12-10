import pandas as pd, pickle, random, sys
from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import Font, Alignment, PatternFill
from queries import Q; from narr import N
df=pd.read_parquet('postings_clean.parquet'); runs=pickle.load(open('runs.pkl','rb'))
wb=Workbook(); ws=wb.active; ws.title='Judge here'
hdr=['Query','Job ID','Title','Company','Location','Level (dataset)','Work type (dataset)','Remote (dataset)','Description (first 1,500 chars)','LinkedIn link','Grade (0/1/2)','Notes']
ws.append(hdr); random.seed(7); n=0; counts={}
for q in Q:
    pool=[]
    for k,v in runs.items():
        if k[0]==q:
            for i in v[:10]:
                if i not in pool: pool.append(i)
    random.shuffle(pool); counts[q]=len(pool)
    for i in pool:
        x=df.iloc[i]
        ws.append([q,int(x.job_id),x.title,x.company_name,x.location,x.formatted_experience_level if pd.notna(x.formatted_experience_level) else '',x.formatted_work_type,'Yes' if x.remote_allowed==1 else '',x.description[:1500],x.job_posting_url,None,None]); n+=1
dv=DataValidation(type='list',formula1='"0,1,2"',allow_blank=True); ws.add_data_validation(dv); dv.add(f'K2:K{n+1}')
for c,w in zip('ABCDEFGHIJKL',[6,12,34,22,18,14,12,9,80,24,10,24]): ws.column_dimensions[c].width=w
for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='12343B')
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=(c.column==9),vertical='top')
    row[10].fill=PatternFill('solid',fgColor='FFF4D6')
ws.freeze_panes='C2'; ws.auto_filter.ref=f'A1:L{n+1}'
q2=wb.create_sheet('Queries'); q2.append(['Query','Text','Narrative (how to grade)'])
for q in Q: q2.append([q,Q[q]['text'],N[q]])
for c,w in zip('ABC',[6,60,110]): q2.column_dimensions[c].width=w
for r in q2.iter_rows(min_row=2):
    for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
g=wb.create_sheet('Scale'); 
for r in [['Grade','Meaning'],[2,'Highly relevant: matches skills, experience level and stated preferences'],[1,'Partially relevant: right field, weaker skill match or borderline level'],[0,'Not relevant: wrong field or breaks a stated requirement'],[],['Postings are shuffled within each query and do not show which system found them, so judging stays blind.']]: g.append(r)
g.column_dimensions['B'].width=90
wb.save(sys.argv[1]); print(n,counts)
