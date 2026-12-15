
import pytest

import database
import assessment
import assessment_framework
import question_bank

from assessment import (
    validate_assessment,
    submit_assessment,
    get_assessment,
    list_assessments
)

from demo_scenario import (
    DEMO_ORGANIZATION,
    DEMO_SERVICE,
    get_demo_responses
)


@pytest.fixture
def temporary_database(tmp_path, monkeypatch):

    db_path = tmp_path / "test_diva.db"

    def test_connection():
        return database.get_connection(db_path)

    def test_initialize():
        database.initialize_database(db_path)

    monkeypatch.setattr(
        assessment, "get_connection", test_connection
    )

    monkeypatch.setattr(
        assessment, "initialize_database", test_initialize
    )

    monkeypatch.setattr(
        assessment_framework, "get_connection", test_connection
    )

    monkeypatch.setattr(
        question_bank, "get_connection", test_connection
    )

    assessment.initialize_system()

    return db_path


def test_valid_assessment():

    assert validate_assessment(
        DEMO_ORGANIZATION,
        DEMO_SERVICE,
        True,
        get_demo_responses()
    ) is True


def test_missing_organization():

    with pytest.raises(ValueError):
        validate_assessment(
            "",
            DEMO_SERVICE,
            True,
            get_demo_responses()
        )


def test_missing_service():

    with pytest.raises(ValueError):
        validate_assessment(
            DEMO_ORGANIZATION,
            "",
            True,
            get_demo_responses()
        )


def test_missing_acknowledgement():

    with pytest.raises(ValueError):
        validate_assessment(
            DEMO_ORGANIZATION,
            DEMO_SERVICE,
            False,
            get_demo_responses()
        )


def test_incomplete_responses():

    responses = get_demo_responses()
    del responses[1]

    with pytest.raises(ValueError):
        validate_assessment(
            DEMO_ORGANIZATION,
            DEMO_SERVICE,
            True,
            responses
        )


def test_invalid_response_value():

    responses = get_demo_responses()
    responses[1]["response_value"] = "Invalid"

    with pytest.raises(ValueError):
        validate_assessment(
            DEMO_ORGANIZATION,
            DEMO_SERVICE,
            True,
            responses
        )


def test_missing_not_applicable_justification():

    responses = get_demo_responses()

    responses[6]["response_value"] = "Not applicable"
    responses[6]["evidence"] = ""

    with pytest.raises(ValueError):
        validate_assessment(
            DEMO_ORGANIZATION,
            DEMO_SERVICE,
            True,
            responses
        )


def test_database_initialization(temporary_database):

    tables = database.verify_database(
        temporary_database
    )

    assert set(tables) == {
        "dimensions",
        "questions",
        "assessments",
        "responses",
        "dimension_results",
        "recommendations"
    }


def test_assessment_submission(temporary_database):

    assessment_id = submit_assessment(
        DEMO_ORGANIZATION,
        DEMO_SERVICE,
        True,
        get_demo_responses()
    )

    result = get_assessment(assessment_id)

    assert result["assessment"]["organization_name"] == (
        DEMO_ORGANIZATION
    )

    assert result["assessment"]["status"] == "completed"

    assert len(result["responses"]) == 36
    assert len(result["dimension_results"]) == 6
    assert len(result["recommendations"]) == 26


def test_saved_dimension_results(temporary_database):

    assessment_id = submit_assessment(
        DEMO_ORGANIZATION,
        DEMO_SERVICE,
        True,
        get_demo_responses()
    )

    result = get_assessment(assessment_id)

    dimensions = {
        item["dimension_id"]: item
        for item in result["dimension_results"]
    }

    assert dimensions[1]["dimension_score"] == 25.0
    assert dimensions[1]["coverage"] == 80.0

    assert dimensions[6]["dimension_score"] == (
        pytest.approx(33.33)
    )


def test_assessment_listing(temporary_database):

    assessment_id = submit_assessment(
        DEMO_ORGANIZATION,
        DEMO_SERVICE,
        True,
        get_demo_responses()
    )

    assessments = list_assessments()

    assert len(assessments) == 1
    assert assessments[0]["assessment_id"] == assessment_id


def test_invalid_assessment_not_saved(temporary_database):

    with pytest.raises(ValueError):
        submit_assessment(
            DEMO_ORGANIZATION,
            DEMO_SERVICE,
            False,
            get_demo_responses()
        )

    assert list_assessments() == []


def test_invalid_responses_container():
    with pytest.raises(ValueError, match="dictionary"):
        validate_assessment(
            DEMO_ORGANIZATION,
            DEMO_SERVICE,
            True,
            []
        )


def test_invalid_response_structure():
    responses = get_demo_responses()
    responses[1] = "Implemented"

    with pytest.raises(ValueError, match="Invalid response structure"):
        validate_assessment(
            DEMO_ORGANIZATION,
            DEMO_SERVICE,
            True,
            responses
        )


def test_invalid_evidence_type():
    responses = get_demo_responses()
    responses[1]["evidence"] = 123

    with pytest.raises(ValueError, match="must be text"):
        validate_assessment(
            DEMO_ORGANIZATION,
            DEMO_SERVICE,
            True,
            responses
        )


def test_nonexistent_assessment(temporary_database):
    with pytest.raises(ValueError, match="Assessment not found"):
        get_assessment(999999)


@pytest.mark.parametrize("length", [199, 200, 201])
def test_organization_name_length(length):
    responses = get_demo_responses()
    organization = "A" * length

    if length > 200:
        with pytest.raises(ValueError, match="Organization name must not exceed"):
            validate_assessment(
                organization, DEMO_SERVICE, True, responses
            )
    else:
        validate_assessment(
            organization, DEMO_SERVICE, True, responses
        )


@pytest.mark.parametrize("length", [199, 200, 201])
def test_service_name_length(length):
    responses = get_demo_responses()
    service = "A" * length

    if length > 200:
        with pytest.raises(ValueError, match="Service name must not exceed"):
            validate_assessment(
                DEMO_ORGANIZATION, service, True, responses
            )
    else:
        validate_assessment(
            DEMO_ORGANIZATION, service, True, responses
        )


@pytest.mark.parametrize("length", [4999, 5000, 5001])
def test_evidence_length(length):
    responses = get_demo_responses()
    responses[1]["evidence"] = "A" * length

    if length > 5000:
        with pytest.raises(ValueError, match="exceed 5000 characters"):
            validate_assessment(
                DEMO_ORGANIZATION, DEMO_SERVICE, True, responses
            )
    else:
        validate_assessment(
            DEMO_ORGANIZATION, DEMO_SERVICE, True, responses
        )
