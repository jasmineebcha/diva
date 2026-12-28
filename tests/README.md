# DIVA Testing Plan and Verification

Framework version: 0.1
Milestone: Unit 7
Status: Implemented and evaluated

## 1. Testing Objectives

Verify functional and non-functional requirements using
fictional assessment data and isolated test databases.

## 2. Requirements Traceability

| Test ID | Test Description | Requirement | Status |
|---|---|---|---|
| TC-01 | Submit without disclosure acknowledgement | FR-01 | Pass for submission |
| TC-02 | Load assessment framework | FR-02 | Pass |
| TC-03 | Submit valid responses and evidence | FR-03 | Pass |
| TC-04 | Submit invalid or excessive input | FR-04 | Pass |
| TC-05 | Compare calculated and expected scores | FR-05 | Pass |
| TC-06 | Process unknown responses | FR-06 | Pass |
| TC-07 | Process identified barriers | FR-07 | Pass |
| TC-08 | Save and retrieve assessment | FR-08 | Pass |
| TC-09 | Display completed assessment | FR-09 | Pass |
| TC-10 | Measure result generation time | NFR-01 | Pass for backend processing |
| TC-11 | Navigate interface using keyboard | NFR-02 | Pass within tested scope |
| TC-12 | Simulate database transaction failure | NFR-03 | Pass |
| TC-13 | Extend assessment question count | NFR-04 | Deferred |
| TC-14 | Submit SQL injection input | NFR-05 | Pass within tested scope |
| TC-15 | Review stored fictional assessment data | NFR-06 | Pass within tested scope |
| TC-16 | Test scoring independently | NFR-07 | Pass |
| TC-17 | Trace results to assessment responses | NFR-08 | Pass |
| TC-18 | Compare equivalent practices with different evidence formats | FR-06 | Not separately verified |

## 3. Implemented Test Files

| File | Tests | Purpose |
|---|---:|---|
| test_assessment.py | 29 | Validation, persistence, transaction rollback and injection resistance |
| test_scoring.py | 31 | Scoring, classification, coverage and boundary conditions |
| test_recommendations.py | 10 | Rule-based recommendation generation |
| test_system.py | 6 | Automated application workflows and requirements-based acceptance checks |

The complete regression suite contains 76 tests.

## 4. Testing Methods

- Automated unit and integration testing using pytest.
- Automated system testing using Streamlit AppTest.
- Developer-led requirements-based acceptance checks.
- Repeated backend performance benchmarking.
- Manual keyboard accessibility and colour contrast checks.
- Input validation and database security checks.

## 5. Execution

Run all automated tests:

    python -m pytest

Run the dedicated system tests:

    python -m pytest tests/test_system.py -v

## 6. Unit 7 Results

All six system tests passed.
All 76 regression tests passed.

Thirty benchmark runs completed within the backend
processing target, with 100% agreement across the
tested score, coverage and response persistence values.

See docs/system-test-report.md for detailed results.

## 7. Limitations

Testing uses fictional data and local execution.

Independent user acceptance, empirical framework
validation, real-browser automation and comprehensive
accessibility and security audits remain future work.
