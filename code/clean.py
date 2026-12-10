import pandas as pd, re, html, sys
D=sys.argv[1]
df=pd.read_csv(D+'/postings.csv')
n0=len(df)
df=df[df.description.notna() & (df.description.str.strip().str.len()>50)]
n1=len(df)
def strip(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
df['description']=df.description.map(strip); df['title']=df.title.fillna('').map(strip)
EN=set('the and to of a in for with you is are we our will be on as or this'.split())
def eng(s):
    w=re.findall(r'[a-z]+',s.lower()[:3000]);
    return len(w)>30 and sum(x in EN for x in w)/len(w)>0.12
df=df[df.description.map(eng)]
n2=len(df)
df['dkey']=df.title.str.lower().str.strip()+'|'+df.company_name.fillna('').str.lower()+'|'+df.description.str.lower().str.replace(r'[^a-z]','',regex=True).str[:400]
df=df.drop_duplicates('dkey')
n3=len(df)
df=df.reset_index(drop=True)
df[['job_id','title','company_name','location','description','formatted_experience_level','formatted_work_type','remote_allowed','job_posting_url']].to_parquet('postings_clean.parquet')
print(dict(raw=n0,nonempty=n1,english=n2,dedup=n3))
