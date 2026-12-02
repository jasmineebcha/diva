# DIVA Database Design

Version: 0.1
Status: Proposed
Milestone: Unit 3 - Detailed System Design

## 1. Database Overview

DIVA will use SQLite for local storage of assessment records, responses, dimension scores, and recommendations.

The relational database design separates assessment framework definitions from individual assessment results to support maintainability and traceability.

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    DIMENSIONS ||--o{ QUESTIONS : contains
    ASSESSMENTS ||--o{ RESPONSES : contains
    QUESTIONS ||--o{ RESPONSES : receives
    ASSESSMENTS ||--o{ DIMENSION_RESULTS : generates
    DIMENSIONS ||--o{ DIMENSION_RESULTS : measures
    RESPONSES ||--o{ RECOMMENDATIONS : generates

    DIMENSIONS {
        integer dimension_id PK
        text name
        text description
    }

    QUESTIONS {
        integer question_id PK
        integer dimension_id FK
        text question_text
        text guidance
        text source_reference
    }

    ASSESSMENTS {
        integer assessment_id PK
        text organization_name
        text service_name
        text created_at
        text framework_version
        integer disclosure_acknowledged
        text status
    }

    RESPONSES {
        integer response_id PK
        integer assessment_id FK
        integer question_id FK
        text response_value
        text evidence
        integer score
        text finding_classification
    }

    DIMENSION_RESULTS {
        integer result_id PK
        integer assessment_id FK
        integer dimension_id FK
        real dimension_score
        real coverage
    }

    RECOMMENDATIONS {
        integer recommendation_id PK
        integer response_id FK
        text recommendation_text
    }
```

## 3. Table Specifications

| Table | Purpose |
|---|---|
| dimensions | Stores the six digital inclusion dimensions. |
| questions | Stores assessment questions, guidance, and source references. |
| assessments | Stores assessment metadata, acknowledgement status, and framework version. |
| responses | Stores individual responses, evidence, scores, and finding classifications. |
| dimension_results | Stores calculated dimension scores and assessment coverage. |
| recommendations | Stores recommendations linked to individual assessment findings. |

## 4. Data Integrity

- Primary keys uniquely identify records.
- Foreign keys maintain relationships between tables.
- SQLite foreign key enforcement will be enabled for each database connection.
- Unique constraints prevent duplicate responses for the same assessment and question.
- Unique constraints prevent duplicate dimension results within an assessment.
- Response values are restricted to the defined assessment options.
- Scored responses contain values between zero and two.
- Unknown and not-applicable responses use NULL scores rather than zero.
- Dimension scores and coverage values range from zero to 100 when defined.
- Undefined scores and coverage values are stored as NULL.
- Completed assessments are saved using database transactions.

## 5. Data Protection

- All database operations will use parameterized SQL queries.
- Assessment inputs will be validated before storage.
- The database will contain fictional organizational information only.
- Personal identifiers will not be requested.
- Local database access will be restricted through operating system file permissions.
- Generated database files will be excluded from the Git repository.

## 6. Requirements Traceability

| Requirement | Database Support |
|---|---|
| FR-01 | Disclosure acknowledgement field |
| FR-03 | Structured responses and evidence storage |
| FR-05 | Response scores and dimension results |
| FR-06 | Nullable scores and finding classifications |
| FR-07 | Recommendations linked to responses |
| FR-08 | Relational storage and retrieval |
| NFR-03 | Constraints and transaction management |
| NFR-05 | Parameterized queries and access restrictions |
| NFR-06 | Fictional data and data minimization |
| NFR-08 | Framework version and traceable assessment findings |

## 7. Implementation Status

This schema represents the proposed database design.

SQL table creation, database operations, and integrity testing will be completed during subsequent development milestones.
