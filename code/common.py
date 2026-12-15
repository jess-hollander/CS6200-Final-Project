# Shared helpers: tokenizer, collection loading and relevance judgments.
import re, sys
import pandas as pd
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS as SW

GRADE = 'Grade (0/1/2)'


def tok(s):
    """Lowercase, keep letters/digits/+/# (so C++ and C# survive), drop English stop words."""
    return [w for w in re.findall(r"[a-z0-9+#]+", s.lower()) if w not in SW]


def load_postings():
    return pd.read_parquet('postings_clean.parquet')


def load_judgments(path):
    """Graded rows of a judging workbook's 'Judge here' sheet."""
    J = pd.read_excel(path, sheet_name='Judge here')
    J = J.dropna(subset=[GRADE])
    J[GRADE] = J[GRADE].astype(int)
    J['Job ID'] = J['Job ID'].astype(int)
    return J


def load_qrels(path, df):
    """{(query, row index in df): grade}. Judged postings no longer in the collection are skipped."""
    J = load_judgments(path)
    jid = dict(zip(df.job_id.astype(int), range(len(df))))
    qrels, missing = {}, 0
    for q, j, g in zip(J.Query, J['Job ID'], J[GRADE]):
        if j in jid:
            qrels[(q, jid[j])] = g
        else:
            missing += 1
    if missing:
        print(f'warning: {missing} judged postings are not in postings_clean.parquet and were skipped', file=sys.stderr)
    return qrels
