# DIVA System Test Report

Milestone: Unit 7
Test date: December 28, 2026
Framework version: 0.1
Baseline release: v0.3.0

## 1. Testing Objectives

- Verify the integrated assessment workflow.
- Confirm input validation and disclosure enforcement.
- Verify assessment persistence and results retrieval.
- Evaluate processing performance and regression stability.
- Identify remaining implementation and evaluation limitations.

## 2. Scope and Environment

Testing was conducted locally on ARM64 macOS with
Python 3.13.17, Streamlit, SQLite and pytest.

The automated system tests use Streamlit AppTest and
isolated temporary SQLite databases.

The BridgePoint Community Services demonstration
scenario contains fictional organizational information.

Acceptance testing is developer-led and based on
documented requirements. Independent user acceptance
testing is outside the current prototype scope.

## 3. System Test Cases

| ID | Procedure | Expected Result | Actual Result |
|---|---|---|---|
| ST-01 | Launch application | Home page loads without exceptions | Pass |
| ST-02 | Open assessment page | All 36 questions and evidence fields displayed | Pass |
| ST-03 | Submit empty assessment | Validation error; no records saved | Pass |
| ST-04 | Submit demonstration without acknowledgement | Submission rejected; no records saved | Pass |
| ST-05 | Load demonstration, acknowledge and submit | Results displayed automatically; 36 responses, six dimension results and 26 recommendations saved | Pass |
| ST-06 | Open results in a new application session | Saved assessment retrieved correctly | Pass |

All six automated system tests passed in 1.73 seconds.

## 4. Regression Test Results

| Milestone | Passing Tests |
|---|---:|
| Unit 4 | 36 |
| Unit 5 | 66 |
| Unit 6 | 70 |
| Unit 7 | 76 |

The complete Unit 7 regression suite passed in
1.89 seconds with no failed tests.

Dependency verification reported no broken requirements.

## 5. Performance Regression Evaluation

The Unit 6 benchmark script was executed again against
a temporary copy of the unchanged application source.
The original Unit 6 results were preserved.

| Metric | Unit 6 | Unit 7 |
|---|---:|---:|
| Assessment runs | 30 | 30 |
| Mean latency (ms) | 7.067 | 6.755 |
| Median latency (ms) | 7.072 | 6.532 |
| Minimum latency (ms) | 6.441 | 5.952 |
| Maximum latency (ms) | 8.502 | 8.924 |
| Standard deviation (ms) | 0.465 | 0.705 |
| Runs within 2000 ms target | 30/30 | 30/30 |
| Dimension score accuracy | 180/180 | 180/180 |
| Coverage accuracy | 180/180 | 180/180 |
| Response persistence accuracy | 1080/1080 | 1080/1080 |

All benchmark comparisons matched their expected values.

The measurements show consistent backend performance
under the tested conditions. Browser rendering and
concurrent user activity were not measured.

## 6. Issues and Resolutions

| Issue | Resolution or Status |
|---|---|
| Invalid input types produced uncontrolled exceptions in Unit 5 | Added explicit validation and regression tests |
| Manual navigation required after successful submission in Unit 6 | Implemented automatic navigation and results selection; verified in ST-05 |
| Disclosure acknowledgement not required before preliminary form entry | Submission is blocked; remaining design limitation documented |
| Fixed framework question and dimension counts | Deferred to future development |
| Independent usability and accessibility validation | Deferred to future research |

No new defects were identified during the Unit 7
automated system test execution.

## 7. Evaluation and Limitations

Automated system tests extend existing unit and
integration tests by exercising Streamlit interface
behaviour and application workflows.

Regression testing verifies that existing functionality
continues to operate after development changes.

Results support technical correctness and reliability
within the defined local prototype environment.

AppTest does not replace real-browser testing,
assistive technology evaluation, security audits
or independent user acceptance testing.

## 8. Reproducibility

Run the system tests:

    python -m pytest tests/test_system.py -v

Run the full regression suite:

    python -m pytest

Check installed dependencies:

    python -m pip check

## 9. Supporting Artifacts

- tests/test_system.py
- tests/test_assessment.py
- tests/test_scoring.py
- tests/test_recommendations.py
- evaluation/benchmark.py
- evaluation/performance_results.csv
- evaluation/unit7_performance_results.csv
- docs/requirements-verification.md
