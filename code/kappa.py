# Annotator agreement (A-): Cohen's kappa between two judging workbooks on the postings both graded.
#   python code/kappa.py judging.xlsx second.xlsx
# Prints agreement, Cohen's kappa (unweighted, linearly weighted, and binary relevant/not relevant),
# per-query kappa and the confusion matrix, and writes disagreements.csv for the two annotators to resolve.
# Write each resolved grade back into the main workbook before running evaluate.py.
import sys
import pandas as pd
from sklearn.metrics import cohen_kappa_score, confusion_matrix
from common import load_judgments, GRADE

A=load_judgments(sys.argv[1]); B=load_judgments(sys.argv[2])
M=A.merge(B[['Query','Job ID',GRADE,'Notes']],on=['Query','Job ID'],suffixes=(' A',' B'))
M=M[M.Query.isin(set(B.Query))]
if M.empty: sys.exit('no postings graded in both workbooks')
a,b=M[GRADE+' A'],M[GRADE+' B']
print(f'{len(M)} postings graded by both, queries: {", ".join(sorted(set(M.Query)))}')
print(f'exact agreement      {(a==b).mean():.3f}')
print(f'kappa (unweighted)   {cohen_kappa_score(a,b):.3f}')
print(f'kappa (linear wt.)   {cohen_kappa_score(a,b,weights="linear"):.3f}')
print(f'kappa (binary, >=1)  {cohen_kappa_score(a>=1,b>=1):.3f}')
for q,g in M.groupby('Query'):
    k=cohen_kappa_score(g[GRADE+' A'],g[GRADE+' B']) if g[GRADE+' A'].nunique()+g[GRADE+' B'].nunique()>2 else float('nan')
    print(f'  {q}: n={len(g)} agreement={(g[GRADE+" A"]==g[GRADE+" B"]).mean():.3f} kappa={k:.3f}')
print('confusion matrix (rows: A, columns: B, grades 0/1/2)')
print(pd.DataFrame(confusion_matrix(a,b,labels=[0,1,2]),index=[0,1,2],columns=[0,1,2]))
D=M[a!=b][['Query','Job ID','Title','Company','Level (dataset)',GRADE+' A',GRADE+' B','Notes A','Notes B']].copy()
D['Final grade']=''
D.to_csv('disagreements.csv',index=False); print(len(D),'disagreements -> disagreements.csv')
