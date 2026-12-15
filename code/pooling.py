# Pooling rules from the grade contract, shared by sheet.py (builds the pool) and evaluate.py (checks it is judged).
#   B:  BM25 top 30, TF-IDF top 15
#   A-: Dense top 20
#   A:  Hybrid top 10, and the top 10 of each filtered run (filtered vs unfiltered comparison)
#   B+: BM25 ranks 31-50 for any query where more than half of the judged pool is relevant (grade 1 or 2)
POOL = {('BM25', 'unfiltered'): 30, ('TF-IDF', 'unfiltered'): 15, ('Dense', 'unfiltered'): 20,
        ('Hybrid', 'unfiltered'): 10, ('BM25', 'filtered'): 10, ('Dense', 'filtered'): 10, ('Hybrid', 'filtered'): 10}
DEEP = (30, 50)


def needs_deep(grades):
    """grades: the query's judged grades. True when more than half are relevant."""
    grades = [g for g in grades if g is not None]
    return len(grades) > 0 and sum(int(g) >= 1 for g in grades) / len(grades) > 0.5


def pool_ids(runs, q, deep=False):
    """Row indices pooled for query q, in pooling order, without repeats."""
    ids = []
    for (s, f), k in POOL.items():
        for i in runs.get((q, s, f), [])[:k]:
            if i not in ids:
                ids.append(i)
    if deep:
        for i in runs[(q, 'BM25', 'unfiltered')][DEEP[0]:DEEP[1]]:
            if i not in ids:
                ids.append(i)
    return ids
