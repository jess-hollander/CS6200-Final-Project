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
# exact duplicates: same title, company and first 400 letters of description
df['dkey']=df.title.str.lower().str.strip()+'|'+df.company_name.fillna('').str.lower()+'|'+df.description.str.lower().str.replace(r'[^a-z]','',regex=True).str[:400]
df=df.drop_duplicates('dkey').reset_index(drop=True)
n3=len(df)
# near-duplicates: same title and company, and descriptions whose word 5-shingles overlap >= 90% (Jaccard).
# Catches the same job reposted for another city or date with small edits.
def shingles(s,k=5):
    w=re.findall(r'[a-z0-9]+',s.lower())
    return {' '.join(w[i:i+k]) for i in range(max(1,len(w)-k+1))}
grp=df.title.str.lower().str.strip()+'|'+df.company_name.fillna('').str.lower().str.strip()
drop=[]
for pos in grp.groupby(grp).indices.values():
    if len(pos)<2: continue
    kept=[]
    for p in sorted(pos):
        s=shingles(df.description.iat[p])
        if any(len(s&k)/len(s|k)>=0.9 for k in kept): drop.append(p)
        else: kept.append(s)
df=df.drop(index=drop).reset_index(drop=True)
n4=len(df)
df[['job_id','title','company_name','location','description','formatted_experience_level','formatted_work_type','remote_allowed','job_posting_url']].to_parquet('postings_clean.parquet')
print(dict(raw=n0,nonempty=n1,english=n2,dedup_exact=n3,dedup_near=n4))
