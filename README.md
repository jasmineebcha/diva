# DIVA: Digital Inclusion & Visibility Assessment

## Project Overview

DIVA is an organization-facing assessment tool designed
to help organizations identify digital inclusion barriers
within their services, policies and operational practices.

## Assessment Dimensions

- Digital Accessibility
- Access and Affordability
- Digital Literacy and User Support
- Inclusive Service Delivery
- Privacy and Data Protection
- Governance and Accountability

## Implemented Features

- Structured assessment with 36 questions.
- Evidence and justification collection.
- Dimension scoring and assessment coverage.
- Rule-based findings and recommendations.
- Interactive results dashboard.
- Automatic results navigation.
- SQLite assessment storage and retrieval.
- Fictional nonprofit demonstration scenario.

## Technology Stack

Python, Streamlit, SQLite, Pandas, Altair, Pytest,
Git and GitHub.

## Getting Started

    git clone https://github.com/jasmineebcha/diva.git
    cd diva
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m streamlit run src/app.py --server.address 127.0.0.1

## System Evaluation

- 76 passing automated tests, including six system tests.
- 100% calculation accuracy across tested benchmark cases.
- 100% response persistence accuracy across benchmark runs.
- Mean backend processing latency of 6.755 ms in Unit 7.
- Original Unit 6 benchmark: 7.067 ms.
- Manual keyboard accessibility and colour contrast checks.

## Documentation

- [Deployment Guide](docs/deployment.md)
- [Source Code](src/README.md)
- [Data Documentation](data/README.md)
- [System Evaluation](evaluation/README.md)
- [System Test Report](docs/system-test-report.md)
- [Maintenance Plan](docs/maintenance-plan.md)
- [Requirements Verification](docs/requirements-verification.md)
- [Testing Documentation](tests/README.md)
- [Assessment Framework](docs/assessment-framework.md)
- [System Requirements](docs/requirements.md)
- [System Architecture](design/architecture.md)
- [Database Design](design/database-schema.md)

## Research Scope and Limitations

DIVA is an academic research prototype using fictional
organizational information.

Assessment results are based on self-reported information.
They do not constitute independent verification, formal
certification or legal compliance assessment.

Do not enter personal, confidential or sensitive information.

## Academic Context

- Developer: Eun Bee "Jasmine" Cha
- University: University of the People
- Program: Master of Science in Information Technology
- Course: MSIT 5910 - Capstone Project
- Development Period: November 2026 - January 2027

## Project Status

Unit 7: System testing, maintenance planning and documentation.

Assessment framework version: 0.1
