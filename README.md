# CS6200 Final Project: Ranking Job Postings for a Candidate

Jessica Hollander & Katherine Dong

A candidate describes their skills, experience level and preferences (role, location, remote work, schedule) in plain language. The system ranks job postings so that postings meeting all of these come first, and pushes down postings that share keywords but break a requirement, such as a senior role shown to a new graduate.

This repo holds only the retrieval and ranking component. There is no user interface.

## Data

The postings come from the [LinkedIn Job Postings (2023–2024)](https://www.kaggle.com/datasets/arshkon/linkedin-job-postings) dataset on Kaggle: about 124,000 postings. Download it and note the folder that contains `postings.csv`. The dataset is not stored in this repo.

`clean.py` builds the indexed collection from it:

1. Drops postings with an empty description or one shorter than 50 characters.
2. Strips HTML tags and entities and collapses whitespace in titles and descriptions.
3. Keeps English postings: a description counts as English if it has more than 30 words and more than 12% of them are common English function words.
4. Removes duplicates that have the same title, the same company and the same first 400 letters of description (case and punctuation ignored).
5. Keeps only the fields the system uses: job id, title, company, location, description, experience level, work type, remote flag and LinkedIn URL.

The script prints how many postings remain after each step.

## Systems

| System | How it ranks | Code |
|---|---|---|
| BM25 | `rank_bm25` Okapi BM25 (k1 = 1.2, b = 0.75) over title + description. Lowercased, split into tokens of letters, digits, `+` and `#` (so `C++` and `C#` survive), with scikit-learn's English stop words removed. | `bm25run.py` |
| Dense | `sentence-transformers/all-MiniLM-L6-v2` embeddings of the title plus the first 1,500 characters of the description (capped at 256 tokens). Postings are ranked by cosine similarity to the query embedding. | `embed.py`, `runall.py` |
| Hybrid | Reciprocal rank fusion of the BM25 and Dense top 2,000 lists, using 1 / (60 + rank). | `runall.py` |

Each system also has a **filtered** run. It drops postings whose dataset metadata (experience level, work type, `remote_allowed`) contradicts a requirement the query states. A posting with no experience level is kept, because that field is often missing. The filter rules for each query are in `queries.py`.

## Queries and relevance

`queries.py` holds the queries. Each has its text, a type and its metadata filter. The types are skill-focused, experience-constrained, or location/schedule-constrained, and they are used to group results in the evaluation. `narr.py` holds a narrative for each query that says what counts as relevant.

Postings are graded on three levels:

| Grade | Meaning |
|---|---|
| 2 | Highly relevant: matches the candidate's skills, experience level and stated preferences |
| 1 | Partially relevant: right field, but a weaker skill match or a borderline level |
| 0 | Not relevant: wrong field, or breaks a stated requirement |

## Running the pipeline

Install the dependencies (Python 3.9+):

```bash
pip install pandas numpy pyarrow scikit-learn rank_bm25 sentence-transformers torch openpyxl
```

Run every script from the repo root. Each one reads and writes its files in the current directory.

```bash
python code/clean.py path/to/kaggle-folder   # -> postings_clean.parquet
python code/bm25run.py                       # -> bm25_top2000.pkl
python code/embed.py                         # -> emb/*.npy
python code/runall.py                        # -> runs.pkl, diagnostics.csv
python code/sheet.py judging.xlsx            # -> judging workbook
# grade every row in the "Judge here" sheet of judging.xlsx
python code/evaluate.py judging.xlsx         # -> per_query_metrics.csv
```

What each step does:

- **`embed.py`** encodes the collection on CPU in chunks of 5,000 postings and saves each chunk to `emb/`. This is the slowest step. If it stops, run it again: chunks that already exist are skipped.
- **`runall.py`** builds the BM25, Dense and Hybrid runs (top 100 each, filtered and unfiltered) and saves them to `runs.pkl`. It also writes `diagnostics.csv`, which needs no judgments. For each query and system, it reports:
  - how many of the top 10 break a stated requirement, according to the metadata
  - how many of the top 10 have no experience level
  - how much the BM25 and Dense top 10s overlap
  - how many of BM25's top 100 pass the filter
- **`sheet.py`** pools the top 10 of every run for each query into an Excel workbook for judging. Postings are shuffled within each query and the sheet does not show which system found them, so judging is blind. The **Queries** sheet shows each query with its narrative, and the **Scale** sheet explains the grades.
- **`evaluate.py`** reads the graded workbook. For each query, system and filter setting, it computes nDCG@10, Precision@10 and average precision. Precision and AP treat grades 1 and 2 as relevant. AP is cut off at rank 100, and its averages across queries are reported as MAP. Unjudged postings count as not relevant, and the number of unjudged postings in each top 10 is reported next to the scores. The script writes the per-query table to `per_query_metrics.csv` and prints:
  - average scores for each system and filter setting
  - nDCG@10 for each query type

## Files

```
code/
  clean.py      clean, filter and deduplicate the Kaggle postings
  queries.py    query text, query type and metadata filters
  narr.py       relevance narratives for each query
  bm25run.py    BM25 index and top 2,000 results per query
  embed.py      sentence-transformer embeddings of the collection
  runall.py     Dense, Hybrid and filtered runs, plus diagnostics
  sheet.py      blind judging workbook built from the pooled results
  evaluate.py   nDCG@10, P@10 and MAP, per query and averaged
```

The generated files are large and can be rebuilt from the dataset, so they are not part of the repo: `postings_clean.parquet`, `bm25_top2000.pkl`, `emb/`, `runs.pkl` and the CSV outputs.
