# End-to-end smoke test on synthetic postings, in a temporary folder.
#   python tests/smoke_test.py
# Runs build -> judging sheet -> random grades -> deeper judging -> second annotator -> kappa -> evaluate -> failures,
# and checks cleaning, grade carry-over, deeper judging, pool completeness and the BM25 tuning check.
# Uses a stand-in embedding model (tests/stub), so no model download; needs the other packages in requirements.txt.
# The grades are random, so the metric values mean nothing.
import os, random, subprocess, sys, tempfile
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.path.join(ROOT, 'code')
ENV = dict(os.environ, PYTHONPATH=os.path.join(ROOT, 'tests', 'stub'), PYTHONIOENCODING='utf-8')


def run(*args):
    r = subprocess.run([sys.executable, os.path.join(CODE, args[0]), *args[1:]], env=ENV,
                       capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        print(r.stdout, r.stderr)
        raise SystemExit(f'FAILED: {" ".join(args)}')
    return r.stdout


def make_postings(path):
    random.seed(0)
    titles = ['Software Engineer', 'Senior Backend Engineer', 'Data Analyst', 'Registered Nurse ICU', 'Marketing Manager',
              'HR Generalist', 'Mechanical Design Engineer', 'Senior Data Scientist', 'Bookkeeper', 'Director of Engineering',
              'Sales Development Representative', 'Senior Accountant', 'iOS Developer', 'Supply Chain Analyst',
              'Clinical Research Coordinator', 'Senior Product Designer', 'Customer Success Manager', 'Technical Writer',
              'Frontend Engineering Intern', 'SOC Analyst', 'Financial Analyst', 'Project Manager', 'Machine Learning Engineer',
              'DevOps Engineer', 'UX Designer', 'Technical Product Manager', 'IT Help Desk Technician']
    skills = ('python java spring sql tableau aws terraform kubernetes figma pytorch nlp transformers excel quickbooks '
              'solidworks cad swift swiftui sap hubspot react typescript siem api documentation renewals onboarding '
              'benefits icu night shift cpa gaap demand planning testing causal inference').split()
    filler = ('We are an equal opportunity employer and you will be part of a team that values the work we do for our '
              'customers and our community. The role is a great fit for people who are looking for growth in this field.')
    rows = []
    for i in range(600):
        t = random.choice(titles)
        d = f'<p>{t} role. You will work with {" ".join(random.sample(skills, 8))}. {random.randint(0, 10)}+ years. </p>' + filler
        rows.append(dict(job_id=1000 + i, title=t, company_name=f'Co{random.randint(1, 40)}',
                         location=random.choice(['Boston, MA', 'Austin, TX', 'New York, NY', 'Chicago, IL']), description=d,
                         formatted_experience_level=random.choice(['Entry level', 'Associate', 'Mid-Senior level', 'Director', 'Executive', 'Internship', None]),
                         formatted_work_type=random.choice(['Full-time', 'Part-time', 'Contract', 'Temporary', 'Internship']),
                         remote_allowed=random.choice([1.0, None]), job_posting_url=f'https://example.com/{i}'))
    rows.append(dict(rows[0], job_id=9001))                                                       # exact duplicate
    rows.append(dict(rows[1], job_id=9002, location='Denver, CO', description=rows[1]['description'] + ' Apply today.'))  # near duplicate
    rows.append(dict(rows[2], job_id=9003, description=''))                                       # empty
    rows.append(dict(rows[3], job_id=9004, description='Somos una empresa líder en tecnología y buscamos ingenieros con '
                     'experiencia en desarrollo de software para nuestro equipo en Madrid España durante todo el año'))  # not English
    pd.DataFrame(rows).to_csv(os.path.join(path, 'postings.csv'), index=False)


def grade(src, dst, seed, skew=('Q1', 'Q2', 'Q3')):
    import openpyxl
    wb = openpyxl.load_workbook(src); ws = wb['Judge here']; rnd = random.Random(seed)
    for r in ws.iter_rows(min_row=2):
        if r[10].value is None:
            r[10].value = rnd.choice([1, 2, 2, 0] if r[0].value in skew else [0, 0, 1, 2])
    wb.save(dst)


def check(cond, msg):
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond:
        raise SystemExit(1)


with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    os.mkdir('kaggle'); make_postings('kaggle')
    out = run('build.py', 'kaggle')
    df = pd.read_parquet('postings_clean.parquet')
    check(len(df) == 600 and not {9001, 9002, 9003, 9004} & set(df.job_id), 'cleaning drops the duplicate, near duplicate, empty and non-English postings')
    check('same top-100 scores for 25/25 queries' in out, 'tuned BM25 matches rank_bm25 at the default settings')

    run('sheet.py', 'judging.xlsx'); grade('judging.xlsx', 'judged1.xlsx', 1)
    out = run('sheet.py', 'judging2.xlsx', '--prev', 'judged1.xlsx')
    j1 = pd.read_excel('judged1.xlsx', 'Judge here'); j2 = pd.read_excel('judging2.xlsx', 'Judge here')
    m = j1.merge(j2, on=['Query', 'Job ID'], suffixes=('1', '2'))
    check(len(m) == len(j1) and (m['Grade (0/1/2)1'] == m['Grade (0/1/2)2']).all(), 'grades from --prev are kept')
    check(j2[j2.Status == 'new']['Grade (0/1/2)'].isna().all() and (j2.Status == 'new').any(), 'new pooled postings are added ungraded')
    deep = {l.split()[0] for l in out.splitlines() if l.strip().endswith('True')}
    check({'Q1', 'Q2', 'Q3'} <= deep, 'deeper judging added for queries with mostly relevant pools')
    grade('judging2.xlsx', 'judged2.xlsx', 2)

    run('sheet.py', 'second.xlsx', '--prev', 'judged2.xlsx', '--second', 'Q1,Q4')
    s = pd.read_excel('second.xlsx', 'Judge here')
    check(set(s.Query) == {'Q1', 'Q4'} and s['Grade (0/1/2)'].isna().all(), 'second-annotator sheet is blank and limited to its queries')
    grade('second.xlsx', 'second_g.xlsx', 3)
    out = run('kappa.py', 'judged2.xlsx', 'second_g.xlsx')
    check('kappa (unweighted)' in out and os.path.exists('disagreements.csv'), 'kappa runs and writes disagreements.csv')

    out = run('evaluate.py', 'judged1.xlsx')
    check('POOL NOT FULLY JUDGED' in out, 'evaluate warns when deeper-judging rows are still ungraded')
    out = run('evaluate.py', 'judged2.xlsx', '--md', 'results.md')
    check('pool fully judged' in out, 'evaluate confirms the pool is fully judged')
    R = pd.read_csv('per_query_metrics.csv')
    want = {'BM25', 'TF-IDF', 'Dense', 'Hybrid', 'BM25+strip', 'BM25+syn', 'BM25+strip+syn'}
    check(want <= set(R.system) and R['query'].nunique() == 25, 'all systems and 25 queries evaluated')
    check(os.path.getsize('results.md') > 0, 'Markdown summary written')
    run('evaluate.py', 'judged2.xlsx', '--runs', 'tuning_runs.pkl', '--out', 'tuning_metrics.csv')
    check(pd.read_csv('tuning_metrics.csv').system.nunique() == 60, 'all 60 tuning settings evaluated')
    run('failures.py', 'judged2.xlsx')
    check(os.path.exists('failure_cases.csv'), 'failure cases written')
    os.chdir(ROOT)
print('\nsmoke test passed')
