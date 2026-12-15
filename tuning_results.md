# Results

Judgments: `judging_jessica.xlsx`. Runs: tuning_runs.pkl. MAP is the mean of AP cut off at rank 100.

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
| BM25 tw=3 k1=2.0 b=0.5 | unfiltered | 0.495 | 0.64 | 0.484 | 0.495 | 0.32 |
| BM25 tw=3 k1=1.2 b=0.5 | unfiltered | 0.495 | 0.644 | 0.474 | 0.495 | 0.28 |
| BM25 tw=3 k1=0.9 b=0.5 | unfiltered | 0.494 | 0.636 | 0.458 | 0.498 | 0.36 |
| BM25 tw=2 k1=2.0 b=0.5 | unfiltered | 0.488 | 0.64 | 0.484 | 0.488 | 0.2 |
| BM25 tw=3 k1=1.5 b=0.5 | unfiltered | 0.488 | 0.636 | 0.483 | 0.488 | 0.28 |
| BM25 tw=3 k1=0.6 b=0.75 | unfiltered | 0.488 | 0.64 | 0.456 | 0.49 | 0.2 |
| BM25 tw=2 k1=0.6 b=0.75 | unfiltered | 0.486 | 0.644 | 0.456 | 0.486 | 0.08 |
| BM25 tw=2 k1=0.9 b=0.5 | unfiltered | 0.485 | 0.636 | 0.456 | 0.488 | 0.24 |
| BM25 tw=2 k1=1.2 b=0.5 | unfiltered | 0.482 | 0.632 | 0.473 | 0.482 | 0.16 |
| BM25 tw=3 k1=1.5 b=0.3 | unfiltered | 0.482 | 0.628 | 0.432 | 0.49 | 0.8 |
| BM25 tw=3 k1=0.6 b=0.5 | unfiltered | 0.481 | 0.624 | 0.427 | 0.492 | 0.76 |
| BM25 tw=3 k1=1.2 b=0.9 | unfiltered | 0.48 | 0.628 | 0.495 | 0.481 | 0.04 |
| BM25 tw=2 k1=0.6 b=0.5 | unfiltered | 0.48 | 0.632 | 0.425 | 0.487 | 0.6 |
| BM25 tw=2 k1=1.5 b=0.5 | unfiltered | 0.478 | 0.624 | 0.481 | 0.478 | 0.12 |
| BM25 tw=3 k1=1.5 b=0.75 | unfiltered | 0.478 | 0.636 | 0.499 | 0.478 | 0.04 |
| BM25 tw=3 k1=0.6 b=0.9 | unfiltered | 0.478 | 0.628 | 0.463 | 0.479 | 0.08 |
| BM25 tw=3 k1=2.0 b=0.3 | unfiltered | 0.477 | 0.616 | 0.435 | 0.486 | 0.76 |
| BM25 tw=3 k1=2.0 b=0.75 | unfiltered | 0.475 | 0.632 | 0.501 | 0.478 | 0.2 |
| BM25 tw=3 k1=0.9 b=0.3 | unfiltered | 0.473 | 0.6 | 0.419 | 0.492 | 1.0 |
| BM25 tw=2 k1=1.5 b=0.3 | unfiltered | 0.473 | 0.608 | 0.427 | 0.477 | 0.8 |
| BM25 tw=3 k1=1.2 b=0.3 | unfiltered | 0.472 | 0.608 | 0.428 | 0.487 | 1.0 |
| BM25 tw=3 k1=0.9 b=0.9 | unfiltered | 0.471 | 0.62 | 0.486 | 0.471 | 0.0 |
| BM25 tw=3 k1=0.9 b=0.75 | unfiltered | 0.471 | 0.636 | 0.484 | 0.471 | 0.04 |
| BM25 tw=3 k1=1.2 b=0.75 | unfiltered | 0.47 | 0.62 | 0.5 | 0.47 | 0.0 |
| BM25 tw=2 k1=1.2 b=0.75 | unfiltered | 0.47 | 0.624 | 0.501 | 0.47 | 0.0 |
| BM25 tw=2 k1=1.5 b=0.75 | unfiltered | 0.469 | 0.628 | 0.502 | 0.469 | 0.0 |
| BM25 tw=2 k1=0.9 b=0.75 | unfiltered | 0.469 | 0.636 | 0.483 | 0.469 | 0.0 |
| BM25 tw=2 k1=2.0 b=0.3 | unfiltered | 0.468 | 0.608 | 0.43 | 0.474 | 0.6 |
| BM25 tw=2 k1=0.9 b=0.3 | unfiltered | 0.466 | 0.604 | 0.416 | 0.484 | 0.96 |
| BM25 tw=2 k1=2.0 b=0.75 | unfiltered | 0.465 | 0.624 | 0.499 | 0.465 | 0.04 |
| BM25 tw=1 k1=0.9 b=0.5 | unfiltered | 0.465 | 0.62 | 0.449 | 0.468 | 0.24 |
| BM25 tw=2 k1=0.6 b=0.9 | unfiltered | 0.464 | 0.624 | 0.46 | 0.464 | 0.0 |
| BM25 tw=1 k1=2.0 b=0.5 | unfiltered | 0.463 | 0.616 | 0.463 | 0.463 | 0.2 |
| BM25 tw=1 k1=0.6 b=0.5 | unfiltered | 0.462 | 0.62 | 0.42 | 0.467 | 0.44 |
| BM25 tw=1 k1=0.6 b=0.75 | unfiltered | 0.462 | 0.62 | 0.45 | 0.465 | 0.04 |
| BM25 tw=2 k1=1.2 b=0.9 | unfiltered | 0.461 | 0.616 | 0.49 | 0.461 | 0.0 |
| BM25 tw=2 k1=0.9 b=0.9 | unfiltered | 0.461 | 0.604 | 0.483 | 0.461 | 0.0 |
| BM25 tw=3 k1=0.6 b=0.3 | unfiltered | 0.461 | 0.584 | 0.395 | 0.486 | 1.36 |
| BM25 tw=2 k1=1.2 b=0.3 | unfiltered | 0.46 | 0.612 | 0.424 | 0.476 | 0.8 |
| BM25 tw=1 k1=0.9 b=0.75 | unfiltered | 0.458 | 0.62 | 0.477 | 0.458 | 0.0 |
| BM25 tw=3 k1=1.5 b=0.9 | unfiltered | 0.456 | 0.616 | 0.49 | 0.457 | 0.08 |
| BM25 tw=1 k1=1.5 b=0.5 | unfiltered | 0.456 | 0.608 | 0.466 | 0.456 | 0.08 |
| BM25 tw=1 k1=1.2 b=0.5 | unfiltered | 0.455 | 0.616 | 0.46 | 0.457 | 0.12 |
| BM25 tw=1 k1=1.5 b=0.75 | unfiltered | 0.453 | 0.608 | 0.49 | 0.453 | 0.0 |
| BM25 tw=2 k1=0.6 b=0.3 | unfiltered | 0.45 | 0.58 | 0.391 | 0.476 | 1.32 |
| BM25 tw=1 k1=1.5 b=0.3 | unfiltered | 0.449 | 0.6 | 0.416 | 0.457 | 0.68 |
| BM25 tw=1 k1=2.0 b=0.3 | unfiltered | 0.449 | 0.6 | 0.409 | 0.46 | 0.64 |
| BM25 tw=1 k1=1.2 b=0.75 | unfiltered | 0.447 | 0.608 | 0.486 | 0.447 | 0.0 |
| BM25 tw=1 k1=0.6 b=0.9 | unfiltered | 0.445 | 0.588 | 0.456 | 0.445 | 0.0 |
| BM25 tw=1 k1=2.0 b=0.75 | unfiltered | 0.445 | 0.6 | 0.485 | 0.445 | 0.0 |
| BM25 tw=1 k1=1.2 b=0.3 | unfiltered | 0.444 | 0.596 | 0.411 | 0.452 | 0.64 |
| BM25 tw=1 k1=0.9 b=0.9 | unfiltered | 0.443 | 0.584 | 0.475 | 0.443 | 0.0 |
| BM25 tw=1 k1=0.9 b=0.3 | unfiltered | 0.442 | 0.588 | 0.403 | 0.456 | 0.84 |
| BM25 tw=2 k1=1.5 b=0.9 | unfiltered | 0.441 | 0.596 | 0.486 | 0.441 | 0.04 |
| BM25 tw=1 k1=0.6 b=0.3 | unfiltered | 0.44 | 0.58 | 0.385 | 0.465 | 1.36 |
| BM25 tw=3 k1=2.0 b=0.9 | unfiltered | 0.438 | 0.608 | 0.48 | 0.439 | 0.08 |
| BM25 tw=1 k1=1.5 b=0.9 | unfiltered | 0.437 | 0.588 | 0.477 | 0.437 | 0.0 |
| BM25 tw=1 k1=1.2 b=0.9 | unfiltered | 0.437 | 0.588 | 0.475 | 0.437 | 0.0 |
| BM25 tw=2 k1=2.0 b=0.9 | unfiltered | 0.432 | 0.596 | 0.473 | 0.432 | 0.08 |
| BM25 tw=1 k1=2.0 b=0.9 | unfiltered | 0.423 | 0.576 | 0.465 | 0.423 | 0.04 |

## nDCG@10 by query type

| system | filter | experience | location/schedule | skill |
|---|---|---|---|---|
| BM25 tw=1 k1=0.6 b=0.3 | unfiltered | 0.468 | 0.38 | 0.483 |
| BM25 tw=1 k1=0.6 b=0.5 | unfiltered | 0.489 | 0.393 | 0.522 |
| BM25 tw=1 k1=0.6 b=0.75 | unfiltered | 0.475 | 0.406 | 0.523 |
| BM25 tw=1 k1=0.6 b=0.9 | unfiltered | 0.453 | 0.398 | 0.502 |
| BM25 tw=1 k1=0.9 b=0.3 | unfiltered | 0.475 | 0.388 | 0.468 |
| BM25 tw=1 k1=0.9 b=0.5 | unfiltered | 0.492 | 0.391 | 0.533 |
| BM25 tw=1 k1=0.9 b=0.75 | unfiltered | 0.485 | 0.402 | 0.5 |
| BM25 tw=1 k1=0.9 b=0.9 | unfiltered | 0.447 | 0.41 | 0.485 |
| BM25 tw=1 k1=1.2 b=0.3 | unfiltered | 0.48 | 0.383 | 0.475 |
| BM25 tw=1 k1=1.2 b=0.5 | unfiltered | 0.488 | 0.4 | 0.485 |
| BM25 tw=1 k1=1.2 b=0.75 | unfiltered | 0.471 | 0.41 | 0.461 |
| BM25 tw=1 k1=1.2 b=0.9 | unfiltered | 0.445 | 0.401 | 0.478 |
| BM25 tw=1 k1=1.5 b=0.3 | unfiltered | 0.472 | 0.394 | 0.491 |
| BM25 tw=1 k1=1.5 b=0.5 | unfiltered | 0.469 | 0.422 | 0.485 |
| BM25 tw=1 k1=1.5 b=0.75 | unfiltered | 0.477 | 0.419 | 0.463 |
| BM25 tw=1 k1=1.5 b=0.9 | unfiltered | 0.453 | 0.399 | 0.467 |
| BM25 tw=1 k1=2.0 b=0.3 | unfiltered | 0.473 | 0.397 | 0.485 |
| BM25 tw=1 k1=2.0 b=0.5 | unfiltered | 0.492 | 0.413 | 0.489 |
| BM25 tw=1 k1=2.0 b=0.75 | unfiltered | 0.472 | 0.404 | 0.461 |
| BM25 tw=1 k1=2.0 b=0.9 | unfiltered | 0.435 | 0.385 | 0.459 |
| BM25 tw=2 k1=0.6 b=0.3 | unfiltered | 0.483 | 0.384 | 0.493 |
| BM25 tw=2 k1=0.6 b=0.5 | unfiltered | 0.521 | 0.395 | 0.537 |
| BM25 tw=2 k1=0.6 b=0.75 | unfiltered | 0.513 | 0.423 | 0.537 |
| BM25 tw=2 k1=0.6 b=0.9 | unfiltered | 0.489 | 0.408 | 0.505 |
| BM25 tw=2 k1=0.9 b=0.3 | unfiltered | 0.51 | 0.387 | 0.51 |
| BM25 tw=2 k1=0.9 b=0.5 | unfiltered | 0.542 | 0.391 | 0.532 |
| BM25 tw=2 k1=0.9 b=0.75 | unfiltered | 0.507 | 0.403 | 0.504 |
| BM25 tw=2 k1=0.9 b=0.9 | unfiltered | 0.49 | 0.408 | 0.491 |
| BM25 tw=2 k1=1.2 b=0.3 | unfiltered | 0.505 | 0.379 | 0.509 |
| BM25 tw=2 k1=1.2 b=0.5 | unfiltered | 0.524 | 0.406 | 0.526 |
| BM25 tw=2 k1=1.2 b=0.75 | unfiltered | 0.511 | 0.418 | 0.48 |
| BM25 tw=2 k1=1.2 b=0.9 | unfiltered | 0.498 | 0.408 | 0.478 |
| BM25 tw=2 k1=1.5 b=0.3 | unfiltered | 0.512 | 0.403 | 0.512 |
| BM25 tw=2 k1=1.5 b=0.5 | unfiltered | 0.51 | 0.415 | 0.52 |
| BM25 tw=2 k1=1.5 b=0.75 | unfiltered | 0.511 | 0.418 | 0.477 |
| BM25 tw=2 k1=1.5 b=0.9 | unfiltered | 0.477 | 0.383 | 0.468 |
| BM25 tw=2 k1=2.0 b=0.3 | unfiltered | 0.516 | 0.388 | 0.51 |
| BM25 tw=2 k1=2.0 b=0.5 | unfiltered | 0.537 | 0.41 | 0.524 |
| BM25 tw=2 k1=2.0 b=0.75 | unfiltered | 0.513 | 0.393 | 0.494 |
| BM25 tw=2 k1=2.0 b=0.9 | unfiltered | 0.469 | 0.377 | 0.455 |
| BM25 tw=3 k1=0.6 b=0.3 | unfiltered | 0.498 | 0.382 | 0.516 |
| BM25 tw=3 k1=0.6 b=0.5 | unfiltered | 0.524 | 0.393 | 0.54 |
| BM25 tw=3 k1=0.6 b=0.75 | unfiltered | 0.526 | 0.414 | 0.535 |
| BM25 tw=3 k1=0.6 b=0.9 | unfiltered | 0.502 | 0.422 | 0.522 |
| BM25 tw=3 k1=0.9 b=0.3 | unfiltered | 0.514 | 0.39 | 0.528 |
| BM25 tw=3 k1=0.9 b=0.5 | unfiltered | 0.538 | 0.418 | 0.537 |
| BM25 tw=3 k1=0.9 b=0.75 | unfiltered | 0.514 | 0.406 | 0.496 |
| BM25 tw=3 k1=0.9 b=0.9 | unfiltered | 0.505 | 0.421 | 0.489 |
| BM25 tw=3 k1=1.2 b=0.3 | unfiltered | 0.514 | 0.388 | 0.528 |
| BM25 tw=3 k1=1.2 b=0.5 | unfiltered | 0.535 | 0.417 | 0.545 |
| BM25 tw=3 k1=1.2 b=0.75 | unfiltered | 0.516 | 0.411 | 0.483 |
| BM25 tw=3 k1=1.2 b=0.9 | unfiltered | 0.531 | 0.422 | 0.481 |
| BM25 tw=3 k1=1.5 b=0.3 | unfiltered | 0.523 | 0.409 | 0.522 |
| BM25 tw=3 k1=1.5 b=0.5 | unfiltered | 0.523 | 0.419 | 0.533 |
| BM25 tw=3 k1=1.5 b=0.75 | unfiltered | 0.533 | 0.411 | 0.489 |
| BM25 tw=3 k1=1.5 b=0.9 | unfiltered | 0.506 | 0.386 | 0.48 |
| BM25 tw=3 k1=2.0 b=0.3 | unfiltered | 0.519 | 0.402 | 0.521 |
| BM25 tw=3 k1=2.0 b=0.5 | unfiltered | 0.53 | 0.418 | 0.554 |
| BM25 tw=3 k1=2.0 b=0.75 | unfiltered | 0.531 | 0.391 | 0.508 |
| BM25 tw=3 k1=2.0 b=0.9 | unfiltered | 0.492 | 0.36 | 0.465 |

## nDCG@10 by level the candidate wants

| system | filter | entry | mid | senior |
|---|---|---|---|---|
| BM25 tw=1 k1=0.6 b=0.3 | unfiltered | 0.447 | 0.344 | 0.59 |
| BM25 tw=1 k1=0.6 b=0.5 | unfiltered | 0.461 | 0.359 | 0.636 |
| BM25 tw=1 k1=0.6 b=0.75 | unfiltered | 0.455 | 0.367 | 0.629 |
| BM25 tw=1 k1=0.6 b=0.9 | unfiltered | 0.447 | 0.348 | 0.604 |
| BM25 tw=1 k1=0.9 b=0.3 | unfiltered | 0.446 | 0.356 | 0.579 |
| BM25 tw=1 k1=0.9 b=0.5 | unfiltered | 0.456 | 0.369 | 0.638 |
| BM25 tw=1 k1=0.9 b=0.75 | unfiltered | 0.444 | 0.369 | 0.63 |
| BM25 tw=1 k1=0.9 b=0.9 | unfiltered | 0.425 | 0.374 | 0.585 |
| BM25 tw=1 k1=1.2 b=0.3 | unfiltered | 0.455 | 0.348 | 0.586 |
| BM25 tw=1 k1=1.2 b=0.5 | unfiltered | 0.449 | 0.366 | 0.613 |
| BM25 tw=1 k1=1.2 b=0.75 | unfiltered | 0.421 | 0.371 | 0.612 |
| BM25 tw=1 k1=1.2 b=0.9 | unfiltered | 0.411 | 0.363 | 0.6 |
| BM25 tw=1 k1=1.5 b=0.3 | unfiltered | 0.441 | 0.346 | 0.632 |
| BM25 tw=1 k1=1.5 b=0.5 | unfiltered | 0.45 | 0.369 | 0.611 |
| BM25 tw=1 k1=1.5 b=0.75 | unfiltered | 0.43 | 0.374 | 0.619 |
| BM25 tw=1 k1=1.5 b=0.9 | unfiltered | 0.411 | 0.368 | 0.591 |
| BM25 tw=1 k1=2.0 b=0.3 | unfiltered | 0.442 | 0.353 | 0.619 |
| BM25 tw=1 k1=2.0 b=0.5 | unfiltered | 0.434 | 0.388 | 0.632 |
| BM25 tw=1 k1=2.0 b=0.75 | unfiltered | 0.417 | 0.376 | 0.601 |
| BM25 tw=1 k1=2.0 b=0.9 | unfiltered | 0.381 | 0.365 | 0.582 |
| BM25 tw=2 k1=0.6 b=0.3 | unfiltered | 0.459 | 0.349 | 0.605 |
| BM25 tw=2 k1=0.6 b=0.5 | unfiltered | 0.482 | 0.369 | 0.661 |
| BM25 tw=2 k1=0.6 b=0.75 | unfiltered | 0.482 | 0.394 | 0.647 |
| BM25 tw=2 k1=0.6 b=0.9 | unfiltered | 0.474 | 0.356 | 0.629 |
| BM25 tw=2 k1=0.9 b=0.3 | unfiltered | 0.478 | 0.359 | 0.624 |
| BM25 tw=2 k1=0.9 b=0.5 | unfiltered | 0.487 | 0.367 | 0.68 |
| BM25 tw=2 k1=0.9 b=0.75 | unfiltered | 0.472 | 0.366 | 0.635 |
| BM25 tw=2 k1=0.9 b=0.9 | unfiltered | 0.465 | 0.371 | 0.604 |
| BM25 tw=2 k1=1.2 b=0.3 | unfiltered | 0.466 | 0.354 | 0.629 |
| BM25 tw=2 k1=1.2 b=0.5 | unfiltered | 0.489 | 0.369 | 0.661 |
| BM25 tw=2 k1=1.2 b=0.75 | unfiltered | 0.46 | 0.383 | 0.63 |
| BM25 tw=2 k1=1.2 b=0.9 | unfiltered | 0.448 | 0.376 | 0.623 |
| BM25 tw=2 k1=1.5 b=0.3 | unfiltered | 0.479 | 0.351 | 0.666 |
| BM25 tw=2 k1=1.5 b=0.5 | unfiltered | 0.479 | 0.375 | 0.65 |
| BM25 tw=2 k1=1.5 b=0.75 | unfiltered | 0.456 | 0.386 | 0.628 |
| BM25 tw=2 k1=1.5 b=0.9 | unfiltered | 0.41 | 0.368 | 0.61 |
| BM25 tw=2 k1=2.0 b=0.3 | unfiltered | 0.465 | 0.358 | 0.658 |
| BM25 tw=2 k1=2.0 b=0.5 | unfiltered | 0.485 | 0.385 | 0.665 |
| BM25 tw=2 k1=2.0 b=0.75 | unfiltered | 0.438 | 0.393 | 0.627 |
| BM25 tw=2 k1=2.0 b=0.9 | unfiltered | 0.395 | 0.373 | 0.586 |
| BM25 tw=3 k1=0.6 b=0.3 | unfiltered | 0.469 | 0.355 | 0.623 |
| BM25 tw=3 k1=0.6 b=0.5 | unfiltered | 0.48 | 0.371 | 0.666 |
| BM25 tw=3 k1=0.6 b=0.75 | unfiltered | 0.479 | 0.389 | 0.666 |
| BM25 tw=3 k1=0.6 b=0.9 | unfiltered | 0.484 | 0.38 | 0.632 |
| BM25 tw=3 k1=0.9 b=0.3 | unfiltered | 0.479 | 0.361 | 0.65 |
| BM25 tw=3 k1=0.9 b=0.5 | unfiltered | 0.489 | 0.392 | 0.673 |
| BM25 tw=3 k1=0.9 b=0.75 | unfiltered | 0.48 | 0.369 | 0.626 |
| BM25 tw=3 k1=0.9 b=0.9 | unfiltered | 0.474 | 0.386 | 0.608 |
| BM25 tw=3 k1=1.2 b=0.3 | unfiltered | 0.465 | 0.37 | 0.653 |
| BM25 tw=3 k1=1.2 b=0.5 | unfiltered | 0.505 | 0.379 | 0.675 |
| BM25 tw=3 k1=1.2 b=0.75 | unfiltered | 0.47 | 0.374 | 0.631 |
| BM25 tw=3 k1=1.2 b=0.9 | unfiltered | 0.465 | 0.392 | 0.649 |
| BM25 tw=3 k1=1.5 b=0.3 | unfiltered | 0.477 | 0.365 | 0.685 |
| BM25 tw=3 k1=1.5 b=0.5 | unfiltered | 0.499 | 0.372 | 0.664 |
| BM25 tw=3 k1=1.5 b=0.75 | unfiltered | 0.463 | 0.389 | 0.65 |
| BM25 tw=3 k1=1.5 b=0.9 | unfiltered | 0.421 | 0.372 | 0.649 |
| BM25 tw=3 k1=2.0 b=0.3 | unfiltered | 0.463 | 0.371 | 0.677 |
| BM25 tw=3 k1=2.0 b=0.5 | unfiltered | 0.489 | 0.392 | 0.677 |
| BM25 tw=3 k1=2.0 b=0.75 | unfiltered | 0.439 | 0.395 | 0.662 |
| BM25 tw=3 k1=2.0 b=0.9 | unfiltered | 0.39 | 0.371 | 0.62 |
