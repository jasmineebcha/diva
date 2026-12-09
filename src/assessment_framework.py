"""
DIVA: Digital Inclusion & Visibility Assessment
Assessment framework definitions and database seeding.
"""

from database import get_connection, initialize_database


FRAMEWORK_VERSION = "0.1"


# Six digital inclusion dimensions
DIMENSIONS = [
    (
        1,
        "Digital Accessibility",
        "Accessibility of digital content, interfaces, and services."
    ),
    (
        2,
        "Access and Affordability",
        "Device requirements, internet connectivity, "
        "and financial barriers."
    ),
    (
        3,
        "Digital Literacy and User Support",
        "Availability of guidance, assistance, and support "
        "for users with varying digital skills."
    ),
    (
        4,
        "Inclusive Service Delivery",
        "Alternative participation methods, language accessibility, "
        "and inclusive service practices."
    ),
    (
        5,
        "Privacy and Data Protection",
        "Data collection, transparency, privacy safeguards, "
        "and unnecessary information requirements."
    ),
    (
        6,
        "Governance and Accountability",
        "Organizational responsibilities, policy implementation, "
        "feedback mechanisms, and ongoing improvement."
    )
]


def seed_dimensions():
    """Populate the database with assessment dimensions."""

    connection = get_connection()

    try:
        with connection:
            connection.executemany(
                """
                INSERT INTO dimensions (
                    dimension_id,
                    name,
                    description
                )
                VALUES (?, ?, ?)
                ON CONFLICT(dimension_id) DO NOTHING
                """,
                DIMENSIONS
            )

    finally:
        connection.close()


def get_dimensions():
    """Retrieve all assessment dimensions."""

    connection = get_connection()

    try:
        return connection.execute(
            """
            SELECT dimension_id, name, description
            FROM dimensions
            ORDER BY dimension_id
            """
        ).fetchall()

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
    seed_dimensions()

    print(f"DIVA Assessment Framework v{FRAMEWORK_VERSION}")
    print("\nAssessment dimensions:")

    for dimension in get_dimensions():
        print(
            f"D{dimension['dimension_id']:02d}: "
            f"{dimension['name']}"
        )

    print("\nAssessment dimensions loaded successfully.")
