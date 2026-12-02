# DIVA System Requirements Specification (SRS)

Version: 0.1
Status: Proposed
Milestone: Unit 3 - Detailed System Design

## 1. Purpose

DIVA provides a structured assessment of organizational digital inclusion practices beyond technical website accessibility. The system helps organizations document evidence, identify barriers, and determine areas for improvement.

## 2. Intended Users

- Program managers and coordinators
- IT administrators
- Accessibility specialists
- Staff responsible for organizational policies and service delivery

## 3. Functional Requirements

| ID | Requirement | Acceptance Criteria |
|---|---|---|
| FR-01 | Display assessment disclosure and obtain acknowledgement before collecting responses. | Assessment submission is unavailable without acknowledgement. |
| FR-02 | Present assessment questions across six digital inclusion dimensions. | All six dimensions and their associated questions are accessible. |
| FR-03 | Collect structured responses and supporting evidence. | Valid responses and evidence descriptions are captured correctly. |
| FR-04 | Validate assessment inputs before processing. | Invalid values and excessive input lengths are rejected. |
| FR-05 | Calculate scores using predefined assessment rules. | All calculated scores match manually verified test cases. |
| FR-06 | Distinguish confirmed barriers from insufficient evidence. | Missing documentation is not automatically classified as exclusion. |
| FR-07 | Identify risks and generate corresponding recommendations. | Recommendations correspond to identified assessment findings. |
| FR-08 | Store and retrieve assessment records using SQLite. | All test records are stored and retrieved accurately. |
| FR-09 | Display assessment results through a dashboard. | Results include dimension scores, identified barriers, recommendations, and assessment limitations. |

## 4. Non-Functional Requirements

| ID | Category | Requirement | Verification |
|---|---|---|---|
| NFR-01 | Performance | Generate assessment results within two seconds under normal local prototype conditions. | Measure processing time using fictional assessment records. |
| NFR-02 | Usability | Use plain-language instructions, descriptive labels, and keyboard-accessible controls. | Conduct manual usability and accessibility checks informed by WCAG 2.2. |
| NFR-03 | Reliability | Preserve valid assessment records and prevent incomplete database transactions. | Test record persistence and simulated transaction failures. |
| NFR-04 | Scalability | Allow assessment questions and dimensions to be extended without redesigning the entire application. | Add a test question without modifying unrelated modules. |
| NFR-05 | Security | Validate inputs, use parameterized SQL queries, and restrict local database access. | Test invalid inputs, injection attempts, and file permissions. |
| NFR-06 | Privacy | Use fictional data and avoid collecting personal identifiers. | Review assessment fields and stored test records. |
| NFR-07 | Maintainability | Separate presentation, application logic, and data persistence responsibilities. | Review module dependencies and test scoring independently of the interface. |
| NFR-08 | Transparency | Provide explanations of scoring rules and assessment limitations. | Verify that results can be traced to responses and predefined rules. |

## 5. System Constraints

- Eight-week academic development period.
- Independent development.
- Python, Streamlit, and SQLite technology stack.
- Local execution using fictional organizational data.
- No production deployment or external integrations.
- No organizational user accounts or automated website scanning.
- No official accessibility or regulatory compliance certification.

## 6. Demonstration Scenario

A fictional nonprofit organization offering online program registration will be used to demonstrate the assessment workflow.

The scenario will examine barriers arising from organizational policies, technology requirements, and service delivery practices.

## 7. Requirements Traceability

Each requirement has a unique identifier that will be referenced in module specifications, implementation documentation, test cases, and relevant Git commits.

Requirements will be updated through version control as the project progresses. Changes to scoring rules and assessment criteria will be documented to preserve the interpretability of results.

## 8. Definition of Done

The prototype will be considered complete when:

- All core functional requirements are implemented.
- Calculated scores match 100% of manually verified test cases.
- All test assessment records are stored and retrieved correctly.
- Recommendations correspond to identified barriers.
- Incomplete and invalid responses are handled appropriately.
- Accessibility and security checks are documented.
- Known limitations are communicated in the application and technical report.
