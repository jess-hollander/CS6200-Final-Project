# Builds the collection and every run in order, skipping steps whose output already exists.
#   python code/build.py path/to/kaggle-folder           # first time
#   python code/build.py path/to/kaggle-folder --force   # rebuild everything
# Run from the repo root, like the other scripts.
import argparse, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = [  # (script, output it creates)
    ('clean.py', 'postings_clean.parquet'),
    ('bm25run.py', 'bm25_top2000.pkl'),
    ('tfidf.py', 'tfidf_top2000.pkl'),
    ('embed.py', None),   # resumable: skips the chunks already in emb/
    ('runall.py', 'runs.pkl'),
    ('tune.py', 'tuning_runs.pkl'),
]

ap = argparse.ArgumentParser()
ap.add_argument('kaggle_dir', help='folder that contains postings.csv')
ap.add_argument('--force', action='store_true', help='rebuild every output')
a = ap.parse_args()
if not os.path.exists(os.path.join(a.kaggle_dir, 'postings.csv')):
    sys.exit(f'postings.csv not found in {a.kaggle_dir}')
rebuilt = a.force
for script, out in STEPS:
    if out and os.path.exists(out) and not rebuilt:
        print(f'skip {script}: {out} exists')
        continue
    if out:
        rebuilt = True   # everything after a rebuilt step depends on it
    print(f'\n>> {script}', flush=True)
    t = time.time()
    args = [sys.executable, os.path.join(HERE, script)] + ([a.kaggle_dir] if script == 'clean.py' else [])
    if script == 'embed.py' and a.force and os.path.isdir('emb'):
        for f in os.listdir('emb'):
            os.remove(os.path.join('emb', f))
    subprocess.run(args, check=True)
    print(f'   {script} took {time.time() - t:.0f} s')
print('\nbuild done. Next: python code/sheet.py judging.xlsx')
