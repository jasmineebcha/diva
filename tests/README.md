# DIVA Testing Plan

Version: 0.1
Status: Planned

## 1. Testing Objectives

Testing will verify that DIVA meets its functional and non-functional requirements using fictional assessment data.

## 2. Planned Test Cases

| Test ID | Test Description | Expected Result | Requirement |
|---|---|---|---|
| TC-01 | Submit without disclosure acknowledgement | Submission prevented | FR-01 |
| TC-02 | Load assessment framework | All six dimensions displayed | FR-02 |
| TC-03 | Submit valid responses and evidence | Responses captured correctly | FR-03 |
| TC-04 | Submit invalid or excessive input | Input rejected with feedback | FR-04 |
| TC-05 | Compare calculated and manual scores | 100% agreement | FR-05 |
| TC-06 | Process unknown responses | Information gaps distinguished from barriers | FR-06 |
| TC-07 | Process identified barriers | Corresponding recommendations generated | FR-07 |
| TC-08 | Save and retrieve assessment | All records retrieved accurately | FR-08 |
| TC-09 | Display completed assessment | Scores, coverage, findings, and limitations displayed | FR-09 |
| TC-10 | Measure result generation time | Results generated within two seconds | NFR-01 |
| TC-11 | Navigate interface using keyboard | Core assessment workflow accessible | NFR-02 |
| TC-12 | Simulate database transaction failure | No partially saved assessment | NFR-03 |
| TC-13 | Add assessment question | No changes to unrelated modules | NFR-04 |
| TC-14 | Submit SQL injection input | Database integrity preserved | NFR-05 |
| TC-15 | Review stored assessment data | No personal identifiers collected | NFR-06 |
| TC-16 | Test scoring independently | Scoring operates without the user interface | NFR-07 |
| TC-17 | Trace results to assessment responses | Scoring rationale remains explainable | NFR-08 |
| TC-18 | Compare equivalent practices with different documentation formats | Equivalent implementation scores | FR-06 |

## 3. Testing Methods

- Automated unit testing using pytest.
- Integration testing of application and database modules.
- Manual accessibility and usability checks.
- Security and input validation testing.
- Comparison against manually calculated assessment results.

## 4. Planned Test Files

- test_validation.py
- test_scoring.py
- test_recommendations.py
- test_database.py
- test_integration.py

## 5. Testing Status

Test implementation and execution will take place during subsequent development milestones.

No test results are claimed at this stage.
