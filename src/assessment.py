
from database import get_connection, initialize_database
from assessment_framework import FRAMEWORK_VERSION, seed_dimensions
from question_bank import get_questions, seed_questions

from scoring import (
    score_response,
    classify_response,
    calculate_assessment_results
)

from recommendations import (
    generate_assessment_recommendations
)


MAX_ORGANIZATION_LENGTH = 200
MAX_SERVICE_LENGTH = 200
MAX_EVIDENCE_LENGTH = 5000


def initialize_system():
    """Initialize the database and assessment framework."""

    initialize_database()
    seed_dimensions()
    seed_questions()


def validate_assessment(
    organization_name,
    service_name,
    disclosure_acknowledged,
    responses
):
    """Validate assessment inputs before processing."""

    if not isinstance(organization_name, str) or not organization_name.strip():
        raise ValueError("Organization name is required.")

    if not isinstance(service_name, str) or not service_name.strip():
        raise ValueError("Service name is required.")

    if len(organization_name) > MAX_ORGANIZATION_LENGTH:
        raise ValueError(
            "Organization name must not exceed 200 characters."
        )

    if len(service_name) > MAX_SERVICE_LENGTH:
        raise ValueError(
            "Service name must not exceed 200 characters."
        )

    if disclosure_acknowledged is not True:
        raise ValueError(
            "The assessment disclosure must be acknowledged."
        )

    questions = get_questions()

    expected_ids = {
        question["question_id"]
        for question in questions
    }

    if not isinstance(responses, dict):
        raise ValueError("Responses must be provided as a dictionary.")

    if set(responses.keys()) != expected_ids:
        raise ValueError(
            "All 36 assessment questions must be answered."
        )

    for question_id, response in responses.items():

        if not isinstance(response, dict):
            raise ValueError(
                f"Invalid response structure for Q{question_id:02d}."
            )

        response_value = response.get("response_value")
        evidence = response.get("evidence", "")

        score_response(response_value)

        if not isinstance(evidence, str):
            raise ValueError(
                f"Evidence for Q{question_id:02d} must be text."
            )

        if len(evidence) > MAX_EVIDENCE_LENGTH:
            raise ValueError(
                f"Evidence for Q{question_id:02d} must not "
                "exceed 5000 characters."
            )

        if response_value == "Not applicable" and not evidence.strip():
            raise ValueError(
                f"Q{question_id:02d} requires a justification "
                "for selecting Not applicable."
            )

    return True


def submit_assessment(
    organization_name,
    service_name,
    disclosure_acknowledged,
    responses
):
    """Process and save a completed assessment."""

    validate_assessment(
        organization_name,
        service_name,
        disclosure_acknowledged,
        responses
    )

    response_values = {
        question_id: response["response_value"]
        for question_id, response in responses.items()
    }

    dimension_results = calculate_assessment_results(
        response_values
    )

    recommendations = generate_assessment_recommendations(
        response_values
    )

    connection = get_connection()

    try:
        with connection:

            cursor = connection.execute(
                """
                INSERT INTO assessments (
                    organization_name,
                    service_name,
                    framework_version,
                    disclosure_acknowledged,
                    status
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    organization_name.strip(),
                    service_name.strip(),
                    FRAMEWORK_VERSION,
                    1,
                    "completed"
                )
            )

            assessment_id = cursor.lastrowid
            response_ids = {}

            for question_id, response in responses.items():

                response_value = response["response_value"]
                evidence = response.get("evidence", "").strip()

                cursor = connection.execute(
                    """
                    INSERT INTO responses (
                        assessment_id,
                        question_id,
                        response_value,
                        evidence,
                        score,
                        finding_classification
                    )
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        assessment_id,
                        question_id,
                        response_value,
                        evidence,
                        score_response(response_value),
                        classify_response(response_value)
                    )
                )

                response_ids[question_id] = cursor.lastrowid

            for dimension_id, result in dimension_results.items():

                connection.execute(
                    """
                    INSERT INTO dimension_results (
                        assessment_id,
                        dimension_id,
                        dimension_score,
                        coverage
                    )
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        assessment_id,
                        dimension_id,
                        result["dimension_score"],
                        result["coverage"]
                    )
                )

            for recommendation in recommendations:

                response_id = response_ids[
                    recommendation["question_id"]
                ]

                connection.execute(
                    """
                    INSERT INTO recommendations (
                        response_id,
                        recommendation_text
                    )
                    VALUES (?, ?)
                    """,
                    (
                        response_id,
                        recommendation["recommendation_text"]
                    )
                )

        return assessment_id

    finally:
        connection.close()


def get_assessment(assessment_id):
    """Retrieve a completed assessment and its results."""

    connection = get_connection()

    try:
        assessment = connection.execute(
            """
            SELECT *
            FROM assessments
            WHERE assessment_id = ?
            """,
            (assessment_id,)
        ).fetchone()

        if assessment is None:
            raise ValueError("Assessment not found.")

        responses = connection.execute(
            """
            SELECT
                responses.*,
                questions.question_text,
                questions.dimension_id
            FROM responses
            JOIN questions
                ON responses.question_id = questions.question_id
            WHERE responses.assessment_id = ?
            ORDER BY responses.question_id
            """,
            (assessment_id,)
        ).fetchall()

        dimension_results = connection.execute(
            """
            SELECT
                dimension_results.*,
                dimensions.name AS dimension_name
            FROM dimension_results
            JOIN dimensions
                ON dimension_results.dimension_id =
                   dimensions.dimension_id
            WHERE dimension_results.assessment_id = ?
            ORDER BY dimension_results.dimension_id
            """,
            (assessment_id,)
        ).fetchall()

        recommendations = connection.execute(
            """
            SELECT
                recommendations.*,
                responses.question_id,
                responses.response_value,
                responses.finding_classification,
                questions.dimension_id,
                questions.question_text
            FROM recommendations
            JOIN responses
                ON recommendations.response_id =
                   responses.response_id
            JOIN questions
                ON responses.question_id =
                   questions.question_id
            WHERE responses.assessment_id = ?
            ORDER BY responses.question_id
            """,
            (assessment_id,)
        ).fetchall()

        return {
            "assessment": dict(assessment),
            "responses": [dict(row) for row in responses],
            "dimension_results": [
                dict(row) for row in dimension_results
            ],
            "recommendations": [
                dict(row) for row in recommendations
            ]
        }

    finally:
        connection.close()


def list_assessments():
    """Retrieve previously completed assessments."""

    connection = get_connection()

    try:
        assessments = connection.execute(
            """
            SELECT *
            FROM assessments
            WHERE status = ?
            ORDER BY assessment_id DESC
            """,
            ("completed",)
        ).fetchall()

        return [dict(row) for row in assessments]

    finally:
        connection.close()


if __name__ == "__main__":

    initialize_system()

    print("DIVA Assessment Management")
    print("-" * 40)

    sample_values = [
        "Implemented",
        "Implemented",
        "Partially implemented",
        "Not implemented",
        "Unknown",
        "Not applicable"
    ]

    sample_responses = {}

    for question in get_questions():

        question_id = question["question_id"]

        response_value = sample_values[
            (question_id - 1) % 6
        ]

        sample_responses[question_id] = {
            "response_value": response_value,
            "evidence": (
                "Synthetic justification for testing only."
                if response_value == "Not applicable"
                else "Synthetic assessment evidence."
            )
        }

    assessment_id = submit_assessment(
        organization_name="DIVA Test Organization",
        service_name="Online Registration Test",
        disclosure_acknowledged=True,
        responses=sample_responses
    )

    result = get_assessment(assessment_id)

    print(f"Assessment ID: {assessment_id}")
    print(f"Status: {result['assessment']['status']}")
    print(f"Framework: v{result['assessment']['framework_version']}")

    print("\nStored dimension results:")

    for dimension in result["dimension_results"]:

        print(
            f"{dimension['dimension_name']}: "
            f"Score {dimension['dimension_score']}% | "
            f"Coverage {dimension['coverage']}%"
        )

    print(f"\nResponses saved: {len(result['responses'])}")

    print(
        f"Dimension results saved: "
        f"{len(result['dimension_results'])}"
    )

    print(
        f"Recommendations saved: "
        f"{len(result['recommendations'])}"
    )

    print("\nAssessment saved and retrieved successfully.")
