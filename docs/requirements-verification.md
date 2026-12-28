# DIVA Requirements Verification

Milestone: Unit 7
Framework version: 0.1

## Functional Requirements

| ID | Status | Verification Evidence |
|---|---|---|
| FR-01 | Partial | Acknowledgement enforced before submission, not before response entry |
| FR-02 | Pass | Six dimensions and 36 questions displayed |
| FR-03 | Pass | Structured responses and evidence verified in ST-05 |
| FR-04 | Pass | Automated input validation tests |
| FR-05 | Pass | 180/180 benchmark dimension scores correct |
| FR-06 | Pass | Unknown responses distinguished from barriers |
| FR-07 | Pass | Rule-based recommendation tests |
| FR-08 | Pass | 1080/1080 Unit 7 benchmark responses retrieved correctly; ST-05 and ST-06 passed |
| FR-09 | Pass | Results dashboard manually verified; automatic navigation and retrieval verified in ST-05 and ST-06 |

## Non-Functional Requirements

| ID | Status | Verification Evidence |
|---|---|---|
| NFR-01 | Partial | All backend benchmark runs below 2000 ms; browser latency not measured |
| NFR-02 | Pass within scope | Nine keyboard checks and five contrast checks |
| NFR-03 | Pass | Persistence and transaction rollback tests |
| NFR-04 | Partial | Modular architecture with fixed framework constraints |
| NFR-05 | Pass within scope | Validation, SQL injection and permission checks |
| NFR-06 | Pass within scope | Fictional data and privacy disclosure |
| NFR-07 | Pass | Layered architecture and independent module tests |
| NFR-08 | Pass | Scoring rules, findings and limitations displayed |

## Known Limitations

Framework version 0.1 enforces 36 questions across six
dimensions. Extending the framework requires changes to
validation rules, scoring logic and interface instructions.

Future development should support configurable question
counts and dimension definitions.

Evaluation is limited to fictional data, local execution
and developer-led usability inspection. Results do not
establish production readiness or independent validation.
