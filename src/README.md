# DIVA Source Code

## Implemented Modules

| File | Responsibility |
|---|---|
| app.py | Streamlit interface, navigation, assessment forms and results |
| assessment.py | Input validation, assessment coordination and record management |
| assessment_framework.py | Assessment dimension definitions and initialization |
| database.py | SQLite connections, schema initialization and verification |
| demo_scenario.py | Fictional nonprofit assessment scenario |
| question_bank.py | Question definitions and framework data management |
| recommendations.py | Rule-based findings and recommendations |
| scoring.py | Response scoring, dimension scores and coverage calculations |

## Architecture

DIVA uses a layered architecture.

- Presentation layer: Streamlit interface.
- Application layer: validation, scoring and recommendation logic.
- Persistence layer: SQLite database operations.

The assessment module coordinates communication between
the application logic and persistence layers.

## Development Status

Unit 7: System testing, maintenance planning and documentation.

All eight source modules have been implemented.
The automated regression suite contains 76 passing tests.
