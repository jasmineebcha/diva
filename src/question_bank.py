
import json
from pathlib import Path
from collections import Counter

from database import get_connection, initialize_database
from assessment_framework import FRAMEWORK_VERSION, seed_dimensions


PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_BANK_PATH = (
    PROJECT_ROOT / "data" /
    f"question_bank_v{FRAMEWORK_VERSION}.json"
)

REQUIRED_FIELDS = {
    "question_id",
    "dimension_id",
    "title",
    "question_text",
    "guidance",
    "suggested_evidence",
    "scoring_criteria",
    "not_applicable_guidance",
    "recommendation_rationale",
    "recommendations",
    "source_reference",
    "diva_extension"
}

SCORING_OPTIONS = {
    "Implemented",
    "Partially implemented",
    "Not implemented"
}

RECOMMENDATION_OPTIONS = {
    "Not implemented",
    "Partially implemented",
    "Unknown"
}


def load_question_bank():
    """Load the versioned DIVA question bank."""

    with QUESTION_BANK_PATH.open(encoding="utf-8") as file:
        questions = json.load(file)

    validate_question_bank(questions)

    return questions


def validate_question_bank(questions):
    """Validate the structure of the assessment framework."""

    if not isinstance(questions, list):
        raise ValueError("Question bank must contain a list.")

    if len(questions) != 36:
        raise ValueError("Expected exactly 36 questions.")

    question_ids = set()
    dimension_counts = Counter()

    for question in questions:
        missing_fields = REQUIRED_FIELDS - question.keys()

        if missing_fields:
            raise ValueError(
                f"Missing question fields: {missing_fields}"
            )

        question_id = question["question_id"]
        dimension_id = question["dimension_id"]

        if type(question_id) is not int or not 1 <= question_id <= 36:
            raise ValueError(
                f"Invalid question ID: {question_id}"
            )

        if question_id in question_ids:
            raise ValueError(
                f"Duplicate question ID: {question_id}"
            )

        if type(dimension_id) is not int or dimension_id not in range(1, 7):
            raise ValueError(
                f"Invalid dimension ID: {dimension_id}"
            )

        if set(question["scoring_criteria"]) != SCORING_OPTIONS:
            raise ValueError(
                f"Invalid scoring criteria for Q{question_id:02d}"
            )

        if set(question["recommendations"]) != RECOMMENDATION_OPTIONS:
            raise ValueError(
                f"Invalid recommendation rules for Q{question_id:02d}"
            )

        question_ids.add(question_id)
        dimension_counts[dimension_id] += 1

    if dimension_counts != Counter({i: 6 for i in range(1, 7)}):
        raise ValueError(
            "Each dimension must contain exactly six questions."
        )

    return True


def seed_questions():
    """Import assessment questions into SQLite."""

    questions = load_question_bank()
    connection = get_connection()

    try:
        with connection:
            connection.executemany(
                """
                INSERT INTO questions (
                    question_id,
                    dimension_id,
                    question_text,
                    guidance,
                    source_reference
                )
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(question_id) DO NOTHING
                """,
                [
                    (
                        question["question_id"],
                        question["dimension_id"],
                        question["question_text"],
                        question["guidance"],
                        question["source_reference"]
                    )
                    for question in questions
                ]
            )
    finally:
        connection.close()


def get_questions(dimension_id=None):
    """Retrieve questions with their full assessment metadata."""

    questions = load_question_bank()

    if dimension_id is not None:
        questions = [
            question for question in questions
            if question["dimension_id"] == dimension_id
        ]

    return sorted(
        questions,
        key=lambda question: question["question_id"]
    )


def get_question(question_id):
    """Retrieve an individual assessment question."""

    for question in get_questions():
        if question["question_id"] == question_id:
            return question

    raise ValueError(f"Question {question_id} not found.")


def verify_questions():
    """Verify the number of stored questions per dimension."""

    connection = get_connection()

    try:
        return connection.execute(
            """
            SELECT
                dimensions.dimension_id,
                dimensions.name,
                COUNT(questions.question_id) AS question_count
            FROM dimensions
            LEFT JOIN questions
                ON dimensions.dimension_id = questions.dimension_id
            GROUP BY dimensions.dimension_id, dimensions.name
            ORDER BY dimensions.dimension_id
            """
        ).fetchall()

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
    seed_dimensions()
    seed_questions()

    print(f"DIVA Question Bank v{FRAMEWORK_VERSION}")
    print("Question bank validation passed.")
    print("\nQuestions stored by dimension:")

    total = 0

    for dimension in verify_questions():
        count = dimension["question_count"]
        total += count

        print(
            f"D{dimension['dimension_id']:02d}: "
            f"{dimension['name']} - {count} questions"
        )

    print(f"\nTotal questions stored: {total}")
    print("Question bank loaded successfully.")
