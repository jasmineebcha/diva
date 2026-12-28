# DIVA System Evaluation

## Evaluation Files

| File | Purpose |
|---|---|
| benchmark.py | Repeatable assessment processing benchmark |
| performance_results.csv | Original Unit 6 benchmark measurements |
| unit7_performance_results.csv | Unit 7 performance regression measurements |
| visualize.py | Performance visualization script |
| performance_chart.html | Interactive performance chart |

## Unit 6 Quantitative Evaluation

The benchmark uses a fictional nonprofit assessment
containing 36 questions across six dimensions.

Thirty consecutive runs measure assessment validation,
scoring, recommendation generation, database storage
and record retrieval using an isolated SQLite database.

| Metric | Result |
|---|---:|
| Assessment runs | 30 |
| Mean latency | 7.067 ms |
| Median latency | 7.072 ms |
| Minimum latency | 6.441 ms |
| Maximum latency | 8.502 ms |
| Standard deviation | 0.465 ms |
| Performance threshold | 2000 ms |
| Runs within threshold | 30/30 |
| Dimension score accuracy | 180/180 |
| Coverage calculation accuracy | 180/180 |
| Response persistence accuracy | 1080/1080 |
| Final automated regression tests | 70/70 |

## Unit 7 Performance Regression Evaluation

The original benchmark was repeated against an isolated
copy of the unchanged application source.

| Metric | Result |
|---|---:|
| Assessment runs | 30 |
| Mean latency | 6.755 ms |
| Median latency | 6.532 ms |
| Minimum latency | 5.952 ms |
| Maximum latency | 8.924 ms |
| Standard deviation | 0.705 ms |
| Runs within threshold | 30/30 |
| Dimension score accuracy | 180/180 |
| Coverage calculation accuracy | 180/180 |
| Response persistence accuracy | 1080/1080 |
| Automated system tests | 6/6 |
| Final automated regression tests | 76/76 |

Original Unit 6 measurements remain unchanged.

See ../docs/system-test-report.md for detailed findings.

## Qualitative Evaluation

Developer-led evaluation examined navigation, interface
clarity, keyboard accessibility and results interpretation.

Nine manual keyboard checks passed. Five configured
colour combinations exceeded the WCAG 2.2 AA contrast
threshold of 4.5:1 for normal text.

Evaluation informed automatic results navigation,
assessment selection and clearer framework version labeling.

## Security Verification

Targeted checks examined SQL injection resistance,
transaction rollback, database permissions and Git exclusion.

## Reproduction

From the project root with dependencies installed:

    python -m pytest
    python evaluation/benchmark.py
    python evaluation/visualize.py

Rerunning the benchmark replaces performance_results.csv.
Preserve the original measurements before conducting
additional benchmark runs.

## Limitations

The benchmark measures local backend processing rather
than browser rendering or network latency.

Testing uses fictional data and does not establish
framework validity, production scalability or formal
accessibility and security compliance.

Qualitative findings reflect developer-led inspection
rather than independent user evaluation.
