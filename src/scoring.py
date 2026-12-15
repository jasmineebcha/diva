
from question_bank import get_questions


RESPONSE_SCORES = {
    "Implemented": 2,
    "Partially implemented": 1,
    "Not implemented": 0,
    "Unknown": None,
    "Not applicable": None
}


FINDING_CLASSIFICATIONS = {
    "Implemented": "No barrier identified for this item",
    "Partially implemented": "Improvement opportunity",
    "Not implemented": "Identified barrier",
    "Unknown": "Further investigation required",
    "Not applicable": "Outside assessment scope"
}


def score_response(response_value):
    """Return the score for an individual response."""

    if (
        not isinstance(response_value, str)
        or response_value not in RESPONSE_SCORES
    ):
        raise ValueError(f"Invalid response: {response_value}")

    return RESPONSE_SCORES[response_value]


def classify_response(response_value):
    """Classify the finding associated with a response."""

    if (
        not isinstance(response_value, str)
        or response_value not in FINDING_CLASSIFICATIONS
    ):
        raise ValueError(f"Invalid response: {response_value}")

    return FINDING_CLASSIFICATIONS[response_value]


def calculate_dimension_result(responses):
    """Calculate a dimension score and assessment coverage."""

    scores = []
    applicable_count = 0
    unknown_count = 0
    not_applicable_count = 0

    for response in responses:
        score = score_response(response)

        if response == "Not applicable":
            not_applicable_count += 1
            continue

        applicable_count += 1

        if response == "Unknown":
            unknown_count += 1
            continue

        scores.append(score)

    scored_count = len(scores)
    earned_points = sum(scores)
    maximum_points = scored_count * 2

    dimension_score = (
        round(earned_points / maximum_points * 100, 2)
        if maximum_points > 0
        else None
    )

    coverage = (
        round(scored_count / applicable_count * 100, 2)
        if applicable_count > 0
        else None
    )

    return {
        "dimension_score": dimension_score,
        "coverage": coverage,
        "earned_points": earned_points,
        "maximum_points": maximum_points,
        "applicable_count": applicable_count,
        "scored_count": scored_count,
        "unknown_count": unknown_count,
        "not_applicable_count": not_applicable_count
    }


def calculate_assessment_results(responses):
    """Calculate results across all six assessment dimensions."""

    questions = get_questions()

    expected_ids = {
        question["question_id"]
        for question in questions
    }

    if set(responses.keys()) != expected_ids:
        raise ValueError(
            "A response is required for every assessment question."
        )

    results = {}

    for dimension_id in range(1, 7):
        dimension_responses = [
            responses[question["question_id"]]
            for question in questions
            if question["dimension_id"] == dimension_id
        ]

        results[dimension_id] = calculate_dimension_result(
            dimension_responses
        )

    return results


if __name__ == "__main__":
    print("DIVA Scoring Engine")
    print("-" * 40)

    sample_responses = [
        "Implemented",
        "Implemented",
        "Partially implemented",
        "Not implemented",
        "Unknown",
        "Not applicable"
    ]

    for response in sample_responses:
        print(
            f"{response}: "
            f"{score_response(response)} | "
            f"{classify_response(response)}"
        )

    result = calculate_dimension_result(sample_responses)

    print("\nSample dimension results:")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nScoring engine demonstration completed.")
