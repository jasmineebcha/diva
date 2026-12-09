
from question_bank import get_question, get_questions
from scoring import classify_response


RECOMMENDATION_RESPONSES = {
    "Not implemented",
    "Partially implemented",
    "Unknown"
}


def generate_recommendation(question_id, response_value):
    """Generate a recommendation for an individual response."""

    question = get_question(question_id)
    classification = classify_response(response_value)

    if response_value not in RECOMMENDATION_RESPONSES:
        return None

    recommendation_text = question["recommendations"][response_value]

    return {
        "question_id": question_id,
        "dimension_id": question["dimension_id"],
        "title": question["title"],
        "response_value": response_value,
        "finding_classification": classification,
        "recommendation_text": recommendation_text,
        "rationale": question["recommendation_rationale"],
        "source_reference": question["source_reference"]
    }


def generate_assessment_recommendations(responses):
    """Generate recommendations for a completed assessment."""

    questions = get_questions()

    expected_ids = {
        question["question_id"]
        for question in questions
    }

    if set(responses.keys()) != expected_ids:
        raise ValueError(
            "A response is required for every assessment question."
        )

    recommendations = []

    for question in questions:
        question_id = question["question_id"]

        recommendation = generate_recommendation(
            question_id,
            responses[question_id]
        )

        if recommendation is not None:
            recommendations.append(recommendation)

    return recommendations


def group_recommendations(recommendations):
    """Group recommendations by finding classification."""

    grouped = {
        "Identified barrier": [],
        "Improvement opportunity": [],
        "Further investigation required": []
    }

    for recommendation in recommendations:
        classification = recommendation["finding_classification"]
        grouped[classification].append(recommendation)

    return grouped


if __name__ == "__main__":
    print("DIVA Recommendation Engine")
    print("-" * 40)

    sample_responses = {
        1: "Not implemented",
        8: "Partially implemented",
        29: "Unknown",
        31: "Implemented",
        6: "Not applicable"
    }

    for question_id, response in sample_responses.items():
        question = get_question(question_id)

        print(f"\nQ{question_id:02d}: {question['title']}")
        print(f"Response: {response}")

        recommendation = generate_recommendation(
            question_id,
            response
        )

        if recommendation is None:
            print("No recommendation required.")
            continue

        print(
            f"Finding: "
            f"{recommendation['finding_classification']}"
        )

        print(
            f"Recommendation: "
            f"{recommendation['recommendation_text']}"
        )

        print(f"Rationale: {recommendation['rationale']}")
        print(f"Source: {recommendation['source_reference']}")

    print("\nRecommendation engine demonstration completed.")
