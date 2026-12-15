# CS6200 Final Project: Ranking Job Postings for a Candidate

Jessica Hollander & Katherine Dong

A candidate describes their skills, experience level and preferences (role, location, remote work, schedule) in plain language. The system ranks job postings so that postings meeting all of these come first, and pushes down postings that share keywords but break a requirement, such as a senior role shown to a new graduate.

This repo holds only the retrieval and ranking component. There is no user interface.

## Grade contract coverage

Each level includes the ones below it.

| Level | Contract item | Where |
|---|---|---|
| B | Cleaned collection of 10,000+ postings (HTML removed, English, deduplicated) | `clean.py`: 100,392 postings |
| B | 25 queries with narratives, 8+ fields, entry/mid/senior | `queries.py`, `narr.py`: 21 fields, 9 entry, 10 mid, 6 senior |
| B | BM25 (`rank_bm25`) and TF-IDF cosine baselines over title + description | `bm25run.py`, `tfidf.py` |
| B | Pool BM25 top 30 + TF-IDF top 15; judge every pooled posting on 0/1/2 | `pooling.py`, `sheet.py`; `evaluate.py` checks the pool is fully judged |
| B | nDCG@10, P@10, MAP per system, with a per-query table | `evaluate.py` |
| B+ | Strip filler; hand-built synonym list; each evaluated separately | `queryproc.py`; runs `BM25+strip`, `BM25+syn`, `BM25+strip+syn` |
| B+ | Title weighting and a k1/b grid | `tune.py`: 3 title weights × 5 k1 × 4 b |
| B+ | Judge BM25 ranks 31–50 when more than half of the judged pool is relevant | `pooling.py`, `sheet.py --prev` |
| A− | Dense retrieval with all-MiniLM-L6-v2, cosine similarity | `embed.py`, `runall.py` |
| A− | Add Dense top 20 to the pool | `pooling.py` |
| A− | Both annotators judge 2 shared queries; Cohen's kappa; resolve disagreements | `sheet.py --second`, `kappa.py` → `disagreements.csv` |
| A | Hybrid with reciprocal rank fusion, compared with each method alone; its top 10 judged | `runall.py`, `pooling.py`, `evaluate.py` |
| A | Filter on experience level and work type; filtered vs. unfiltered | `runall.py`, `evaluate.py` |
| A | Results by query type (skill, experience, location/schedule); about 10 failure cases | `evaluate.py`, `failures.py` |

Every item is done: the pool is fully judged (`judging_jessica.xlsx`), agreement is measured (`judging_katherine.xlsx`, `disagreements.csv`), and the results and failure analysis are in `results.md`, `tuning_results.md` and `failure_cases.csv`. See [Results](#results).

## Data

The postings come from the [LinkedIn Job Postings (2023–2024)](https://www.kaggle.com/datasets/arshkon/linkedin-job-postings) dataset on Kaggle: about 124,000 postings. Download it and put `postings.csv` in a `data/` folder at the repo root. `data/` is git-ignored, so the dataset is not stored in the repo.

`clean.py` builds the indexed collection from it:

1. Drops postings with an empty description or one shorter than 50 characters.
2. Strips HTML tags and entities and collapses whitespace in titles and descriptions.
3. Keeps English postings: a description counts as English if it has more than 30 words and more than 12% of them are common English function words.
4. Removes exact duplicates: same title, same company and same first 400 letters of description (case and punctuation ignored).
5. Removes near-duplicates: same title and company, and descriptions whose word 5-shingles overlap by at least 90% (Jaccard). This catches the same job reposted for another city or date with small edits.
6. Keeps only the fields the system uses: job id, title, company, location, description, experience level, work type, remote flag and LinkedIn URL.

The script prints how many postings remain after each step. On the full dataset:

| Step | Postings |
|---|---|
| Raw | 123,849 |
| Non-empty description | 123,781 |
| English | 122,564 |
| Exact duplicates removed | 103,012 |
| Near-duplicates removed | **100,392** |

## Systems

| System | How it ranks | Code |
|---|---|---|
| BM25 | `rank_bm25` Okapi BM25 (k1 = 1.2, b = 0.75) over title + description. Lowercased, split into tokens of letters, digits, `+` and `#` (so `C++` and `C#` survive), with scikit-learn's English stop words removed. | `bm25run.py` |
| TF-IDF | Cosine similarity of TF-IDF vectors over title + description, with the same tokenizer as BM25, sublinear tf (1 + log tf) and smoothed idf. | `tfidf.py` |
| Dense | `sentence-transformers/all-MiniLM-L6-v2` embeddings of the title plus the first 1,500 characters of the description (capped at 256 tokens). Postings are ranked by cosine similarity to the query embedding. | `embed.py`, `runall.py` |
| Hybrid | Reciprocal rank fusion of the BM25 and Dense top 2,000 lists, using 1 / (60 + rank). | `runall.py` |

BM25, Dense and Hybrid also have a **filtered** run. It drops postings whose dataset metadata (experience level, work type, `remote_allowed`) contradicts a requirement the query states. A posting with no experience level is kept, because that field is often missing. The internship query (Q10) is the exception: a posting passes only if its level or its work type says internship. The filter rules for each query are in `queries.py`. A query that states none of these requirements has no filter, so its filtered run is the same as its unfiltered run.

### Query processing

`queryproc.py` has two changes, and each is evaluated as its own BM25 run:

- **Strip filler** (`BM25+strip`) removes conversational phrases such as "looking for", "seeking" and "interested in", plus generic words like "role", "position" and "job".
- **Synonyms** (`BM25+syn`) expand the query with a small hand-built list, for example ML ↔ machine learning, SWE ↔ software engineer, Postgres ↔ PostgreSQL and K8s ↔ Kubernetes. Ambiguous abbreviations like PM and GCP are left out on purpose, because they cause the keyword collisions this project is about.

`BM25+strip+syn` applies both. Run `python code/queryproc.py` to print every processed query.

### BM25 tuning

`tune.py` runs a grid of title weight (1, 2, 3) × k1 (0.6, 0.9, 1.2, 1.5, 2.0) × b (0.3, 0.5, 0.75, 0.9). A title weight of w counts every title token w times. Rebuilding `rank_bm25` for 60 settings would be slow, so the script uses a sparse-matrix BM25 with the same formula as `rank_bm25`. It checks that formula against the baseline: with title weight 1, k1 = 1.2 and b = 0.75 it must give the same top-100 scores as `bm25run.py`, and it prints the result of that check.

## Queries and relevance

`queries.py` holds 25 queries across 21 fields: 9 entry-level, 10 mid-level and 6 senior. Each has its text, a type (skill-focused, experience-constrained, or location/schedule-constrained), the level the candidate wants, and its metadata filter. `narr.py` holds a narrative for each query that says what counts as relevant. Q1–Q10 come from our sample-data document. Q11–Q25 were added to reach 25 queries.

Postings are graded on three levels:

| Grade | Meaning |
|---|---|
| 2 | Highly relevant: matches the candidate's skills, experience level and stated preferences |
| 1 | Partially relevant: right field, but a weaker skill match or a borderline level |
| 0 | Not relevant: wrong field, or breaks a stated requirement |

### Pooling

`sheet.py` pools these results for each query into a blind judging workbook:

| Run | Depth |
|---|---|
| BM25 | top 30 |
| TF-IDF | top 15 |
| Dense | top 20 |
| Hybrid | top 10 |
| BM25, Dense and Hybrid, filtered | top 10 each |

Postings are shuffled within each query, and the sheet does not show which system found them. The **Queries** sheet shows each query with its narrative, and the **Scale** sheet explains the grades.

**Deeper judging.** When the script is given an earlier graded workbook with `--prev`, it keeps every grade and adds any new pooled postings, marked `new` in the Status column. For any query where more than half of the judged pool is relevant (grade 1 or 2), it also adds BM25 ranks 31–50.

**Annotator agreement.** `--second Q1,Q3` writes a blank sheet with only those queries, shuffled differently, for the second annotator. `kappa.py` compares the two workbooks. It reports agreement, Cohen's kappa (unweighted, linearly weighted, and binary relevant vs. not relevant), kappa for each query and the confusion matrix, and writes `disagreements.csv`. Resolve each disagreement together and put the final grade in the main workbook.

## Running the pipeline

Install the dependencies (Python 3.9+):

```bash
pip install -r requirements.txt
```

Run every script from the repo root. Each one reads and writes its files in the current directory.

```bash
# 1. Build the collection and all runs (skips steps whose output exists; --force rebuilds)
python code/build.py data   # data/ holds postings.csv (git-ignored)

# 2. Judge (annotator 1 grades the full pool)
python code/sheet.py judging_jessica.xlsx                                # grade every row of "Judge here"
python code/sheet.py judging_jessica.xlsx --prev judging_jessica.xlsx   # adds deeper-judging rows (yellow); grade them,
                                                                         # repeat until none are added (3 rounds here)

# 3. Agreement: annotator 2 grades 2 shared queries
python code/sheet.py judging_katherine.xlsx --prev judging_jessica.xlsx --second Q1,Q3
python code/kappa.py judging_jessica.xlsx judging_katherine.xlsx         # -> disagreements.csv

# 4. Evaluate and analyze
python code/evaluate.py judging_jessica.xlsx --md results.md                         # -> per_query_metrics.csv, results.md
python code/evaluate.py judging_jessica.xlsx --runs tuning_runs.pkl --out tuning_metrics.csv --md tuning_results.md
python code/failures.py judging_jessica.xlsx                                         # -> failure_cases.csv
```

`build.py` runs these scripts in order. You can also run each one on its own:

| Script | Output | Time on the full collection |
|---|---|---|
| `clean.py path/to/kaggle-folder` | `postings_clean.parquet` | about 1 min |
| `bm25run.py` | `bm25_top2000.pkl` (raw and processed queries) | about 2 min |
| `tfidf.py` | `tfidf_top2000.pkl` | under 1 min |
| `embed.py` | `emb/*.npy` | about 70 min on CPU |
| `runall.py` | `runs.pkl`, `diagnostics.csv` | under 1 min |
| `tune.py` | `tuning_runs.pkl` | about 1 min |

The times were measured on a laptop CPU.

What the main steps produce:

- **`embed.py`** encodes the collection on CPU in chunks of 5,000 postings and saves each chunk to `emb/`. This is the slowest step. If it stops, run it again: chunks that already exist are skipped. The first run downloads the model (about 90 MB) from Hugging Face.
- **`runall.py`** saves every evaluated run (top 100 per query) to `runs.pkl`. It also writes `diagnostics.csv`, which needs no judgments. For each query and system, it reports:
  - how many of the top 10 break a stated requirement, according to the metadata
  - how many of the top 10 have no experience level
  - how many of the top 100 pass the filter
  - how much the top 10 overlaps with BM25's and with Dense's
- **`evaluate.py`** first checks that every pooled posting has a grade. If any don't, it prints `POOL NOT FULLY JUDGED` and lists them by query. This happens, for example, right after deeper judging adds BM25 ranks 31–50. Grade those rows and run it again.

  It then computes nDCG@10, Precision@10 and average precision for each query, system and filter setting. Precision and AP treat grades 1 and 2 as relevant. AP is cut off at rank 100, and its average across queries is MAP. Unjudged postings count as not relevant. Queries with no relevant judged posting are left out of the averages. It writes the per-query table and prints:
  - average scores for each system
  - nDCG@10 for each query type and for each candidate level
  - filtered vs. unfiltered results, over the queries that state a requirement
  - nDCG@10 for each query and system

  With `--md results.md`, it also writes these tables as Markdown, ready to paste into the report.
- **Unpooled runs.** The query-processing and tuning runs are not pooled. For them, look at two extra columns: `unjudged10`, the number of unjudged postings in the top 10, and `nDCG10_cond`, nDCG@10 computed with unjudged postings removed from the list.
- **`failures.py`** collects failure cases for the error analysis into `failure_cases.csv`. It lists postings graded 0 that appear in a system's top 5, and postings graded 2 that a system leaves out of its top 10. Each row has the posting's metadata, the grader's notes and an empty `why` column. It also prints a shortlist of about 10 cases to examine, taken from the lowest-scoring queries.

## Results

All 1,539 pooled postings across the 25 queries are graded; 10 queries needed deeper judging (BM25 ranks 31–50). Full tables are in `results.md`, per-query numbers in `per_query_metrics.csv`.

**About the judgments.** All relevance grades were assigned by hand by the two of us. Jessica graded the full pool (`judging_jessica.xlsx`), and Katherine independently graded Q1 and Q3 (`judging_katherine.xlsx`) for the agreement study.

| System | Filter | nDCG@10 | P@10 | MAP |
|---|---|---|---|---|
| Hybrid (RRF) | filtered | **0.552** | 0.640 | 0.465 |
| BM25 | filtered | 0.531 | **0.644** | 0.408 |
| BM25 + strip filler | unfiltered | 0.456 | 0.628 | 0.460 |
| BM25 | unfiltered | 0.447 | 0.608 | 0.486 |
| BM25 + synonyms | unfiltered | 0.430 | 0.560 | 0.433 |
| Hybrid (RRF) | unfiltered | 0.428 | 0.588 | **0.517** |
| Dense (MiniLM) | filtered | 0.392 | 0.532 | 0.259 |
| TF-IDF | unfiltered | 0.331 | 0.528 | 0.349 |
| Dense (MiniLM) | unfiltered | 0.311 | 0.500 | 0.293 |

- **Metadata filtering helps the most.** On the queries that state a level, work type or remote requirement, filtering raises nDCG@10 for BM25 from 0.450 to 0.538, Dense 0.317 to 0.402 and Hybrid 0.433 to 0.562.
- **Dense is weakest overall but wins on some skill queries** (Q5 NLP, Q6 PM transition, Q11 Java, Q17 bookkeeping, Q22 supply chain). It largely ignores seniority, internship and location words, which hurts experience queries (nDCG@10 0.24 vs. 0.47 for BM25).
- **Hybrid** gets the best MAP unfiltered and the best nDCG@10 once filtered, but unfiltered it trails BM25 on nDCG@10 because Dense pulls wrong-level postings into the top 10.
- **Query processing:** stripping filler helps a little (0.447 → 0.456); synonym expansion does not (0.430).
- **BM25 tuning** (`tuning_results.md`): title weight 3 with b = 0.5 gives nDCG@10 0.495 vs. 0.447 at the defaults (title weight 1, k1 = 1.2, b = 0.75). These runs are not pooled, but the best settings average only about 0.3 unjudged postings in the top 10.
- **Agreement** on Q1 and Q3 (110 postings): 90.9% exact agreement, Cohen's kappa 0.84 (linear-weighted 0.86; binary relevant/not relevant 0.91). Most of the 10 disagreements follow a pattern: Katherine drops postings that ask for more years than the candidate has, and accepts ones that don't name a tool. Each was resolved against the narrative; the final grades are in `disagreements.csv` and in `judging_jessica.xlsx`.
- **Failure analysis:** `failure_cases.csv` lists 695 cases; the 14 most informative have a written `why`. The main patterns: Dense ranks senior roles first for entry-level and internship queries (Q4, Q8, Q10, Q7, Q2); BM25 on Q6 matches the candidate's background terms (software engineer, 5 years) instead of the target role, so its whole top 10 is non-PM jobs; and location words (Q12 Texas) barely affect either model.

## Testing

```bash
python tests/smoke_test.py
```

The smoke test runs the whole pipeline on 600 generated postings in a temporary folder: build, judging sheets with random grades, deeper judging, the second annotator, kappa, evaluation and failure cases. It checks that:

- cleaning drops duplicates, near-duplicates, empty descriptions and non-English postings
- the tuned BM25 matches `rank_bm25` at the default settings
- grades carry over between workbooks
- deeper judging triggers for queries with mostly relevant pools
- the pool-completeness check works
- every system, query and tuning setting gets evaluated

It uses a stand-in for the embedding model (`tests/stub/`), so it needs no model download, and it takes under a minute. The grades are random, so the metric values it prints mean nothing.

## Files

```
code/
  build.py      runs the build steps below in order
  clean.py      clean, filter and deduplicate the Kaggle postings
  common.py     tokenizer, collection and judgment loading
  queries.py    query text, type, level and metadata filters
  narr.py       relevance narratives for each query
  queryproc.py  filler stripping and synonym expansion
  bm25run.py    BM25 (rank_bm25), top 2,000 per query and query variant
  tfidf.py      TF-IDF cosine baseline, top 2,000 per query
  embed.py      sentence-transformer embeddings of the collection
  runall.py     all evaluated runs (incl. Dense, Hybrid, filtered) and diagnostics
  tune.py       BM25 title-weight / k1 / b grid
  pooling.py    pool depths and the deeper-judging rule
  sheet.py      the blind judging workbook (deeper judging, second annotator)
  kappa.py      Cohen's kappa between two annotators
  evaluate.py   pool check; nDCG@10, P@10 and MAP, per query and grouped
  failures.py   failure cases for the error analysis
tests/
  smoke_test.py end-to-end test on generated postings
  stub/         stand-in embedding model used only by the test
```

Judgments and results:

```
judging_jessica.xlsx                         annotator 1: the full, fully judged pool
judging_katherine.xlsx                       annotator 2: Q1 and Q3, for agreement
disagreements.csv                            annotator disagreements with the resolved grade
results.md, per_query_metrics.csv            evaluation of every system
tuning_results.md, tuning_metrics.csv        evaluation of the BM25 tuning grid
failure_cases.csv                            failure cases, with explanations for the shortlist
diagnostics.csv                              metadata checks on each run's top 10 / top 100
```

The large generated files can be rebuilt from the dataset with `build.py`, so `.gitignore` keeps them out of the repo: `data/`, `postings_clean.parquet`, the `.pkl` files and `emb/`.
