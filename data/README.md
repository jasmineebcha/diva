# DIVA Data Documentation

Framework version: 0.1

## Data Files

| File | Purpose |
|---|---|
| question_bank_v0.1.json | 36 assessment questions, scoring criteria, recommendation rules and source references |
| schema.sql | SQLite database schema and integrity constraints |
| diva.db | Locally generated assessment database |

The fictional demonstration scenario is defined in
src/demo_scenario.py.

## Database Initialization

The application initializes the SQLite database automatically
at startup. Foreign key enforcement is enabled for each
database connection.

The database contains six tables:

- dimensions
- questions
- assessments
- responses
- dimension_results
- recommendations

## Data Protection

- Use fictional organizational information only.
- Do not enter personal, confidential or sensitive information.
- Generated SQLite databases are excluded from Git.
- SQL queries use parameterized inputs.
- Assessment records are saved within a transaction.

For local macOS deployment, restrict database access after
initialization using:

    chmod 600 data/diva.db

## Limitations

Fictional data supports functional testing and scoring
verification but cannot establish the framework's validity
across real organizations.

Future validation requires appropriate ethical safeguards
and consultation with organizations and service users.
