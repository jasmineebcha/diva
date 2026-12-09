
import pytest

from recommendations import (
    generate_recommendation,
    generate_assessment_recommendations,
    group_recommendations
)

from demo_scenario import get_demo_responses


@pytest.mark.parametrize(
    "response, classification",
    [
        ("Not implemented", "Identified barrier"),
        ("Partially implemented", "Improvement opportunity"),
        ("Unknown", "Further investigation required")
    ]
)
def test_recommendation_classification(response, classification):

    result = generate_recommendation(1, response)

    assert result is not None
    assert result["question_id"] == 1
    assert result["finding_classification"] == classification


@pytest.mark.parametrize(
    "response",
    ["Implemented", "Not applicable"]
)
def test_no_recommendation_required(response):

    assert generate_recommendation(1, response) is None


def test_recommendation_content():

    result = generate_recommendation(1, "Not implemented")

    assert result["recommendation_text"].strip()
    assert result["rationale"].strip()
    assert result["source_reference"].strip()


def test_invalid_response():

    with pytest.raises(ValueError):
        generate_recommendation(1, "Invalid")


def test_incomplete_assessment():

    with pytest.raises(ValueError):
        generate_assessment_recommendations({})


def test_demonstration_recommendations():

    responses = {
        question_id: response["response_value"]
        for question_id, response
        in get_demo_responses().items()
    }

    recommendations = generate_assessment_recommendations(
        responses
    )

    assert len(recommendations) == 26

    groups = group_recommendations(recommendations)

    assert len(groups["Identified barrier"]) == 9

    assert len(groups["Improvement opportunity"]) == 14

    assert len(groups["Further investigation required"]) == 3


def test_unknown_not_classified_as_barrier():

    result = generate_recommendation(2, "Unknown")

    assert result["finding_classification"] != (
        "Identified barrier"
    )
