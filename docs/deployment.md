# DIVA Deployment and Configuration Guide

## 1. Deployment Approach

DIVA uses local deployment through Streamlit for academic
development, demonstration and system evaluation.

The application runs as a layered monolith with a local
SQLite database. No separate database server is required.

## 2. Verified Environment

| Component | Version |
|---|---|
| Operating system | macOS 27.0.1 |
| Architecture | ARM64 |
| Python | 3.13.17 |
| SQLite | 3.50.4 |
| Streamlit | 1.68.0 |
| Pandas | 3.1.2 |
| Altair | 6.4.0 |
| Pytest | 9.2.0 |
| Pytest-cov | 7.1.0 |

These versions describe the tested environment rather
than minimum compatibility requirements.

## 3. Installation

Clone the repository and create a virtual environment:

    git clone https://github.com/jasmineebcha/diva.git
    cd diva
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

Verify dependencies and run automated tests:

    python -m pip check
    python -m pytest

## 4. Application Deployment

Start the application from the project root:

    python -m streamlit run src/app.py --server.address 127.0.0.1

Open http://127.0.0.1:8501 in a web browser.

The application initializes the database automatically.
After initialization, restrict local database permissions:

    chmod 600 data/diva.db

No separate compilation or build process is required.

## 5. Configuration Management

| Configuration item | Location |
|---|---|
| Python dependencies | requirements.txt |
| Interface theme | .streamlit/config.toml |
| Database schema | data/schema.sql |
| Database records | data/diva.db |
| Assessment framework | data/question_bank_v0.1.json |
| Test configuration | pytest.ini |
| Version control exclusions | .gitignore |

Dependencies are pinned to specified versions.
The local deployment requires no API credentials or
custom environment variables.

## 6. Version and Release Management

Development changes are implemented in feature branches,
tested and integrated through GitHub pull requests.

Git tags identify completed software milestones.
The assessment framework version is maintained separately
from the application release version.

## 7. Security and Maintenance

- Restrict local database access.
- Use fictional assessment information only.
- Exclude databases and credentials from version control.
- Run regression tests before integrating changes.
- Preserve database backups before schema changes.
- Review dependencies and documentation when releasing updates.

## 8. Future Deployment

Streamlit Community Cloud, containerized deployment and
dedicated cloud hosting are potential deployment options.

Production deployment would require authentication,
authorization, encrypted communication, persistent
storage, monitoring and additional security evaluation.

The current evaluation does not establish production
readiness or multi-user scalability.
