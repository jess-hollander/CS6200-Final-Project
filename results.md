# Results

Judgments: `judging_jessica.xlsx`. Runs: runs.pkl. MAP is the mean of AP cut off at rank 100.

## Judging pool

| query | pooled | judged | unjudged | deep_judging |
|---|---|---|---|---|
| Q1 | 59 | 59 | 0 | False |
| Q2 | 59 | 59 | 0 | False |
| Q3 | 51 | 51 | 0 | False |
| Q4 | 53 | 53 | 0 | False |
| Q5 | 60 | 60 | 0 | True |
| Q6 | 63 | 63 | 0 | False |
| Q7 | 55 | 55 | 0 | False |
| Q8 | 65 | 65 | 0 | False |
| Q9 | 55 | 55 | 0 | False |
| Q10 | 64 | 64 | 0 | False |
| Q11 | 66 | 66 | 0 | True |
| Q12 | 53 | 53 | 0 | False |
| Q13 | 69 | 69 | 0 | True |
| Q14 | 76 | 76 | 0 | True |
| Q15 | 58 | 58 | 0 | False |
| Q16 | 52 | 52 | 0 | False |
| Q17 | 64 | 64 | 0 | True |
| Q18 | 60 | 60 | 0 | False |
| Q19 | 74 | 74 | 0 | True |
| Q20 | 75 | 75 | 0 | True |
| Q21 | 54 | 54 | 0 | True |
| Q22 | 59 | 59 | 0 | False |
| Q23 | 71 | 71 | 0 | True |
| Q24 | 70 | 70 | 0 | True |
| Q25 | 54 | 54 | 0 | False |

## All systems, mean over 25 queries

| system | filter | nDCG10 | P10 | MAP | nDCG10_cond | unjudged10 |
|---|---|---|---|---|---|---|
| Hybrid | filtered | 0.552 | 0.64 | 0.465 | 0.552 | 0.0 |
| BM25 | filtered | 0.531 | 0.644 | 0.408 | 0.531 | 0.0 |
| BM25+strip | unfiltered | 0.456 | 0.628 | 0.46 | 0.457 | 0.08 |
| BM25+strip+syn | unfiltered | 0.448 | 0.556 | 0.421 | 0.464 | 1.2 |
| BM25 | unfiltered | 0.447 | 0.608 | 0.486 | 0.447 | 0.0 |
| BM25+syn | unfiltered | 0.43 | 0.56 | 0.433 | 0.448 | 1.04 |
| Hybrid | unfiltered | 0.428 | 0.588 | 0.517 | 0.428 | 0.0 |
| Dense | filtered | 0.392 | 0.532 | 0.259 | 0.392 | 0.0 |
| TF-IDF | unfiltered | 0.331 | 0.528 | 0.349 | 0.331 | 0.0 |
| Dense | unfiltered | 0.311 | 0.5 | 0.293 | 0.311 | 0.0 |

## nDCG@10 by query type

| system | filter | experience | location/schedule | skill |
|---|---|---|---|---|
| BM25 | filtered | 0.535 | 0.571 | 0.464 |
| BM25 | unfiltered | 0.471 | 0.41 | 0.461 |
| BM25+strip | unfiltered | 0.465 | 0.438 | 0.47 |
| BM25+strip+syn | unfiltered | 0.455 | 0.424 | 0.472 |
| BM25+syn | unfiltered | 0.47 | 0.389 | 0.424 |
| Dense | filtered | 0.268 | 0.464 | 0.491 |
| Dense | unfiltered | 0.24 | 0.272 | 0.486 |
| Hybrid | filtered | 0.503 | 0.616 | 0.535 |
| Hybrid | unfiltered | 0.439 | 0.352 | 0.523 |
| TF-IDF | unfiltered | 0.373 | 0.267 | 0.357 |

## nDCG@10 by level the candidate wants

| system | filter | entry | mid | senior |
|---|---|---|---|---|
| BM25 | filtered | 0.528 | 0.463 | 0.649 |
| BM25 | unfiltered | 0.421 | 0.371 | 0.612 |
| BM25+strip | unfiltered | 0.442 | 0.372 | 0.618 |
| BM25+strip+syn | unfiltered | 0.429 | 0.364 | 0.616 |
| BM25+syn | unfiltered | 0.415 | 0.354 | 0.579 |
| Dense | filtered | 0.293 | 0.471 | 0.41 |
| Dense | unfiltered | 0.153 | 0.399 | 0.401 |
| Hybrid | filtered | 0.532 | 0.521 | 0.631 |
| Hybrid | unfiltered | 0.331 | 0.403 | 0.615 |
| TF-IDF | unfiltered | 0.256 | 0.329 | 0.447 |

## Filtered vs unfiltered (queries that state a level, work type or remote requirement)

| system | P10 filtered | P10 unfiltered | nDCG10 filtered | nDCG10 unfiltered |
|---|---|---|---|---|
| BM25 | 0.654 | 0.617 | 0.538 | 0.45 |
| Dense | 0.542 | 0.508 | 0.402 | 0.317 |
| Hybrid | 0.646 | 0.592 | 0.562 | 0.433 |

## Per-query nDCG@10 (unfiltered)

| query | BM25 | BM25+strip | BM25+strip+syn | BM25+syn | Dense | Hybrid | TF-IDF |
|---|---|---|---|---|---|---|---|
| Q1 | 0.467 | 0.464 | 0.532 | 0.586 | 0.218 | 0.269 | 0.352 |
| Q2 | 0.201 | 0.416 | 0.416 | 0.201 | 0.097 | 0.33 | 0.256 |
| Q3 | 0.169 | 0.151 | 0.254 | 0.254 | 0.245 | 0.153 | 0.441 |
| Q4 | 0.031 | 0.031 | 0.098 | 0.098 | 0.0 | 0.0 | 0.0 |
| Q5 | 0.434 | 0.434 | 0.394 | 0.394 | 0.594 | 0.644 | 0.297 |
| Q6 | 0.0 | 0.0 | 0.0 | 0.0 | 0.457 | 0.375 | 0.0 |
| Q7 | 0.634 | 0.569 | 0.511 | 0.64 | 0.131 | 0.498 | 0.308 |
| Q8 | 0.449 | 0.417 | 0.417 | 0.449 | 0.0 | 0.275 | 0.17 |
| Q9 | 0.483 | 0.455 | 0.455 | 0.483 | 0.53 | 0.445 | 0.311 |
| Q10 | 0.809 | 0.809 | 0.766 | 0.766 | 0.0 | 0.353 | 0.045 |
| Q11 | 0.457 | 0.479 | 0.411 | 0.442 | 0.623 | 0.546 | 0.571 |
| Q12 | 0.362 | 0.452 | 0.413 | 0.223 | 0.156 | 0.31 | 0.227 |
| Q13 | 0.922 | 0.922 | 0.922 | 0.922 | 0.39 | 0.542 | 0.237 |
| Q14 | 0.477 | 0.537 | 0.429 | 0.403 | 0.225 | 0.347 | 0.34 |
| Q15 | 0.185 | 0.182 | 0.212 | 0.185 | 0.254 | 0.254 | 0.53 |
| Q16 | 0.54 | 0.605 | 0.605 | 0.54 | 0.0 | 0.594 | 0.561 |
| Q17 | 0.501 | 0.441 | 0.441 | 0.501 | 0.646 | 0.616 | 0.426 |
| Q18 | 0.388 | 0.394 | 0.394 | 0.388 | 0.176 | 0.73 | 0.25 |
| Q19 | 0.505 | 0.466 | 0.293 | 0.295 | 0.368 | 0.533 | 0.312 |
| Q20 | 0.751 | 0.698 | 0.748 | 0.57 | 0.704 | 0.887 | 0.789 |
| Q21 | 0.536 | 0.5 | 0.5 | 0.536 | 0.29 | 0.341 | 0.423 |
| Q22 | 0.292 | 0.298 | 0.298 | 0.292 | 0.506 | 0.426 | 0.373 |
| Q23 | 0.511 | 0.62 | 0.62 | 0.511 | 0.305 | 0.47 | 0.328 |
| Q24 | 0.613 | 0.613 | 0.613 | 0.613 | 0.516 | 0.39 | 0.273 |
| Q25 | 0.454 | 0.454 | 0.454 | 0.454 | 0.338 | 0.372 | 0.454 |
