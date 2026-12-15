
import pytest

from scoring import (
    score_response,
    classify_response,
    calculate_dimension_result,
    calculate_assessment_results
)

from demo_scenario import get_demo_responses


@pytest.mark.parametrize(
    "response, expected",
    [
        ("Implemented", 2),
        ("Partially implemented", 1),
        ("Not implemented", 0),
        ("Unknown", None),
        ("Not applicable", None)
    ]
)
def test_response_scoring(response, expected):
    assert score_response(response) == expected


def test_invalid_response():
    with pytest.raises(ValueError):
        score_response("Invalid")


def test_finding_classification():
    assert classify_response("Not implemented") == (
        "Identified barrier"
    )

    assert classify_response("Unknown") == (
        "Further investigation required"
    )


def test_mixed_dimension_responses():
    responses = [
        "Implemented",
        "Implemented",
        "Partially implemented",
        "Not implemented",
        "Unknown",
        "Not applicable"
    ]

    result = calculate_dimension_result(responses)

    assert result["dimension_score"] == 62.5
    assert result["coverage"] == 80.0


def test_fully_implemented_dimension():
    result = calculate_dimension_result(
        ["Implemented"] * 6
    )

    assert result["dimension_score"] == 100.0
    assert result["coverage"] == 100.0


def test_no_implemented_practices():
    result = calculate_dimension_result(
        ["Not implemented"] * 6
    )

    assert result["dimension_score"] == 0.0
    assert result["coverage"] == 100.0


def test_all_unknown_responses():
    result = calculate_dimension_result(
        ["Unknown"] * 6
    )

    assert result["dimension_score"] is None
    assert result["coverage"] == 0.0


def test_all_not_applicable_responses():
    result = calculate_dimension_result(
        ["Not applicable"] * 6
    )

    assert result["dimension_score"] is None
    assert result["coverage"] is None


def test_incomplete_assessment():
    with pytest.raises(ValueError):
        calculate_assessment_results({})


def test_demonstration_scenario():
    responses = {
        question_id: response["response_value"]
        for question_id, response
        in get_demo_responses().items()
    }

    results = calculate_assessment_results(responses)

    expected = {
        1: (25.0, 80.0),
        2: (75.0, 100.0),
        3: (66.67, 100.0),
        4: (40.0, 83.33),
        5: (37.5, 80.0),
        6: (33.33, 100.0)
    }

    for dimension_id, (score, coverage) in expected.items():

        assert results[dimension_id]["dimension_score"] == (
            pytest.approx(score)
        )

        assert results[dimension_id]["coverage"] == (
            pytest.approx(coverage)
        )


@pytest.mark.parametrize(
    "response, expected",
    [
        ("Implemented", "No barrier identified for this item"),
        ("Partially implemented", "Improvement opportunity"),
        ("Not implemented", "Identified barrier"),
        ("Unknown", "Further investigation required"),
        ("Not applicable", "Outside assessment scope")
    ]
)
def test_all_finding_classifications(response, expected):
    assert classify_response(response) == expected


def test_invalid_finding_classification():
    with pytest.raises(ValueError):
        classify_response("Invalid")


def test_partially_implemented_dimension():
    result = calculate_dimension_result(
        ["Partially implemented"] * 6
    )

    assert result["dimension_score"] == 50.0
    assert result["coverage"] == 100.0


def test_empty_dimension():
    result = calculate_dimension_result([])

    assert result["dimension_score"] is None
    assert result["coverage"] is None
    assert result["earned_points"] == 0
    assert result["maximum_points"] == 0


def test_dimension_result_counts():
    result = calculate_dimension_result([
        "Implemented",
        "Implemented",
        "Partially implemented",
        "Not implemented",
        "Unknown",
        "Not applicable"
    ])

    assert result["earned_points"] == 5
    assert result["maximum_points"] == 8
    assert result["applicable_count"] == 5
    assert result["scored_count"] == 4
    assert result["unknown_count"] == 1
    assert result["not_applicable_count"] == 1


@pytest.mark.parametrize(
    "invalid_response",
    [None, 42, [], {}]
)
def test_invalid_response_types(invalid_response):
    with pytest.raises(ValueError):
        score_response(invalid_response)


@pytest.mark.parametrize(
    "invalid_response",
    [None, 42, [], {}]
)
def test_invalid_classification_types(invalid_response):
    with pytest.raises(ValueError):
        classify_response(invalid_response)
