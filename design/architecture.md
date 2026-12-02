# DIVA System Architecture

Version: 0.1
Status: Proposed
Milestone: Unit 3 - Detailed System Design

## 1. Architectural Overview

DIVA uses a modular layered monolithic architecture consisting of a Streamlit presentation layer, Python application logic, and SQLite data persistence.

The prototype operates locally within a single application environment.

## 2. System Architecture Diagram

```mermaid
flowchart TD
    U["Organizational Assessor"]

    subgraph LOCAL["Local Prototype Environment"]
        subgraph PL["Presentation Layer - Streamlit"]
            A["Disclosure and Acknowledgement"]
            B["Assessment Form"]
            C["Results Dashboard"]
            A -->|Acknowledgement| B
        end

        subgraph AL["Application Layer - Python"]
            D["Input Validation"]
            E["Assessment Management"]
            F["Scoring Engine"]
            G["Risk and Recommendation Engine"]
            H["Assessment Framework and Rules"]

            D -->|Validated responses| E
            E -->|Assessment responses| F
            F -->|Scores and coverage| G
            H -->|Questions| E
            H -->|Scoring criteria| F
            H -->|Recommendation rules| G
        end

        subgraph DL["Data Access and Persistence Layer"]
            I["Database Access Module"]
            J[("SQLite Database")]
            I -->|Parameterized SQL| J
            J -->|Stored records| I
        end

        B -->|Responses and evidence| D
        D -->|Validation feedback| B
        E -->|Assessment questions| B
        G -->|Assessment findings| C
        G -->|Completed assessment| I
        C -->|Retrieval request| I
        I -->|Retrieved results| C
    end

    U -->|Start assessment| A
    U -->|Enter responses| B
    C -->|Scores and recommendations| U
```

## 3. Module Specifications

| Module | Input | Methodology | Output | Requirements |
|---|---|---|---|---|
| Presentation | User acknowledgement and assessment responses | Streamlit forms, session state, accessible controls | Assessment interface and results dashboard | FR-01, FR-02, FR-03, FR-09 |
| Validation | Response values and evidence descriptions | Allowed-value checks, length restrictions, required-field validation | Validated responses or error messages | FR-04 |
| Assessment Management | Framework definitions and validated responses | Structured question identifiers and response mapping | Organized assessment records | FR-02, FR-03 |
| Scoring | Assessment responses and scoring criteria | Deterministic calculations and coverage measurement | Dimension scores and coverage indicators | FR-05, FR-06 |
| Recommendations | Responses, scores, and framework rules | Rule-based finding classification and recommendation mapping | Identified barriers and improvement recommendations | FR-06, FR-07 |
| Database Access | Completed assessments and retrieval requests | Parameterized SQL queries and transaction management | Stored or retrieved assessment records | FR-08 |

## 4. Security and Ethical Design

- Local execution restricted to the loopback interface.
- Operating system authentication and database file permissions.
- Disclosure acknowledgement before assessment data collection.
- Input validation before scoring and storage.
- Parameterized database queries.
- Fictional assessment data without personal identifiers.
- Separate reporting of unknown and not-applicable responses.
- Transparent scoring and recommendation rules.

## 5. Architectural Justification

A layered monolithic architecture is appropriate for the project's limited development period and local execution requirements.

Separating the presentation layer from scoring and database operations allows assessment logic to be tested independently and reduces dependencies between modules.

The prototype does not require distributed services, external APIs, or organizational user accounts.

## 6. Design Limitations

This diagram represents the proposed logical architecture rather than an implemented production system.

Additional authentication, authorization, encrypted communication, and deployment safeguards would be required before organizational use.
